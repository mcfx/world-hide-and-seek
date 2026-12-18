=== HIDING PLAN ===
Team BLUE (hider), game 2 round 1. Planned at game clock 2026-12-14T01:00Z with SCHEDULED times only.

ITINERARY:
0. Walk + MRT, Singapore: Dhoby Ghaut (NS) -> City Hall (1 stop) -> change to EW eastbound -> Tanah Merah -> change to
   CG branch -> Changi Airport. Dep 2026-12-14T01:00Z (09:00 SGT), arr Changi Airport MRT ~2026-12-14T01:50Z
   (09:50 SGT). Headways NS/EW 2-5 min, CG ~7-10 min (SMRT/LTA). At check-in >= 3 h before departure.
1. Flight SQ368 Singapore Airlines, SIN (Changi) -> MUC (Munich), sched dep 2026-12-14T05:00Z (13:00 SGT),
   sched arr 2026-12-14T18:10Z (19:10 CET). Source: tools/flights.py flight SQ368 (FlightRadar24, 2026-12-14 STD 13:00
   / STA 19:10); FlightAware route SIN-* list shows SQ368 daily 13:00.
2. Transfer at MUC, non-Schengen -> Schengen: first Schengen entry with EES registration at the MUC transfer passport
   control (allow taxi-in 10 + 45-60 min), then Schengen gates. Connection 2 h 00 (scheduled), above MUC MCT.
3. Flight LH1780 Lufthansa, MUC -> LIS (Lisbon Humberto Delgado, T1), sched dep 2026-12-14T20:10Z (21:10 CET), sched arr
   2026-12-14T23:30Z (23:30 WET). Source: tools/flights.py flight LH1780 (FR24: operates daily 12-13/12-14/12-15,
   STD 21:10 / STA 23:30); FlightAware route MUC-LIS.
4. LIS arrival is Schengen-internal (no immigration): taxi-in 10 + exit 15-25 min -> at "Aeroporto" metro station
   (under T1 arrivals) ~2026-12-15T00:00Z.
