# RED hider log (SECRET) — round 1
## 2026-12-10T09:00Z
- Plan VALID (inbox). Zone: Anafi port ferry terminal OSM node 1937127961 (36.3437518, 25.7687421), r=805 m. Score clock from 09:00Z.
- Referee: use OSM country/admin + OSM coastline; border distance = true point to Greece's land borders (NE 1:10m wrong here).
- Compliant endgame point near intended spot: 36.34966, 25.76695 (on footway 1102368252). Original 36.34970,25.76690 is 6.3 m off path.
- Current spot: disembarked at Anafi pier 09:00Z; walking around the port/hamlet area (~36.3440, 25.7700).

## Q1 @09:48Z Thermometer 3 mi: St Pancras (51.5319,-0.1263) -> Ealing Broadway (51.5150,-0.3021)
- Dist from zone: 2649.6 km -> 2659.3 km => COLDER. Answered 09:50Z.
- Drew PU-DUPLICATE#2 + TB-ORANGE#11; kept DUPLICATE (flexible; can copy a big bonus/curse later).
- Seekers' heading: west on Elizabeth line toward Heathrow (09:48Z at Ealing Broadway).

## Q2 @09:52Z Weather: wind speed higher or lower than mine? Seekers ~51.509,-0.360 (Elizabeth line Hanwell-Southall)
- geo.py weather at 2026-12-10T09:52 -> hourly 09:00Z: us (36.344,25.770) wind 12.3 km/h; seekers 18.7 km/h => LOWER. (10:00Z hour would be 17.2 vs 15.8 — used the tool's 09:52 value per GM instruction.)
- Drew PCT-5#2 + E43 Soothsayer; kept PCT-5#2. Hand: PU-DUPLICATE#2, PCT-5#2.
- Spot: still around the port/hamlet area (~36.3440,25.7700).

## Q3 @09:55Z Weather: temperature higher or lower? Seekers at Southall (51.5058,-0.3785)
- 09:00Z hourly: us 14.8 C vs seekers 12.1 C => HIGHER.
- Drew TB-BLUE#1 (150) + TB-BLACK#3 (300); kept TB-BLACK#3. Hand: DUPLICATE#2, PCT-5#2, TB-BLACK#3 (Duplicate can copy Black = +300 at end).

## Q4 @10:07Z Thermometer 1/2 mi: Hayes & Harlington (51.5030,-0.4206) -> Heathrow T2&3 (51.4713,-0.4524)
- From 36.3440,25.7700: 2665.84 -> 2666.06 km => COLDER (also colder from Chora and Klisidi ends of zone).
- Drew TB-ORANGE#3 + TB-YELLOW#7; kept TB-YELLOW#7. Hand: DUPLICATE#2, PCT-5#2, TB-BLACK#3, TB-YELLOW#7.
- Seekers now at Heathrow T2&3 10:07Z (likely flying; watch which flight).

## Q5 @10:12Z Radar (Choose) 8,450 km from Heathrow T2/3 (51.4713,-0.4524)
- Distance 2666 km => YES.
- Drew E35 Quill + TB-GREEN#1; kept GREEN (question-blocking curses are low value: seekers can't reach us before Sun-night boat anyway).
- Hand: DUPLICATE#2, PCT-5#2, TB-BLACK#3, TB-YELLOW#7, TB-GREEN#1 (5/6).

## Q6 @10:16Z PHOTO widest street (20 min, due 10:36Z)
- Chosen street: the island's main asphalt road (OSM tertiary way 118107207, port -> Klisidi/Chora), the widest street in the zone
  (two lanes ~6 m; Chora alleys are footways/steps; other roads narrower).
- Stood at ~36.34530, 25.77096 (road just above the port hamlet, eastern/downhill edge) facing WEST across the road toward the
  uphill cut slope (chosen so no sea/houses in frame). Grounded in Commons photo "Port of Anafi, 176444.jpg" (road with poles,
  low wall, scrubby hillside). Local time 12:16, clear sky, sun to the south (left of frame).
- Then walked back toward the hamlet. Current spot ~36.3453,25.7710 (on the road).
- Drew E09 Divine Blessing (forced keep, draw1keep1). Hand 6/6: DUP#2, PCT-5#2, BLACK#3, YELLOW#7, GREEN#1, E09#1.

## Q7 @10:40Z PHOTO place of worship (due 11:00Z)
- Chapel of Agios Nikolaos at the back of the port hamlet (OSM way, 36.34491,25.77121, ~215 m from terminal). Grounded in Commons
  "Hafenort Anafi.JPG" (full-res crop): white chapel with small bell-gable + cross, facade with central dark-blue door and two
  blue-shuttered windows, blue metal railing along the terrace in front, small dark wall fixture right of the right window.
- Shot from the waterfront in front (~36.3446,25.7709) with zoom, framing a ~1.5 m section: right window w/ blue shutters,
  dark wall fixture, blue railing. Facade faces ~WSW; sun alt ~30 deg az ~190 -> lit from the left, shadows to lower right.
  METAR LGSR 1050Z FEW020, 17C, wind 250/12kt.
- Drew TB-ORANGE#15; kept it, discarded E09 Divine Blessing. Hand: DUP#2, PCT-5#2, BLACK#3, YELLOW#7, GREEN#1, ORANGE#15.
- Current spot: waterfront of port hamlet ~36.3446,25.7709.

## Q8 @19:37Z Weather: chance of rain higher or lower? Seekers just landed ATH (37.9364,23.9445) via Munich.
- 19:00Z hourly: us 80% vs seekers 23% => HIGHER.
- Drew B11 Ransom Note + E33 Prosperous Home; kept E33 (zone radius +50% = 1207 m, would include all of Chora; cost: discard
  >=100 min of time bonuses — plan to pay with bonuses we'd discard anyway). Discarded TB-ORANGE#15 to get to 6.
- Hand: DUP#2, PCT-5#2, BLACK#3, YELLOW#7, GREEN#1, E33#1.
- Spot: evening, in Chora lower alleys area ~36.3496,25.7670 (sheltering; rain likely tonight).

## Q9 @19:41Z Radar 100 mi from ATH airport (37.9364,23.9445)
- Distance 239 km => NO.
- Drew TB-RED#10 + TB-RED#19; kept RED#10, then CAST E33 Prosperous Home paying TB-YELLOW#7 + TB-RED#10 (=100 min).
- ZONE RADIUS NOW 1207.5 m around terminal node (36.3437518, 25.7687421): includes ALL of Chora (centre 0.81 km, kastro 0.88,
  main square/townhall 0.89, school 1.15 km), Klisidi + Katsouni beach (1.07 km).
- Hand: DUP#2, PCT-5#2, BLACK#3, GREEN#1 (4/6).

## Q10 @2026-12-11T06:28Z Radar 10 mi from Santorini airport (36.3992,25.4793)
- Distance 26.3 km => NO.
- Drew E03 Bargain Hunter + TB-ORANGE#4; kept ORANGE#4. Hand: DUP#2, PCT-5#2, BLACK#3, GREEN#1, ORANGE#4 (5/6).
- Seekers on Santorini Fri morning. Their earliest arrival: Sun 22:00 EET Blue Star from Heraklion (or Rhodes 09:00/Karpathos/Kasos/
  Sitia) -> Anafi Mon 01:05 EET (Sun 23:05Z); from Santorini itself: Maistros Mon 12:30 -> 13:59 EET; Blue Star Tue 00:01 -> 01:15.
- Spot overnight/now: Chora lower alleys ~36.3496,25.7670.

## Q11 @06:31Z Matching 2nd admin division (seekers: Regional Unit of Thira)
- Ours (OSM/Nominatim): county = Περιφερειακή Ενότητα Θήρας => YES (Anafi municipality belongs to Thira regional unit).
- Drew TB-ORANGE#8, TB-RED#2, E17 Impenetrable Fog; kept E17 (5 h of random direction at intersections; use in endgame / to make
  them miss a boat; cost: die roll, odd = no effect).
- Hand 6/6: DUP#2, PCT-5#2, BLACK#3, GREEN#1, ORANGE#4, E17#1.

## Q12 @06:35Z Weather humidity, seekers at JTR (36.3992,25.4793)
- 06:00Z hourly: us 76% vs seekers 80% => LOWER.
- Drew E20 Mind Meld + TB-RED#9; kept RED#9 and discarded it (hand full of better cards). Hand unchanged 6/6.

## Q13 @06:38Z Radar 25 mi from JTR (36.3992,25.4793)
- Distance 26.3 km < 40.2 km => YES.
- Drew E11 EXPRESS ROUTE + E31 Post Office; kept EXPRESS ROUTE, discarded TB-ORANGE#4. Pay Express Route later with GREEN#1 (100).
- PLAN: cast Express Route (150 min no disembarking unless end of line) when seekers are aboard a THROUGH ship (Blue Star Chios)
  ~10-20 min before it calls at Anafi -> they are carried past (e.g. to Santorini/onward) -> next arrival Mon 13:59 (Maistros) or later.
  Do NOT waste on Maistros (Anafi may count as end of its line).
- Hand 6/6: DUP#2, PCT-5#2, BLACK#3, GREEN#1, E17 Fog, E11 Express Route.
- 06:41Z checkpoint: seekers landside JTR, passed (no play).
- 06:43Z: requested NEXT_CHECK pings on every boarding + every 20 min aboard any vehicle.
- 09:50Z checkpoint: seekers boarding Aegean A320 at JTR (leaving Santorini; likely ATH). Passed.
- 10:56Z checkpoint: seekers landed ATH (from JTR). Passed.
- 14:20Z Fri checkpoint: seekers landed Heraklion (35.3397,25.1803). Passed. Expect them to wait for Sun 22:00 EET (20:00Z) Blue Star Chios
  Heraklion -> Anafi Mon 01:05 EET (Sun 23:05Z). Express Route window: cast ~Sun 22:45-22:50Z while aboard (Anafi not end of line;
  ship continues to Santorini/Piraeus).
- 2026-12-11T20:40Z & 2026-12-12T02:40Z checkpoints: seekers stationary in Heraklion. Passed. Spot: Chora alleys ~36.3496,25.7670.
- 2026-12-12T08:40Z checkpoint: seekers stationary Heraklion. Passed. Rule 7.9: events after real now (~13 Dec 18:00Z) ruled from timetables+forecasts.
- 2026-12-12T14:40Z checkpoint: seekers stationary Heraklion. Passed.
  Endgame prep: zone r=1207.5 m covers all Chora. Plan final spot deep in upper Chora maze (far from port, ~2-3 km walk by road,
  ~25-35 min by stepped path). Cast Impenetrable Fog (5 h random direction at intersections; 50% die) when they land/start endgame.
- 2026-12-12T20:40Z, 2026-12-13T02:40Z checkpoints: seekers stationary Heraklion. Passed.
- 2026-12-13T10:31Z checkpoint: seekers flew Heraklion -> Athens (landed ATH). They did NOT wait for the Sun 22:00 Heraklion boat.
  Their known constraints: within 25 mi but not 10 mi of JTR, Thira regional unit -> candidates Anafi / Ios. Possible plans:
  Piraeus Mon 17:00 Blue Star Chios -> Santorini 00:01 -> Anafi Tue 01:15 (Mon 23:15Z), or fly JTR + Maistros Mon 12:30 -> 13:59, or Ios.
  Passed.
- 2026-12-13T12:05Z checkpoint: seekers boarding small turboprop at ATH (dep ~12:27Z) - maybe to Sitia/Kasos/Karpathos to join Blue Star Chios, or JTR. Passed.
- 2026-12-13T13:16Z checkpoint: seekers landed back at Santorini (JTR). Next possible arrival for them: Maistros Mon 12:30 EET
  Athinios -> Anafi 13:59 EET (Mon 11:59Z). Express Route likely useless on Maistros (Anafi = end of that line). Passed.
- 2026-12-13T13:36Z checkpoint: seekers walking SW from JTR toward Messaria (prob. to Fira/Athinios). No deadline until Mon 12:30 EET boat -> Fog wasted now. Passed.
- 2026-12-13T16:41Z checkpoint: seekers at Athinios port (36.3866,25.4293), waiting (likely Maistros Mon 12:30 EET = 10:30Z). Passed.
- 2026-12-13T20:41Z, 2026-12-14T00:41Z checkpoints: seekers stationary at Athinios. Passed.
## ENDGAME PLAN (decided 2026-12-14T00:41Z)
- Expected: seekers board Maistros Mon 12:30 EET (10:30Z) at Athinios -> arrive Anafi port 13:59 EET (11:59Z) -> endgame starts on
  disembarking (port is inside zone).
- FINAL SPOT: OSM node 10087638325 at 36.3511902, 25.7674161, on paved public steps (way 1102412497, highway=steps) in upper Chora
  just below/east of the Kastro ruins, next to a small Greek-orthodox church (node 4965967928, ~13 m E). 835 m from terminal (zone r=1207.5 m).
  On the mapped path (0 m). Dense maze of stepped alleys around -> many intersections. Be there by ~11:00Z Mon.
- Cast IMPENETRABLE FOG at endgame start (when they disembark) -> 5 h random directions at every intersection (50% die).
- Express Route: NOT on Maistros (Anafi = end of that line -> likely ruled ineffective; would waste GREEN 100). Keep for a through ship.
- 2026-12-14T04:41Z, 08:41Z checkpoints: seekers at Athinios. Passed. 08:45Z: walked up from lower Chora to the final spot area (36.3511902,25.7674161, steps below Kastro); will stay on/next to the steps.
- 09:45Z checkpoint: seekers at Athinios quay for 10:30Z small ferry (Maistros). Passed. I am at final spot 36.3511902,25.7674161.
- 10:30Z: seekers' ferry departed Athinios heading east (ETA Anafi 11:59Z). Passed. At final spot.
- 11:44Z: seekers 15 min from Anafi port (Maistros). Decided NOT to cast Express Route (Anafi = end of that line). Will cast Fog on disembark.
- 12:01-12:03Z: seekers disembarked at Anafi port; ENDGAME began 12:03Z (referee). Final spot fixed: 36.3511902,25.7674161 (node 10087638325).
- Referee: Fog only 1 h (not x5) and only NAMED-street intersections (almost none here). Cast Fog anyway at 12:03Z: rolled 5 -> no effect.
- Hand: DUP#2, PCT-5#2, BLACK#3, GREEN#1, E11 Express Route (useless unless they board transit).
## Q14 @12:04Z Radar 1/2 mile from quay (36.3434,25.7696): spot 36.3511902,25.7674161 is 0.89 km away => NO.
- Drew E34 Queue + B06 Egg Partner (not playable in endgame); kept E34 (filler). Hand 6/6: DUP#2, PCT-5#2, BLACK#3, GREEN#1, E11, E34.
- Spot unchanged (FINAL): 36.3511902,25.7674161 on public steps way 1102412497, upper Chora below Kastro.
## Q15 @12:17Z PHOTO nearest street (from fixed spot)
- Interpreted nearest street = the public paved stepped alley I stand on (OSM way 1102412497 steps, 0 m). Nearest vehicle-class way is
  residential 1102368238 at ~37 m (not clearly visible through the maze). Shot from the spot looking UP the steps (north), both
  side walls in frame. Weather 12:00Z forecast: overcast high cloud (100% high, 34% low), 12 C, 0% rain -> diffuse light, faint shadows;
  sun alt ~23 deg az ~212 behind thin cloud.
- Drew TB-YELLOW#5; kept it, discarded E34 Queue. Hand: DUP#2, PCT-5#2, BLACK#3, GREEN#1, E11, YELLOW#5.
## Q16 @~12:46Z Radar 1/4 mile from 36.3481,25.7698 (footpath): distance 404.5 m > 402.3 m => NO (marginal, 2.2 m outside; referee to confirm exact asking point).
- Drew PU-D1D2#3 + E50 Zipped Lip; kept D1D2 (Zipped Lip discarded). Played D1D2: discarded E11 Express Route, drew TB-RED#21 + PU-D2E2#2 (kept both).
  Played D2E2: hand limit 6->8, drew E07 Curious Explorer + B17 Lemon (kept both, then discarded Lemon - not playable in endgame).
- Curious Explorer: museum (Archaeological Collection, Chora) winter Mon 09:30-15:30 local -> at 14:46 local < 1 h left -> NOT castable now.
- Hand (7/8): DUP#2, PCT-5#2, BLACK#3, GREEN#1, YELLOW#5, RED#21, E07.
## Q17 @~13:17Z Measuring: closer/further to commercial airport (JTR 36.400045,25.478638) vs seekers at 36.350053,25.766886
- Us 26418.4 m vs them 26398.4 m => FURTHER.
- Drew TB-ORANGE#1, TB-ORANGE#14, B19 Hidden Hangman; kept ORANGE#1 (Hangman cost 2 cards ~75 min vs uncertain gain - skipped).
- Hand (8/8): DUP#2, PCT-5#2, BLACK#3, GREEN#1, YELLOW#5, RED#21, E07, ORANGE#1. Seekers ~130 m SW of me.
## Q18 @~13:29Z Measuring: closer/further from a museum (Archaeological Collection 36.35148,25.76765) vs seekers 36.350826,25.767442
- Us 38.4 m vs them 75.1 m => CLOSER.
- Drew TB-ORANGE#10, PU-VETO#1, NOTHING#2; kept VETO (for a decisive endgame question); discarded E07 Curious Explorer.
- Hand (8/8): DUP#2, PCT-5#2, BLACK#3, GREEN#1, YELLOW#5, RED#21, ORANGE#1, VETO#1.
