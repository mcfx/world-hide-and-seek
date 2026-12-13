# R1 HIDER TRUTH — RED (SECRET — referee only)

## Zone
- Station: **Anafi port ferry terminal "Ανάφη" / Anafi** (Agios Nikolaos), Anafi island, Cyclades, Greece.
  OSM node 1937127961 at **36.3437518, 25.7687421**.
- Admin (OSM): Greece > South Aegean (Περιφέρεια Νοτίου Αιγαίου) > Thira regional unit > Municipality of Anafi (Δήμος Ανάφης).
- Radius **805 m**. Zone fixed at **2026-12-10T09:00Z**; RED's score clock runs from then.
- Local time = UTC+2 (EET).
- The zone contains the port hamlet, the road and stepped footpath up to Chora, Klisidi hamlet/beach, and the SW part of
  Chora village.
- The station's OSM name is "Ανάφη"; int_name "Anafi". There is no name:en, so the name-length question uses "Ανάφη"
  (5 chars).

## Validated timeline (UTC)
| UTC | Event | Position |
|---|---|---|
| 12-09 09:00 | Start, St Pancras Intl | 51.5319, -0.1263 |
| 12-09 09:30 | Thameslink dep St Pancras LL (timetable 09:30→10:14; worst-case +90 min disruption applied) | 51.5317, -0.1235 |
| 12-09 ≤11:44 | Gatwick Airport station; ≤11:49 South Terminal landside | 51.1565, -0.1610 |
| 12-09 13:57 | GQ701 airborne LGW (ATD) | 51.1537, -0.1821 |
| 12-09 17:00 | GQ701 landed ATH (19:00 EET); 18:05 landside after EES | 37.9364, 23.9445 |
| 12-09 19:28 | A3 364 airborne ATH | 37.9364, 23.9445 |
| 12-09 20:04 | landed JTR (22:04 EET); 20:24 landside | 36.3992, 25.4793 |
| 12-09 20:24–23:29 | walk JTR → Athinios (10.55 km, +438 m) | → 36.3866, 25.4293 |
| 12-09 23:29 – 12-10 07:30 | wait at Athinios port | 36.3866, 25.4293 |
| 12-10 07:30 | Maistros Santorini dep Athinios (09:30 EET) | 36.3866, 25.4293 |
| 12-10 08:59 | berthed at Anafi port (10:59 EET) | 36.3432, 25.7694 |
| 12-10 09:00 | END OF HIDING PERIOD — at Anafi port station (zone fixed) | 36.3437, 25.7687 |

## Intended spot
- 36.34970, 25.76690: lower SW edge of Chora, paved stepped alley ("Πλαγιά"), 682 m from the icon.
- It is 6.3 m from the nearest mapped footway, so it is NOT endgame-legal as is.
- Compliant alternative: **36.34966, 25.76695** (on footway 1102368252, 676 m). RED informed.
- RED may move freely in the zone until the endgame. Track the current spot from teams/red/hider_log.md.

## Data caveats (P-NE1)
- The true position is outside NE 1:10m land/country polygons and NE's Anafi coastline is offset.
- Use OSM country/admin and OSM coastline (~0.6–0.7 km to the south shore from Chora; the port is on the shore).
- Measure the international border to Greece's NE land borders (nearest is GR–TR around Evros, far north, or the sea
  border, which doesn't count). Compute when asked.
- Elevation: port ~0–10 m; Chora ~200–250 m (check geo.py elevation at the current spot when asked).

## Precomputed checks
- **Q1 (BLUE) Thermometer 3 mi**:
  - START St Pancras 51.5319, -0.1263 @ 09:00Z; END Ealing Broadway 51.5150, -0.3021 @ 09:48Z (crow-flies 12.28 km).
  - Hider (anywhere in zone): START→Anafi 2,649.0 km; END→Anafi 2,658.7 km. **TRUE ANSWER: COLDER.**

