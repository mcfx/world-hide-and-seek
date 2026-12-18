#!/usr/bin/env python3
"""Keep raw copies of data that may not be retrievable later, for rulings and post-game checks.

Free sources keep short histories (FlightRadar24 flight pages ~7 days back, FlightAware routes yesterday..tomorrow,
MyShipTracking port calls ~5 days), live pages change (AIS positions, operator notices, status pages), and forecasts
are replaced every few hours. During a game, every network response that tools/flights.py and tools/geo.py receive is
saved here automatically. Use this tool for anything else a ruling or plan depends on:

  evidence.py fetch URL [NOTE] [-H "Name: value"]... [--data BODY] [--cookies-from PAGE_URL]
        download URL (browser-like headers, proxy fallback), save the raw response, print its id and file.
        -H adds request headers (e.g. Referer, X-Requested-With), --data sends a POST body, --cookies-from loads a
        page first and reuses the cookies it sets.
  evidence.py save FILE URL [NOTE]
        archive a raw file you already downloaded (e.g. with curl) as the copy of URL.
  evidence.py list [N]
        the last N index entries (referee and post-game only: it shows everyone's queries).

Evidence must be the raw response. WebFetch returns a model's summary of a page, so it is never evidence: fetch the
same URL here. A page that draws its data with JavaScript gets it from a JSON endpoint: find that endpoint in the
page's HTML or scripts (or a known public API) and fetch it here, with the headers it needs. Only if a site blocks
every direct request (e.g. a Cloudflare check) save the output of a page-reader service such as
https://r.jina.ai/<URL>, and say so in NOTE.

Saved files are gzipped: read them with `zcat FILE`. Cite the id in rulings ("evidence 20261214T101500Z-1a2b3c4d").

Where: run/referee/evidence/ while a game is set up (run/ exists), or $JLSIM_EVIDENCE; JLSIM_EVIDENCE=off disables it.
The folder is SECRET during a round (it holds the hider's queries) and PRIVATE for good: archive it with the game's
private record, never publish it. Each entry is <id>.<ext>.gz plus one line in index.jsonl: real fetch time (the
server's Date header when there is one), URL, POST data, extra request headers (never cookies or authorization),
HTTP status, size, SHA-256, direct or via proxy, note. The proxy address is never recorded.
"""
import glob, gzip, hashlib, json, os, re, sys
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UA = "Mozilla/5.0 (X11; Linux aarch64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36"
EXT = (("json", "json"), ("html", "html"), ("xml", "xml"), ("csv", "csv"), ("text", "txt"), ("javascript", "js"))


def folder():
    env = os.environ.get("JLSIM_EVIDENCE")
    if env:
        return None if env.lower() == "off" else env
    return os.path.join(ROOT, "run", "referee", "evidence") if os.path.isdir(os.path.join(ROOT, "run")) else None


def _clean(url):
    return re.sub(r"//[^/@]+@", "//", url)  # never keep credentials embedded in a URL


def _utc(date_header):
    if date_header:
        try:
            return parsedate_to_datetime(date_header).astimezone(timezone.utc)
        except (TypeError, ValueError):
            pass
    return datetime.now(timezone.utc)


def record(url, body, status=None, date_header=None, content_type=None, data=None, via="direct", note=None,
           source=None, headers=None):
    """Save one raw response; return its id, or None when saving is off. Never raises."""
    try:
        d = folder()
        if not d:
            return None
        os.makedirs(d, exist_ok=True)
        if isinstance(body, str):
            body = body.encode("utf-8")
        when = _utc(date_header)
        sha = hashlib.sha256(body).hexdigest()
        eid = f"{when:%Y%m%dT%H%M%SZ}-{sha[:8]}"
        ext = next((e for k, e in EXT if k in (content_type or "").lower()), "bin")
        name = f"{eid}.{ext}.gz"
        path = os.path.join(d, name)
        if not os.path.exists(path):
            with gzip.open(path, "wb") as f:
                f.write(body)
        entry = {"id": eid, "fetched_utc": f"{when:%Y-%m-%dT%H:%M:%SZ}", "clock": "server" if date_header else "local",
                 "url": _clean(url), "post": data, "headers": headers or None, "status": status, "type": content_type, "bytes": len(body),
                 "sha256": sha, "via": via, "source": source or os.path.basename(sys.argv[0]), "note": note,
                 "file": name}
        with open(os.path.join(d, "index.jsonl"), "a", encoding="utf-8") as f:
            f.write(json.dumps(entry, ensure_ascii=False) + "\n")
        return eid
    except Exception as e:  # archiving must never break a lookup
        print(f"(evidence not saved: {e})", file=sys.stderr)
        return None


