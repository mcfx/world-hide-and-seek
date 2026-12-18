#!/usr/bin/env python3
"""Real flight data lookups for the Jet Lag Hide+Seek world simulation.

Usage:
  flights.py route ORIG DEST        # all flights ORIG->DEST (IATA or ICAO) in FlightAware's ~3 day window (yesterday..tomorrow), times in UTC + local
  flights.py flight IDENT           # FlightRadar24 history+schedule for a flight number (e.g. BA117, EK2) ~7 days back, ~7 days ahead; times are airport-local
  flights.py airport CODE           # airport info (name, city, country, lat/lon, timezone)

Data is cached in data/cache for 20 minutes to be polite to the sources. During a game every response is also kept
in run/referee/evidence/ (see tools/evidence.py).
"""
import hashlib, html, json, os, re, sys, time, csv
from datetime import datetime, timezone
from zoneinfo import ZoneInfo
import requests

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import evidence  # raw copies of every response during a game (tools/evidence.py)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, "data", "cache")
UA = "Mozilla/5.0 (X11; Linux aarch64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36"
os.makedirs(CACHE, exist_ok=True)
def _setting(key):
    """Environment variable first, then the private local.env file in the project root."""
    if os.environ.get(key):
        return os.environ[key]
    path = os.path.join(ROOT, "local.env")
    if os.path.exists(path):
        for line in open(path, encoding="utf-8"):
            k, _, v = line.strip().partition("=")
            if k == key and v:
                return v
    return None


PROXY = _setting("JLSIM_PROXY")  # optional, e.g. http://user:pass@host:port (env var or local.env)


def fetch(url, ttl=1200):
    p = os.path.join(CACHE, hashlib.md5(url.encode()).hexdigest() + ".html")
    if os.path.exists(p) and time.time() - os.path.getmtime(p) < ttl:
        return open(p, encoding="utf-8").read()
    hdr = {"User-Agent": UA, "Accept-Language": "en-US,en;q=0.9"}
    via = "direct"
    try:
        r = requests.get(url, headers=hdr, timeout=40)
        r.raise_for_status()
    except requests.RequestException:
        if not PROXY:
            raise
        # rate-limited or blocked: retry once through the configured proxy
        via = "proxy"
        r = requests.get(url, headers=hdr, timeout=60, proxies={"https": PROXY, "http": PROXY})
        r.raise_for_status()
    evidence.record(r.url, r.content, r.status_code, r.headers.get("Date"), r.headers.get("Content-Type"), via=via)
    open(p, "w", encoding="utf-8").write(r.text)
    return r.text


_AIRPORTS = None


def airports():
    global _AIRPORTS
    if _AIRPORTS is None:
        _AIRPORTS = {}
        with open(os.path.join(ROOT, "data", "airports.csv"), encoding="utf-8") as f:
            for row in csv.DictReader(f):
                for k in (row["iata_code"], row["icao_code"] or row["gps_code"]):
                    if k and k not in _AIRPORTS:
                        _AIRPORTS[k] = row
    return _AIRPORTS


def airport(code):
    a = airports().get(code.upper())
    if not a:
        raise SystemExit(f"unknown airport code {code}")
    return a


def tz_of(a):
    from timezonefinder import TimezoneFinder
    return TimezoneFinder().timezone_at(lat=float(a["latitude_deg"]), lng=float(a["longitude_deg"]))


def icao(code):
    a = airport(code)
    return a["icao_code"] or a["gps_code"] or code.upper()