## Q1 check (referee)
- Q1 thermometer: answered COLDER at 09:50Z. CORRECT (START 2,649.6 km, END 2,659.3 km from the hider position ~36.3440,25.7700).
- Q2 weather/wind: answered LOWER at 09:54Z. CORRECT under P-WX1 (09Z hour: hider 12.3 vs seekers 18.7 km/h).
- Q3 weather/temperature: answered HIGHER at 09:57Z. CORRECT (09Z hour: hider 14.8 vs seekers 12.1 C).
- Q4 thermometer 1/2 mi (Hayes 09:59Z -> LHR T2&3 10:07Z): answered COLDER at 10:09Z. CORRECT (2665.84 -> 2666.06 km).
- Q5 radar choose 8450 km from LHR: answered YES at 10:14Z. CORRECT (2666 km).
- Q6 photo widest street (tertiary 118107207 @36.34530,25.77096, facing W): ACCEPTED with text corrections (shadows long: sun alt 30.6 deg; sky: METAR LGSR FEW020).
- Q7 photo place of worship (chapel Agios Nikolaos, OSM way 726925655, WSW end wall): ACCEPTED with lighting corrected (sun from right, shadows down-left).
- Q8 weather/chance of rain: answered HIGHER at 19:39Z. CORRECT (19Z: hider 80% vs seekers 23%). Hider spot ~36.3496,25.7670 (Chora lower alleys).
- Q9 radar 100 mi from ATH airport: answered NO at 19:43Z. CORRECT (239.2 km).
- **2026-12-10T19:43Z: E33 Prosperous Home cast. ZONE RADIUS NOW 1,207.5 m** around the terminal node (36.3437518, 25.7687421).
  The zone now includes all of Chora (centre 0.81 km, Kastro ~0.88 km, main square ~0.89 km, school ~1.15 km), Klisidi and
  Katsouni beach (~1.07 km).
  - The endgame triggers when the seekers are within 1,207.5 m of the icon and off transit.
  - Hider at 19:43Z: about 36.3496, 25.7670, 0.67 km from the centre (inside).
- Q10 radar 10 mi from JTR (2026-12-11T06:28Z): answered NO at 06:30Z. CORRECT (26.34 km). Hider ~36.3496,25.7670.
- Q11 matching 2nd admin (regional unit of Thira): answered YES at 06:33Z. CORRECT.
- Q12 weather/humidity: answered LOWER at 06:37Z. CORRECT (06Z: hider 76% vs seekers 80%).
- Q13 radar 25 mi from JTR: answered YES at 06:40Z. CORRECT (26.34 km < 40.23 km).
- Seekers info (secret context): Sun 13 Dec Blue Star Chios held in Rhodes (weather). Earliest seeker arrival at Anafi is now no earlier than Mon 14 Dec (Maistros 13:59 local = 11:59Z, or the delayed Blue Star call ~Tue early).

## ENDGAME (SECRET)
- Maistros berthed at Anafi 11:59Z; BLUE on the quay 12:01Z at 36.3434, 25.7696; the vessel left 12:03Z.
- **ENDGAME TRIGGERED 2026-12-14T12:03Z.**
- **FINAL HIDER SPOT: 36.3511902, 25.7674161** (OSM node 10087638325, steps way 1102412497, upper Chora just below/E of the
  Kastro ruins, next to a small Greek Orthodox church node 4965967928 ~13 m E).
  - 835 m from the station icon; 0 m from a mapped path; public.
  - Seekers' start (quay) → spot: 0.89 km crow-flies, about 230 m of climb.
- **Search rule**: FOUND = seekers' declared route passes within 5 ft (1.5 m) after spotting. The spot is ON the steps
  (a pass along way 1102412497 at that node = found if not concealed). Check every declared route against this node and its
  sightlines (narrow whitewashed stepped alleys: line of sight is short, typically 10–30 m along an alley).
- Score clock started 2026-12-10T09:00Z (raw hiding time at 12:03Z = 99 h 03 min, still running).
- 12:03Z Fog cast, roll 5 -> no effect. Q14 radar 1/2 mi from quay: NO, CORRECT (0.89 km).
- SEARCH 1 (12:04-12:16Z, quay -> hairpin 36.3475,25.7702): closest approach 478 m, not found.
- Q15 photo nearest street (from the fixed spot, the steps lane): ACCEPTED with light corrected (hazy sun, clear soft shadows).
- SEARCH 2 (12:17-12:33Z, hairpin -> toward ARGO junction): at 12:33Z at 36.3467,25.7724; closest 431 m; not found. ETA junction 12:51Z.
- Q16 radar 1/4 mi at 36.3481,25.7698 (asked 12:53Z, answer delivered 12:55Z): NO, CORRECT (geodesic 404.2 m vs 402.3 m).
- SEARCH 3: at 12:55Z BLUE ~36.3486,25.7695 on the old footpath; closest ~402 m; not found. Next: village SE edge ~36.3500,25.7691 (about 200 m from the hider).
- Q17 measuring airport (asked 13:24Z at 36.350053,25.766886, delivered 13:26Z): FURTHER, CORRECT (26,474 vs 26,454 m).
- SEARCH 4: closest ~124 m (36.3503,25.7682), no LOS; not found. BLUE at the Q17 point at 13:26Z.
- Q18 museum (asked 13:30Z at node 4965967945, delivered 13:32Z): CLOSER, CORRECT (38.6 vs 75.1 m).
- **FOUND 2026-12-14T13:33Z.** BLUE came up lane 1102368234 onto the steps (way 1102412497) at node 10087144485 at 13:32Z and
  walked east along the steps past node 10087638325.
- Score: raw 6,033 min + 550 fixed + 301.65 (5 %) + 301.65 (Duplicate→5 %) = **7,186.3 min (119 h 46 min)**.
