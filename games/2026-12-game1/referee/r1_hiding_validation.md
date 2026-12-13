# R1 — RED hiding plan validation (SECRET — referee only)
Validated 2026-12-13 (real) for the hiding period 2026-12-09T09:00Z → 2026-12-10T09:00Z. Source plan: teams/red/hiding_plan.md.
**VERDICT: VALID.** RED reaches the zone station by 2026-12-10T08:59Z (berthed); the zone is fixed at 09:00Z. No fallback is needed.

## Leg 1 — Thameslink London St Pancras LL → Gatwick Airport (Wed 9 Dec 2026): OK, delay-adjusted
- Timetable (TfL Journey Planner, 9 Dec): St Pancras LL 09:20→10:04, **09:30→10:14**, 09:50→10:34 (44 min).
- Real disruption that day (National Rail "Purley 20261209"; rustourismnews 9 Dec): engineering overrun Gatwick–Purley from
  04:44, then an emergency-services incident near Purley that temporarily closed East Croydon–Gatwick. Lines reopened later in
  the morning, with delays and cancellations of up to 60 min (NR) or 90 min (press). Cleared 17:20.
  Actual running data is unavailable (RealTimeTrains is behind Cloudflare).
- Ruling: apply the worst case of +90 min. Arrival at Gatwick Airport station **≤ 11:44Z**. Sky Express uses the **South Terminal**,
  adjacent to the station: **landside ≤ 11:49Z**.
- Check-in deadline for GQ701 (international, 60 min before 13:25Z) is 12:25Z, so OK with ≥ 36 min margin even in the worst case
  (≈ 2h11 if on time).

## Leg 2 — Sky Express GQ701 LGW → ATH, 9 Dec: OK (actuals)
- FR24: STD 13:25 GMT, **ATD 13:57** (wheels-off), **landed 19:00 EET = 17:00Z** (STA 19:00), A21N SX-GR. Operated.
- Arrival from the UK = Schengen external entry, **EES first registration** for SG passports: 45 min (ATH is not a listed peak hub;
  December evening). Taxi-in 10 min + remote stand/bus 10 min, so terminal at 17:20Z and **landside/Schengen side 18:05Z**.
  (Even at 60 min: 18:20Z.)
- Entry: Greece is Schengen, SG passport visa-free; ETIAS not in operation; on the map.

## Leg 3 — Aegean/Olympic A3 364 ATH → JTR, 9 Dec: OK (actuals)
- Domestic: at the terminal ≥ 45 min before STD 21:30 EET (19:30Z), i.e. by **18:45Z**. RED is there at 18:05Z (40 min margin; 25 min
  at a 60-min immigration). A separate ticket / landside transfer works.
- FR24: **ATD 21:28 EET (19:28Z)**, **landed 22:04 EET (20:04Z)**, AT76 SX-OB. Operated.
- JTR: taxi-in 5 min, domestic no immigration 15 min, so **landside JTR 20:24Z** (22:24 EET).

## Leg 4 — Walk Santorini airport → Athinios port: OK, adjusted
- OSRM foot (routing.openstreetmap.de): **10.55 km**. Open-Meteo elevation along the route: **ascent 438 m**, descent 459 m (max
  305 m).
- Time: 10.55 km at 4.5 km/h = 141 min, plus 1 min per 10 m ascent (+44 min) = **185 min**, so **arrival Athinios 23:29Z**
  (01:29 EET Thu). Public roads, legal on foot.
- Night wait at Athinios port (ferry_terminal node 33711543, 36.38660, 25.42932) until the morning sailing. Calm (wind 2–6 kn).

## Leg 5 — Maistros Santorini (MSA) Santorini/Athinios → Anafi, Thu 10 Dec: OK (schedule; no actuals available)
- GTP dated search for 10/12/2026: "Maistros Santorini (MSA) · Thu 09:30 Santorini · 1h 29m Direct · 10:59 Anafi". The route page
  shows Thu 09:30→10:59 valid until 25-02-2027. The service exists.
- Operated? No AIS history is available for this ~28 m passenger vessel (not on free AIS sites). Weather (Open-Meteo) 10 Dec
  06–08Z along the route: wind 3–7 kn (gusts ≤ 11 kn), significant wave 0.44–0.52 m, so far inside operating limits. No
  sailing-ban (απαγορευτικό απόπλου) news for 10 Dec found.
  Per standing ruling: **sailed on time**.
- **dep 07:30Z (09:30 EET), arr Anafi port 08:59Z (10:59 EET)**, berth/pier ≈ 36.3432, 25.7694, **90 m from the terminal icon**.

## Zone
- End of hiding period 09:00Z: RED is aboard the vessel berthed at Anafi port, so they count as **at the station** (precedent
  P-HP1 in rulings.md).
- **Zone station: Anafi port ferry terminal "Ανάφη" (int_name Anafi), OSM node 1937127961, 36.3437518, 25.7687421**
  (public_transport=station, ferry=yes, wikidata Q25166574).
  Valid: passenger ferry terminal with scheduled service (Maistros Mon/Tue/Thu; Blue Star Chios). Greece is on the map.
- Radius 805 m.

## Spot check
- Intended spot 36.34970, 25.76690: **682 m** from the icon (inside). Nearest mapped ways: footway 1102368252 at **6.3 m**, steps
  980476467 at 6.8 m.
- That **does NOT meet the ≤ 3 m endgame rule** as stated. It is only binding at the endgame. Nearest compliant point:
  **36.34966, 25.76695** (on footway 1102368252, 676 m from the icon). RED was told via inbox.

## Data caveat for answer checks (secret)
Natural Earth 1:10m is offset here:
- the true spot lies OUTSIDE NE land and country polygons (≈ 0.6 km away);
- NE "nearest coastline" gives 0.64 km to the north, which is spurious;
- geo.py reverse gives country None, and geo.py border fails.

Precedent P-NE1: use OSM country/admin (Nominatim = Greece, South Aegean, Thira regional unit, Municipality of Anafi) and the
OSM natural=coastline for coast distances. Measure international-border distance from the true point to Greece's NE
international land borders.

## Fallbacks in the plan
Not needed. Note: the plan's "moving-vessel" fallback would have been governed by P-HP2 (zone = next stop only if it was
scheduled to be reached by the end of the hiding period).