def cmd_route(orig, dest):
    o, d = airport(orig), airport(dest)
    otz, dtz = ZoneInfo(tz_of(o)), ZoneInfo(tz_of(d))
    url = f"https://www.flightaware.com/live/findflight?origin={icao(orig)}&destination={icao(dest)}"
    s = fetch(url)
    i = s.find("findflight.flights = ")
    if i < 0:
        print(f"No flight table found for {orig}->{dest} (no direct flights, or source blocked). URL: {url}")
        return
    j = s.find(";\n", i)
    groups = json.loads(s[i + len("findflight.flights = "):j])
    idents = re.findall(r"<tr url='/live/flight/id/([A-Z0-9]+)-\d+", s)
    print(f"Itineraries {o['iata_code'] or orig} ({o['name']}) -> {d['iata_code'] or dest} ({d['name']})  [source: FlightAware, window ~yesterday..tomorrow; multi-leg = connection]")
    def t(v, tz):
        dt = datetime.strptime(v, "%Y-%m-%d %H:%M:%S").replace(tzinfo=timezone.utc)
        return dt.strftime("%m-%d %H:%MZ") if tz is None else dt.astimezone(tz).strftime("%m-%d %H:%M %Z")
    k = 0
    for n, grp in enumerate(groups):
        print(f"#{n + 1}" + ("  (direct)" if len(grp) == 1 else f"  ({len(grp)} legs)"))
        for leg_no, f in enumerate(grp):
            ident = idents[k] if k < len(idents) else f.get("prefix", "?")
            k += 1
            dep = f.get("sch_block_out") or f.get("filed_departuretime")
            arr = f.get("sch_block_in") or f.get("filed_arrivaltime")
            dtz_leg = dtz if leg_no == len(grp) - 1 else None
            otz_leg = otz if leg_no == 0 else None
            mins = (datetime.strptime(arr, "%Y-%m-%d %H:%M:%S") - datetime.strptime(dep, "%Y-%m-%d %H:%M:%S")).total_seconds() // 60
            loc_d = f" ({t(dep, otz_leg)})" if otz_leg else ""
            loc_a = f" ({t(arr, dtz_leg)})" if dtz_leg else ""
            print(f"   {ident:8} {f.get('operator','')[:22]:22} dep {t(dep, None)}{loc_d}  arr {t(arr, None)}{loc_a} -> {f.get('destination_city','')}  [{int(mins // 60)}h{int(mins % 60):02d}, {f.get('aircrafttype_friendly')}, {f.get('status')}]")
    print("Note: ident uses ICAO airline prefix (e.g. BAW5 = BA5). Look up exact dates with: flights.py flight BA5")


def _cell_text(c):
    c = re.sub(r'<span[^>]*hidden[^>]*>.*?</span>', ' ', c, flags=re.S)
    c = re.sub(r'<span class="sr-only">.*?</span>', ' ', c, flags=re.S)
    c = re.sub(r"<[^>]+>", " ", c)
    return re.sub(r"\s+", " ", html.unescape(c)).strip()


def cmd_flight(ident):
    ident = ident.upper().replace(" ", "")
    url = f"https://www.flightradar24.com/data/flights/{ident.lower()}"
    s = fetch(url)
    rows = s.split("<tr data-flight-id=")[1:]
    if not rows:
        rows = re.split(r"<tr[^>]*>", s)[1:]
    print(f"FlightRadar24 {ident}  (times are LOCAL to each airport; STD/STA scheduled, ATD actual departure; Status shows landing time or estimate)")
    print(f"{'date':12} {'from':5} {'to':5} {'aircraft':10} {'duration':9} {'STD':9} {'ATD':9} {'STA':9} status")
    n = 0
    for r in rows:
        r = r.split("</tr>")[0]
        cells = [_cell_text(c) for c in re.findall(r"<td[^>]*>(.*?)</td>", r, flags=re.S)]
        dm = re.search(r'<time datetime="(\d{4}-\d\d-\d\d)"', r)
        codes = re.findall(r"<!--\[-->([A-Z0-9]{3})<!--\]-->", r)
        if not dm or len(codes) < 2:
            continue
        if len(cells) < 9:
            continue
        ac, dur, status = cells[3], cells[4] or "-", cells[8]
        def tt(k):
            v = cells[k]
            return datetime.strptime(v, "%I:%M %p").strftime("%H:%M") if re.fullmatch(r"\d{1,2}:\d\d (AM|PM)", v) else "-"
        status = re.sub(r"(\d{1,2}:\d\d (AM|PM))", lambda m: datetime.strptime(m.group(1), "%I:%M %p").strftime("%H:%M"), status)
        status = re.sub(r"Estimated (dep\. )?\d\d:\d\d$", "", status).strip()
        tt0, tt1, tt2 = tt(5), tt(6), tt(7)
        print(f"{dm.group(1):12} {codes[0]:5} {codes[2] if len(codes) > 2 else codes[1]:5} {ac[:10]:10} {dur:9} {tt0:9} {tt1:9} {tt2:9} {status}")
        n += 1
    if n == 0:
        print("No rows parsed (unknown flight number, or source changed). URL:", url)


def cmd_airport(code):
    a = airport(code)
    print(json.dumps({k: a[k] for k in ("ident", "iata_code", "name", "type", "municipality", "iso_country", "iso_region", "latitude_deg", "longitude_deg", "scheduled_service")} | {"timezone": tz_of(a)}, ensure_ascii=False))


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)
    {"route": lambda: cmd_route(sys.argv[2], sys.argv[3]), "flight": lambda: cmd_flight(sys.argv[2]), "airport": lambda: cmd_airport(sys.argv[2])}[sys.argv[1]]()