def _proxy():
    if os.environ.get("JLSIM_PROXY"):
        return os.environ["JLSIM_PROXY"]
    path = os.path.join(ROOT, "local.env")
    if os.path.exists(path):
        for line in open(path, encoding="utf-8"):
            k, _, v = line.strip().partition("=")
            if k == "JLSIM_PROXY" and v:
                return v
    return None


SECRET_HEADERS = ("cookie", "authorization", "proxy-authorization")


def cmd_fetch(*argv):
    import argparse
    import requests
    ap = argparse.ArgumentParser(prog="evidence.py fetch")
    ap.add_argument("url")
    ap.add_argument("note", nargs="?")
    ap.add_argument("-H", "--header", action="append", default=[])
    ap.add_argument("--data")
    ap.add_argument("--cookies-from")
    a = ap.parse_args(argv)
    if not folder():
        sys.exit("not saved: no run/ folder and no JLSIM_EVIDENCE (or JLSIM_EVIDENCE=off)")
    extra = dict(h.split(":", 1) for h in a.header)
    extra = {k.strip(): v.strip() for k, v in extra.items()}
    hdr = {"User-Agent": UA, "Accept-Language": "en-US,en;q=0.9", "Accept": "*/*", **extra}
    kept = {k: v for k, v in extra.items() if k.lower() not in SECRET_HEADERS}

    def go(session, proxies=None):
        if a.cookies_from:
            session.get(a.cookies_from, headers={"User-Agent": UA}, timeout=60, proxies=proxies)
        if a.data is not None:
            return session.post(a.url, data=a.data.encode("utf-8"), headers=hdr, timeout=60, proxies=proxies)
        return session.get(a.url, headers=hdr, timeout=60, proxies=proxies)

    via = "direct"
    try:
        r = go(requests.Session())
        r.raise_for_status()
    except requests.RequestException:
        proxy = _proxy()
        if not proxy:
            raise
        via = "proxy"
        r = go(requests.Session(), {"https": proxy, "http": proxy})
    eid = record(r.url, r.content, r.status_code, r.headers.get("Date"), r.headers.get("Content-Type"), data=a.data,
                 via=via, note=a.note, source="evidence.py fetch", headers=kept)
    f = glob.glob(os.path.join(folder(), eid + ".*.gz"))[0]
    print(f"evidence {eid}  HTTP {r.status_code}  {len(r.content)} bytes  via {via}  file: {f}")


def cmd_save(path, url, note=None):
    body = open(path, "rb").read()
    ext = os.path.splitext(path)[1].lstrip(".").lower()
    ctype = {"html": "text/html", "htm": "text/html", "json": "application/json", "txt": "text/plain",
             "md": "text/plain", "xml": "application/xml", "csv": "text/csv"}.get(ext)
    eid = record(url, body, content_type=ctype, via="file", note=note, source="evidence.py save")
    if not eid:
        sys.exit("not saved: no run/ folder and no JLSIM_EVIDENCE (or JLSIM_EVIDENCE=off)")
    print(f"evidence {eid}  {len(body)} bytes (fetch time = now; give the real fetch time in NOTE if different)")


def cmd_list(n=20):
    d = folder()
    idx = os.path.join(d, "index.jsonl") if d else None
    if not idx or not os.path.exists(idx):
        sys.exit("no evidence saved yet")
    for line in open(idx, encoding="utf-8").readlines()[-int(n):]:
        e = json.loads(line)
        print(f"{e['id']}  {e['status'] or '-':>3}  {e['bytes']:>8}  {e['via']:6}  {e['url'][:110]}"
              + (f"  [{e['note']}]" if e.get("note") else ""))


if __name__ == "__main__":
    cmds = {"fetch": cmd_fetch, "save": cmd_save, "list": cmd_list}
    if len(sys.argv) < 2 or sys.argv[1] not in cmds:
        print(__doc__)
        sys.exit(1)
    cmds[sys.argv[1]](*sys.argv[2:])
