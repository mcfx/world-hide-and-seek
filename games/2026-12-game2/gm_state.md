# GM state (game 2, round 1 only)
## Settings (agreed with the owner 2026-12-17 real; see memory jetlagsim-game2-settings)
- Start: Dhoby Ghaut MRT station, Singapore (1.2996, 103.8453), Mon 2026-12-14T01:00Z (09:00 SGT).
- Hiding period 2026-12-14T01:00Z -> 2026-12-15T01:00Z. One round only.
- Hider: BLUE (die roll d2 at setup, 1=RED 2=BLUE -> 2; logged in deck_1 log). Seekers: RED.
- Passports: Singapore. Map exclusions/entry rules: drawn up by the referee at setup (run/referee/rulings.md G2-MAP).
- Owner exception: airside transit at Middle East hubs allowed (DXB AUH DOH BAH KWI AMM RUH JED...), no leaving the
  airport, no hiding/stopping there; war zones (Israel/Palestine, Iran, Iraq, Syria, Yemen) stay closed even for transit.
- Rules: game-2 rule set in repo (Expert Mode book + house global questions, weather readings with error, Expert cards).
- Events after real-world now: allowed, ruled per world_rules §7.9 (as in game 1).
- Viewing: TV-viewer view (never see/print hider location), reports to the owner in Chinese.
- Real now at setup: 2026-12-17T20:28Z (HTTP Date).
## Secrecy model
- Never open run/teams/blue/* (hider files) except format checks (tools/check_format.py). Referee reads them.
- Hider runs tools/hider_deck.py itself; referee audits the deck log.
## Agents (ids)
- referee: #4 <agent> (ctx 351k after task 19). #3 <agent> retired 375k; #2 <agent> 405k; #1 <agent> 401k.
- RED (seekers): <agent>
- BLUE (hider): <agent>
## Status
- clock: 2026-12-16T09:35Z — ROUND OVER: FOUND (Beco do Forno da Gale). BLUE score 2741.5 min (45 h 41.5 min). Secrecy lifted.
- outstanding question: none — GAME OVER (one round)
- active curses: Gambler's Feet 08:05Z-13:05Z (P2-GAMBLER); Passenger Princess 08:08Z-13:08Z (P2-PRINCESS: >=3 min standing/riding after new info); Impenetrable Fog 08:17Z-09:17Z (P2-FOG: when RED walks before 09:17Z, roll logged batch `hider_deck.py 1 roll 6 20`, send values + route to referee). SEABIRD 08:55Z-13:55Z auto-clear (verified, P2-SEABIRD): attempt = 5 min at water edge, GM rolls `tools/dice.py roll gm 100 1 Seabird attempt <n> <place>`: Tagus/Doca da Marinha <=80, Cruise Terminal pool <=30, small basin <=15-20. While active, BLUE may play no other curse.
- pending events (game-time order, referee task 10): [18:26Z DONE] SQ326 on-block FRA: wake BLUE (P2) + send RED notice: "SQ326 is at its gate in Frankfurt at 19:26 CET. Your first Schengen entry with EES registration at the transfer passport control is still ahead, and LH1172's boarding gate closes at about 20:20 CET: you cannot make LH1172." (RED through EES ~19:26Z, Schengen gates ~19:36Z; could switch to LH1118 MAD 21:15 CET / LH1138 BCN 21:20 CET; next-morning LIS options UX1159 06:30 CET, TP1041 06:45, IB529 07:15, LH1166 09:25 — facts only if asked). If RED keeps TP575: in terminal by 04:15Z 12-16; DELAY NOTICE ~04:20Z 'TP575 is delayed; new departure about 06:30 CET'; secret orders S3 TRIGGERED 12-16T05:12Z, S1 TRIGGERED 12-16T08:33Z (wake BLUE then); arrival times refined in referee r1_state.md (re-ask referee).
- 2026-12-17T20:29Z real: setup. d2 roll for hider (1=RED, 2=BLUE) -> 2: BLUE hides.
- RED opening (received): Q1 Photo Timelapse of the Sky asked 2026-12-15T01:00Z at Dhoby Ghaut; travel MRT NSL Dhoby Ghaut->City Hall, EWL ->Tanah Merah ->Changi Airport arr ~01:45Z, wait landside; WAKE after answer.
- OPEN QUESTION TO OWNER (21:40Z real): house rule for photos whose subject exists but is inaccessible now (closed at night): proposal = advance photos allowed (except timelapse/endgame); else 'I cannot answer' with same wording + normal draw (like official endgame rule); optional cheap re-ask. DECIDED by owner 21:45Z real: adopted incl. point 3 -> world_rules §5 + rulings G2-PHOTO-ACCESS. Told RED (with Q3). Told BLUE (with Q4). TODO: referee #2 in task 6.
- PUBLIC ORDER P1 (BLUE): Strongman when seekers' aircraft departs off-block on flight with sched block >=4h, if no other question-blocking curse active. SQ326 off-block ~04:58Z -> WAKE BLUE at that moment (referee to confirm exact time).
- Strongman ruling: count = 30+10*(2d6) rolled by BLUE at trigger; curse in effect when BLUE's 15 min end (~05:13Z if P1 at 04:58Z); RED ~10/min combined, min 5 min, ground only (not on aircraft). LH1104 doesn't operate Tue (public). FRA onward feasibility in referee r1_state.md (tell RED only when they pick).
- RED actions 03:08Z: no question until LIS; travel unchanged (SQ326->LH1172, fallback TP575); WAKE: on FRA arrival (connection status) or LIS landing, or earlier if a curse/event affects them.
- PUBLIC ORDER P2 (BLUE, wake only): fires at on-block of seekers' flight sched >=4h -> SQ326 FRA on-block 18:26Z (not for TP575).
- RED 05:13Z: push-ups at FRA LH1172 gate if >=15 min spare, else at LIS Aeroporto metro platform before first train.
- RED 18:26Z plan: EES transfer (~19:36Z Schengen gates) -> LH1118 FRA-MAD sched 20:15Z-22:55Z -> overnight MAD (check-in by 04:45Z) -> UX1159 MAD-LIS 12-16 sched 05:30Z-06:50Z (fallbacks IB529 06:15Z-07:40Z, TP1023 06:40Z-08:05Z) -> metro to Alfama. Push-ups MAD arrivals ~23:10Z, cleared ~23:17Z. WAKE: MAD arrival / curse cleared, then LIS landing. TP575 dropped -> referee must re-evaluate secret orders. Waiting BLUE P2 response, then referee task 11.
## EVENT QUEUE (referee task 11, RED via MAD) — tick off
- [x] 22:55Z LH1118 on-block MAD (merged into 23:17Z RED wake)
- [x] 23:17Z Strongman cleared -> RED woken (tell BLUE at next wake)
- [x] ~23:27Z RED landside MAD; overnight; 04:45Z at UX1159 check-in T2
- [x] 12-16 05:11Z UX1159 boarding -> ORDER S3: wake BLUE (sent; told BLUE Strongman cleared)
- [x] 05:31Z off-block (no notice)
- [x] 06:31Z ORDER S1: wake BLUE (sent)
- [x] 06:42Z ORDER S4: no action
- [x] ~06:46Z UX1159 lands LIS -> wake RED (sent) (on-block ~06:56Z, landside T1 ~07:16Z, no passport control)
- RED 23:17Z: no question until inside zone; LIS metro red Aeroporto->Alameda, green ->Martim Moniz exit ~07:45Z (referee to validate + S2). WAKE on LIS landing.
- RED 06:46Z: Q7 Matching Elevation Band asked at street-level exit Martim Moniz (time TBD by referee); metro red Aeroporto->Alameda, green ->Martim Moniz; then walk to Santa Luzia stop. Endgame status: referee keeps SECRET (not reported to GM).
## EVENT QUEUE (referee task 12, LIS)
- [x] 07:39Z ORDER S2: wake BLUE (sent)
- [x] 08:00Z Q7 Matching Elevation Band asked at Praca Martim Moniz metro entrance (38.7168,-9.1357), elev 23 m (band 0-50), deadline 08:05Z -> send to BLUE
- [ ] <=08:05Z answer -> referee verify -> RED (RED at 08:05Z ~300 m along Rua dos Cavaleiros; walk to Santa Luzia stop arr ~08:25Z, 1284 m +76 m climb)
- PROCESS: when waking BLUE, tell it to read only inbox entries dated at/before the wake time (referee marks entries 'read at/after <UTC>').
- INBOX TOOL (from 2026-12-17T23:25Z real): before EVERY wake of BLUE (or RED) run `.venv/bin/python tools/inbox.py release <team> <wake UTC>`. Referee #4 queues with inbox.py post. NOTE real-now in tasks 12/13 was misstated (+1h); harmless.
- INBOX: released to BLUE up to 08:06Z (1 msg).
- INBOX: released to BLUE up to 08:11Z. NEVER print the deck log on screen (BLUE note line 38 has a position detail).
- RED 08:11Z travel: walk (cursed) ~120 m W to Carris 734 stop Martim Moniz (38.7159,-9.1358) -> bus 734 towards Sta Apolonia, alight Rua dos Remedios (38.7121,-9.1271) unless changed while riding. Referee to time it (+ 734 real timetable 16 Dec).
- INBOX: released to BLUE up to 08:40Z.
- RED timeline: stop 816 Martim Moniz 08:20:30Z; bus 734 08:26Z; R. Remedios 08:40Z (Sta Apolonia ~08:42).
- NEW: tools/dice.py (owner's idea): RED rolls its own Fog dice (logged in run/referee/dice_log.jsonl). told RED 08:42Z; referee amendment recorded task 17 (replaces GM-batch procedure in P2-FOG). RED 08:23:30Z plan: stand still at R. Remedios stop until 09:17Z asking questions.
- INBOX: released to BLUE up to 08:45Z.
- INBOX: released to BLUE up to 08:50Z.
- RED plan: stand at R. Remedios stop until 09:17Z (Fog end), then walk W to Largo de Sao Miguel alleys.
- INBOX: 1 msg queued for BLUE readable from 08:55Z.
- RED 08:58Z: no questions; wait at R. Remedios stop to 09:17Z, then 5-leg beco search (see log). WAKE on found/route complete/event.
## POST-GAME TODO
- [x] tell teams; reflections in teams/red|blue/reflection.md
- [x] reveal to owner (BLUE plan/route/spot)
- [x] archived run/ -> games/2026-12-game2/ (private raw, incl. evidence) on 2026-12-18 real; session transcripts -> session_archive/<session>/
- [ ] recap artifact
- [ ] memory updates; ask owner before syncing public/ and pushing
