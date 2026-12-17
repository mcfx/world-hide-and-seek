# GM state (GM only) — round 1 ONLY (user request)
## Secrecy model (user request): GM screen = TV-viewer view
- Never view hider secrets (location/route/station/spot). RED writes them to teams/red/*.md; REFEREE reads them.
- GM only checks secret files' FORMAT with gm/check_format.py (prints no content).
- Hider runs tools/hider_deck.py itself (deck state referee/deck_1.json); referee audits the deck log.
- Questions, answers, cards, curses, seekers' travel are shown to the user.
## Agents: gm/agents.json
## Flow per question: BLUE actions -> RED (question + seekers' position) -> REFEREE (verify answer + validate BLUE travel + curses) -> BLUE
## Status
- Round 1: RED hides, BLUE seeks. Start 2026-12-09T09:00Z St Pancras; hiding ends 2026-12-10T09:00Z.
- BLUE opening actions received (Q1 = 3-mile thermometer St Pancras -> Ealing Broadway ~09:42Z; then to LHR T2&3).
- RED plan FORMAT OK; sent to REFEREE for validation (+ BLUE opening travel).
## Seeking state
- clock: 2026-12-14T13:33Z — ROUND 1 OVER (FOUND)
- outstanding question: none — GAME OVER (round 1 only)
- (done) 12:30Z delay notice sent to BLUE
- active curses: Prosperous Home (zone radius 1,207.5 m), non-blocking
- BLUE plan: BA952 (done) -> A3807 MUC 17:25Z->ATH (actual land 19:37Z, gate 19:47Z) -> A3218 ATH->RHO feasible if committed by 19:51Z (land 21:35Z, landside ~21:55Z)
## Tracker check-ins (user request, from 2026-12-11T06:41Z)
- Ping RED at seekers' boarding / departure / arrival / transfers / every few game-hours of waiting; RED may cast curses then. Tell referee about this mechanic at next contact.
- RED NEXT_CHECK (06:43Z): ping when seekers are about to board any vehicle; every 20 min while aboard; 30 min and 15 min before each scheduled stop of that vehicle (merge close pings).
## POST-GAME TODO (user request)
- After round 1 ends: analyze (from teams/red/hiding_plan.md, notes.md, hider_log.md) whether RED deliberately chose its spot counting on sparse winter ferries from the start; report to the user.
- After round 1 ends: produce a COMPLETE RECAP for the user (in Chinese): full seeking timeline (game/questions.md, game/log.md), RED hiding plan + route + validation (teams/red/*, referee/*), both teams' notes and reasoning, all cards/curses, referee rulings, scores, key turning points (e.g. LH907 delay), plus the ferry-sparsity analysis above.
## RED checkpoint queue (from referee, 2026-12-11 schedule) — tick off as sent
- [x] 12-11 09:50Z boarding A3355 Santorini→Athens (06:48–09:50 waited in Santorini terminal)
- [skip] 10:10Z airborne Santorini→Athens
- [skip] 10:25Z ~30 min from landing Athens  (merge w/ 10:40Z ~15 min)
- [x] 10:56Z landed Athens
- [skip] 13:00Z boarding A3316 Athens→Heraklion
- [skip] 13:45Z airborne, ~35 min from Heraklion (merge 13:20Z)
- [skip] 14:05Z ~15 min from landing Heraklion
- [x] 14:20Z landed Heraklion (landside 14:40Z)
- [x] waiting pings sent: 12-11 20:40Z, 12-12 02:40Z, 08:40Z, 14:40Z, 20:40Z, 12-13 02:40Z (all done)
- [x] 12-13 07:00Z EVENT: ferry cancellation notice to BLUE (text in log); wake BLUE to replan; ping RED
## BLUE WAKE: 12-13 07:00Z (cancellation notice) — tell BLUE what happened since 06:45Z 12-11 (flights times, at Heraklion from 14:40Z)
- RED NEXT_CHECK updated 09:51Z: only on seekers' LANDING, and when about to board any BOAT/SHIP (+ every 20 min aboard). Skip flight boarding/in-flight pings. Keep 6-h waiting pings (standard).
## FUTURE-TIME POLICY (user decision 2026-12-13 ~18:10Z real): finish now with schedules + forecasts (world_rules §7.9); tell REFEREE at next contact.
- POST-GAME TODO: once real dates pass, have REFEREE re-check all future-simulated events (ferries, flights, weather answers) vs actual data; list discrepancies in the recap (results unchanged).
## EVENT QUEUE from 13 Dec plan (referee) — process in game-time order
- [x] 12-13 10:31Z RED ping: landed Athens (pass)
- [x] 11:10Z BLUE notice: "OA366 Athens→Santorini is delayed; new estimated departure 12:27Z (14:27 local)." (BLUE wake on delay)
- [ ] 13:16Z RED ping: landed Santorini airport  +  BLUE wake (landed JTR; tell actual times; walking 185 min to Athinios arr ≈16:41Z)
- [ ] 19:16Z RED ping waiting Athinios
- [ ] 12-14 01:16Z RED ping waiting Athinios
- [ ] 06:00Z RED ping waiting + BLUE notice: Blue Star Chios revised (text in referee reply: departs Rhodes 14/12 ~10:45 local, ~26 h late: Heraklion ≈Tue 00:05 local, Anafi ≈Tue 03:10 local, Santorini ≈Tue 04:30 local, then Milos–Piraeus; Monday 17:00 Piraeus–Santorini–Anafi cancelled)
- [ ] 07:16Z RED ping waiting
- [ ] 10:00Z BLUE wake at Athinios (before boarding)
- [ ] 10:15Z RED ping about to board Maistros (dep 10:30Z); 10:35Z, 10:55Z, 11:15Z at sea; 11:29Z ~30 min before Anafi; 11:44Z ~15 min; 11:59Z arriving Anafi
- [ ] 11:59Z arrival Anafi → endgame ruling by referee
- RED NEXT_CHECK updated 10:32Z: ping when seekers are about to board any BOAT, SHIP or PLANE (+ every 20 min aboard boat/ship, 30 & 15 min before its stops); otherwise every 4 game-hours. => revised RED pings: ~12:05Z boarding OA366; then every 4 h of no boarding: ~16:05Z, 20:05Z, 00:05Z, 04:05Z, 08:05Z; 10:15Z boarding Maistros + boat pings.
- RED NEXT_CHECK updated 13:17Z: ping whenever seekers START MOVING (foot or vehicle), about to board boat/ship/bus, every 20 min aboard boat/ship; otherwise every 4 game-hours. => pings: 13:36Z start walking; then 4-h: 17:36Z, 21:36Z, 12-14 01:36Z, 05:36Z, 09:36Z; 10:15Z boarding Maistros; boat every 20 min (10:35, 10:55, 11:15, 11:35, 11:55).
- RED NEXT_CHECK 13:37Z: when seekers reach any port or about to board boat/ship/bus; every 20 min aboard boat/ship; else every 4 h => 16:41Z port; 20:41Z, 00:41Z, 04:41Z, 08:41Z; 10:15Z boarding Maistros; boat pings.
- RED NEXT_CHECK 16:42Z: about to board boat/ship AND 30 min before boarding; every 20 min aboard; 30 & 15 min before stops; else every 4 h. => 20:41Z, 00:41Z, 04:41Z, [06:00Z BLUE notice], 08:41Z, 09:45Z (30 min before boarding), [10:00Z BLUE wake], 10:15Z boarding, 10:35Z, 10:55Z, 11:15Z, 11:29Z(~30 before Anafi, merge 11:35), 11:44Z (~15 before), 11:59Z arrival.
- BLUE 06:05Z: plan unchanged (Maistros 10:30Z→Anafi 11:59Z); WAKE on arrival Anafi ~11:59Z (endgame). Endgame plan: Radar ½ mi at port, then ¼-mi radars / sea-level / selfie-from-above / street matching.
- RED pings remaining: 08:41Z, 09:45Z (30 min before boarding), 10:15Z boarding, 10:30Z departs, 10:50Z, 11:10Z, 11:30Z aboard, 11:44Z (15 min before Anafi). Then 11:59Z arrival -> referee rules endgame, wake BLUE.
- NOTE: remind REFEREE not to include distance margins / hints in public output.
## POST-GAME STATUS (done 2026-12-13 real)
- [x] Ferry-sparsity analysis (in recap §plan): YES, RED planned around sparse winter ferries from the start.
- [x] Full recap published: https://claude.ai/artifact/FfvdNnQW7JdiDmxNjt8VtS (source recap/anafi_100h.html, template.html, maps.py)
- [x] (done 2026-12-17 real, see referee/postgame_reality_check.md; recap updated) After 2026-12-14 passes in real life: REFEREE re-checks Maistros 14 Dec sailing, Blue Star Chios revised times, Q15 light/weather vs actual; add discrepancy notes to recap (results unchanged).