5. Metro de Lisboa red line Aeroporto -> Alameda (9 stops ~16 min; late-evening headway 9'45"), change to green line
   (~5 min) Alameda -> Martim Moniz (4 stops ~6 min; headway 9'20"). Metro open 06:30-01:00, entry until 01:00 guarantees
   travel to any station of the line. Sched arr Martim Moniz ~2026-12-15T00:30Z-00:45Z.
   Source: metrolisboa.pt "Horários e frequências" (evidence 20261217T210543Z-b8f10a72).
6. Walk Martim Moniz -> Voz do Operário tram stop: 842 m on OSM ways (Rua da Palma, Rua Fernandes da Fonseca, Rua dos
   Cavaleiros, Largo do Terreirinho, Calçada de Santo André, Calçada da Graça, Rua de Santa Marinha, Rua de São Vicente,
   Rua da Voz do Operário), ~60 m of climb, ~15-17 min. Arr ~2026-12-15T00:47Z-00:58Z (see FALLBACKS for the cut-off).

ZONE STATION: Voz do Operário — Carris tram stop on line 28E (Martim Moniz – Campo de Ourique/Prazeres), Rua da Voz do
   Operário, São Vicente parish, Lisbon, Portugal. Map icon: OSM node 4734015849 at 38.71505, -9.12874 (the
   opposite-direction stop node 4381810059 is 6 m away at 38.71500, -9.12876; Carris stop ids 14802 / 14801).
   Valid: rail-based (tram) stop with scheduled service, on the map (Portugal, no exclusion), meets A and B below.
   Zone = 805 m around 38.71505, -9.12874.

SERVICE CHECK:
   Requirement A (local day of the end of the hiding period = Tuesday 2026-12-15, WET = UTC+0):
   Carris 28E stop timetables requested for Date=2026-12-15 (official carris.pt GetBusStopTimes; the response is labelled "Timetable in Effect: Week - School Vacations"; if a school-period variant applies instead, Transit app also lists 28E "every 14 min" — either way far inside 60 min):
   - stop 14802 (towards Campo de Ourique): 05:53, 06:07 ... then every 8-11 min all day, 20:00-23:43 every ~14 min.
     07:00-21:00 departures: 07:00 09 18 27 39 50, 08:01 12 23 34 45 56, ... 19:00 ... 20:00 14 28 41 55, 21:09.
     Largest gap 07:00-21:00 = 14 min (20:00-20:14 etc.).
   - stop 14801 (towards Martim Moniz): 07:02 16 31 48, 08:07 21 32 43 54, ... 20:06 ... 20:55, 21:00 ... last 23:55
     (+ 00:09-00:51). Largest gap 07:00-21:00 = 19 min (08:07-08:21 is 14; 07:31-07:48 is 17; 07:48-08:07 is 19).
   - Both directions combined: no gap > 19 min between 07:00 and 21:00 (requirement <= 60 min). PASS.
   Sources: evidence 20261217T210551Z-ce13c952 (stop 14802, dir 1) and 20261217T210557Z-d14ac8e2 (stop 14801, dir 2);
   route page evidence 20261217T210540Z-e46007d4; Carris service-changes list for December 2026 shows no 28E change
   (evidence 20261217T210543Z-4fce7a0e). Copies also in run/teams/blue/data/.
   Requirement B (same day): from LIS (Lisbon Humberto Delgado Airport), a commercial airport with far more than 10
   departures on 2026-12-15 (FlightAware sample of one day: LIS->MAD 20, LIS->LHR 11, LIS->OPO 9, LIS->FRA 5 direct
   departures, i.e. >= 45 on four routes alone):
   - Leg 1 Metro red line Aeroporto -> Alameda: weekday headways 6'00" (07:10-09:45), 7'05" (09:45-16:30), 6'00"
     (16:30-19:30), 7'05" (19:30-20:30), 8'10" (20:30-22:30). Largest gap 07:00-21:00 ~9'45" (06:30-07:10 band). PASS.
   - Leg 2 Metro green line Alameda -> Martim Moniz: weekday headways 6'25" / 5'10" / 5'50" / 5'05" / 5'40".
     Largest gap 07:00-21:00 ~6'25". PASS.
   - Leg 3 walk Martim Moniz -> Voz do Operário 842 m (walking legs are fine); alternatively tram 28E from Martim Moniz
     (every 8-15 min). PASS.
   Source: metrolisboa.pt Horários e frequências (evidence 20261217T210543Z-b8f10a72); Carris 28E (above).

ARRIVAL AT ZONE: 2026-12-15T00:47Z-00:58Z (scheduled-based estimate; at the stop before 2026-12-15T01:00Z)
   SPOT: at 01:00Z standing at the Voz do Operário stop (38.71505, -9.12874). Intended final hiding spot (provisional,
   may be refined before any endgame and logged in hider_log.md): the dead end of Beco do Forno da Galé, a short public
   pedestrian dead-end alley off Rua da Galé in lower Alfama (OSM way 104595551, "Fim: Sem saída"), end node
   38.71066, -9.12969 — ~495 m from the station, on the mapped alley itself (0 m from a mapped path), street level,
   no entry fee, public at all hours.

FALLBACKS:
   - Metro timing: if I come out of Martim Moniz metro after 2026-12-15T00:44Z (i.e. cannot walk the 842 m by 01:00Z),
     I stay at Martim Moniz metro station (green line; OSM way 898593442, 38.71750, -9.13601; Req A metro 06:30-01:00
     every <= 6'25" in 07:00-21:00; Req B = legs 1-2 above) and declare it my station.
     If the metro is already closed / I am not on it by 01:00Z, I stay at Aeroporto metro station (red line terminus at
     LIS T1, OSM way 760887331, 38.76862, -9.12827; Req A/B as above) and declare it.
   - SQ368 late so that I cannot make LH1780 (EES + MCT), or LH1780 cancelled: no later MUC-LIS/OPO flight that night.
     Then I take S-Bahn S8/S1 from München Flughafen into Munich (every 20 min, last trains after 00:00 CET) and declare a
     valid central Munich station reached before 2026-12-15T01:00Z (02:00 CET), default München Ostbahnhof
     (S-Bahn trunk + U5; Req A trivially met; Req B: MUC airport -> S8 every 20 min). If even that is impossible, I stay at
     München Flughafen Terminal S-Bahn station (S1/S8, every 10-20 min).
   - LH1780 diverted/delayed into LIS after ~00:15Z: Aeroporto metro rule above.
   - SQ368 cancelled at SIN (before 13:00 SGT): TK209 SIN 11:40 is gone by then; take SQ326 SIN 12:50 -> FRA 19:30 CET and
     the LH1172 FRA 20:40 -> LIS 22:50 if the referee rules the 70-min EES connection feasible; otherwise stay in Frankfurt
     and declare Frankfurt Flughafen Regionalbahnhof (S8/S9, every 15 min) or a central Frankfurt station.
