# Team BLUE notes (private) — game 2, round 1: BLUE = HIDER

## Status
- 2026-12-18 (real): rules read; map.md read; hiding_plan.md WRITTEN (format OK). Waiting for referee validation
  (inbox.md) and the GM's next message.
- SECRET PLAN: SQ368 SIN 13:00 -> MUC 19:10 CET; LH1780 MUC 21:10 -> LIS 23:30 WET; metro to Martim Moniz; walk to tram
  stop **Voz do Operário (28E), Lisbon** (38.71505, -9.12874). Fallbacks: Martim Moniz metro / Aeroporto metro / Munich.
  Provisional final spot: dead end of Beco do Forno da Galé (38.71066, -9.12969), ~495 m S. Details: hiding_plan.md,
  hider_log.md. Zone data: data/zone_ways.json (94.5 km of mapped ways in zone, 89 becos, 5 km of steps);
  data/route.py = walking router on those ways.
- Game clock at planning: 2026-12-14T01:00Z (Mon 09:00 SGT) at Dhoby Ghaut MRT (1.2996, 103.8453).
- Hiding period ends 2026-12-15T01:00Z. Real-world now ~2026-12-17T20:30Z (whole hiding period is in the past:
  referee applies ACTUAL times; I plan with SCHEDULED times only, ignore any actual/delay data I see).
- One round only; my score = the result.

## Rules digest (what matters to me as hider)
- World map minus exclusions (map.md). Middle East hubs (DXB AUH DOH BAH KWI AMM RUH JED) allowed for AIRSIDE
  transit only (owner exception); Israel/Palestine, Iran, Iraq, Syria, Yemen closed even for transit.
- Public transport only. Airport: ≥60 min before intl dep, ≥45 domestic. MCT else 60 dom / 90 intl; US/Canada
  first-port intl→dom 120 min. LCC w/o transfer or airport change = full exit + re-check-in.
  Arrival→outside: taxi 5/10/15 + no immig 15–25, e-gates 25–35, manual 35–45, EES/USA/China/India/Indon/Phil/Egypt 45–60.
  Walking 4.5 km/h real route; in-station change 5/10/15.
- Zone centre: rail station (heavy/metro/LRT/tram/funicular) or passenger ferry terminal. Radius 805 m.
  - Req A: on the LOCAL day the hiding period ends, departures with no gap >60 min 07:00–21:00 local (all lines/dirs).
  - Req B: same day, reachable from a commercial airport with ≥10 departures that day; every leg ≤2 h gap 07:00–21:00.
  - Cite both in SERVICE CHECK with sources.
- Endgame starts when seekers are inside zone AND off transit (I need not tell them). Then spot is final.
  Found at 10 ft (3 m) + spotted. If they leave zone ≥20 min, I may move again.
  Spot: public, no paid entry, within 3 m (horiz+vert) of mapped path/road, reachable without leaving zone,
  no harm/legal/social discomfort to reach.
- Score = hiding time (from end of hiding period; paused during Move and overdue answers) + time bonuses in hand
  (global = L×5) + % bonuses + awards.
- Expert book (Large) + house questions:
  - Matching (yes D2K1 / no D4K2): admin 1–4, Foreign Country, Major City (≥1M), Landmass, Elevation Band
    (<0,0–50,50–200,200–500,500–1000,1000–2000,2000–3000,>3000), Ecoregion (RESOLVE 2017), Major Ext Body of Water
    (IHO), Commercial Airport, Transit Line (seekers on moving transit, would it stop at my station), Degree Lat/Lon
    (whole, signed, no rounding), Park, Cinema, Zoo/Aquarium, Golf, Museum, Hospital, Library, House: Country.
  - Radar (yes D2K1 / no D4K2): ¼, 5, 10, 25, 50 mi; house 250, 1000, 2500 mi.
  - Thermometer (hotter=yes D2K1 / colder=no D4K2): 2, 5, 10, 25, 50 mi; house 1000 mi (flight start→arrival).
  - Weather (D2K1): temperature, humidity, wind, chance of rain, US AQI; noisy phone readings (`tools/weather_q.py hider`).
  - Photos (D1K1, 20 min): 20 Expert photos. Timelapse of the Sky = taken live (reveals day/night!). Endgame photos live.
    "A Random Location": referee rolls direction/distance; I walk there.
  - Re-ask = multiple cost. One outstanding question at a time. Answer 5 min (photos 20).
- Photos are pixel-objective descriptions (world_rules §6): no time-of-day/season words, no sun position unless sun in
  frame, no regional/style labels, no compass/coords. Text readable may be censored.
- Hand limit 6. Deck: base + Vol.1 + Sandman, Pocketwatch, Expert red TB (50 min global).
  TB global: red 25, orange 50, yellow 75, green 100, blue 150, black 300; Expert red 50; 5%/10% pct bonuses.
  Move: 300 min window (L60×5), discard hand, reveal station. Time trap: +50 min per 300 min.
- Curses: only one active curse that blocks questions/transit at a time. Curse durations L×5 (e.g. Jammed Door 15 h?
  referee sets), distances unscaled.
- Deck commands: `.venv/bin/python tools/hider_deck.py 1 draw N Qk-cat` → `keep ID..` ; `hand`; `play ID`; `note`.

## Information leakage I must manage
- Day/night & light in photos → longitude (time zone) + day length (latitude/season). Timelapse of the Sky is live.
- Weather questions: temperature Dec → hemisphere/altitude; humidity; rain.
- From Singapore, matching questions are all "no" (D4K2 for me) → early info for seekers = radars, weather, photos.

## Strategy thoughts (pre-map)
- Seekers' total time ≈ info delay + long-haul travel + regional narrowing + endgame. They can't do better than
  ~24 h behind my own route (same daily flights next day) — anything that makes them miss daily connections helps.
- Prefer: FAR from SIN (Americas ≈ antipode region; antipode of SIN ≈ 1.3S 76.2W, Ecuador/Peru) AND a DENSE rail
  network for the endgame (hundreds of stations: Mexico City, São Paulo, Buenos Aires, Santiago, NYC, Tokyo, London…).
- Also consider a slow final approach (connections with few flights/day) while still meeting Req B.
- Hiding period window: leave Dhoby Ghaut 09:00 SGT; EW line to Changi ~50–60 min → at airport ~10:00 SGT, so
  earliest realistic intl departure ≈ 11:00 SGT (03:00Z). Must be AT a valid station by 2026-12-15T01:00Z.
- Local time at end of hiding: Americas 12-14 evening (Req A day = Mon 12-14 local); Europe 12-15 02:00 CET (Tue).
- TODO once map is known: candidate routes with `tools/flights.py route SIN XXX`, confirm 12-14 STD/STA with
  `flight`; check visa/entry; pick zone + spot; standing orders.

## Why Lisbon / Voz do Operário (decided 2026-12-18 real)
- Reachable by 01:00Z only via daytime SIN departures (TK209 11:40, SQ318 12:45, SQ326 12:50, SQ368 13:00; AF181 11:00 too
  early). US west coast only LAX at 15:20 PST via TPE (useless). South America unreachable in 24 h.
- Lisbon ~7,385 mi from SIN (≈ farthest dense metro reachable); no SIN-LIS nonstop -> seekers need a connection.
- Zone 805 m around Voz do Operário covers all of Alfama, Castelo, Mouraria, Graça, São Vicente, Santa Apolónia — the
  densest alley maze in Lisbon (89 becos, steps). Includes metro Martim Moniz (687 m W) and Santa Apolónia (567 m E).
  Rossio (820 m) and Terreiro do Paço (~950 m) are just outside.
- Seekers' likely entries: Martim Moniz (W), Santa Apolónia (E), 28E stops along N-S axis, from Baixa/Sé (SW).

## Seeking-phase TODO (hider)
- Research final spot (photos/Commons/OSM): candidate official dead ends ("Sem saída"): Beco do Forno da Galé (495 m S),
  Beco do Azinhal (410 m S), Beco dos Cativos, Beco do Almotacé, Beco das Mil Patacas (nested off Beco da Lapa, 363 m SE),
  Beco do Penabuquel, Beco dos Cortumes (478 m), Beco dos Clérigos (237 m), Beco do Leão (368 m SW), Beco das Olarias,
  Beco do Forno (525 m W), Beco do Imaginário, Beco dos Cavaleiros (536 m W), Beco do Alegrete (552 m NW), Beco da
  Barbadela (605 m NW), Beco dos Armazéns do Linho (645 m SSW), Beco da Caridade (710 m SW).
- Prepare photo answers for the station (Voz do Operário stop: no interior -> "cannot answer" for Station's Interior),
  nearest street, tallest building, three trees, every rail stop in zone (many 28E/12E stops + metro Martim Moniz,
  Santa Apolónia; Funicular da Graça closed from 12-15 per Carris notice), etc.
- Precompute answers: nearest museum/hospital/library/park/cinema/zoo-aquarium/golf/airport (LIS), admin divisions
  (Portugal: district Lisboa (PT-11), municipality Lisboa, parish São Vicente), elevation band (stop ~80 m: 50–200),
  IHO sea (likely North Atlantic Ocean), major city (Madrid?), foreign country (Spain), landmass (Eurasia/Afro-Eurasia),
  ecoregion (RESOLVE: Iberian sclerophyllous and semi-deciduous forests?), lat 38 / lon -9.

## Round log (hider)
- 01:00Z zone fixed at Voz do Operário (arrived 00:41Z). EES-registered now.
- Q1 01:00Z Photo Timelapse of the Sky (seekers at Dhoby Ghaut -> Changi ~01:45Z, flight not chosen). Answered 01:13Z:
  clear dark sky, dull orange glow at bottom, few faint stars, nothing moving. Drew Endless Tumble -> cast 01:13Z
  (roll 3, effective): blocks their next question until they roll a die 30 m landing 5/6. Hand now empty.
- Seekers know: it is night where I am at 01:00Z, sky clear (=> roughly UTC-6..+4 band; Europe/Africa/Americas-east).
- Q2 02:05Z Photo Station's Interior (seekers cleared Endless Tumble 02:05Z at Changi car-park ramp). Answered 02:09Z
  "I cannot answer the question" (on-street tram stop, open shelters only). Drew yellow TB (75 min), kept. Hand: [yellow 75].
- Seekers now know: night at 01:00Z, clear sky, a bright star high in the frame; station has no interior (street-level stop).
- Q3 02:10Z Photo Nearest Street. Walked to Rua Leite de Vasconcelos (plain 1950s apartment street, 370 m NE). Sent
  02:20Z: night, asphalt road, parked cars both kerbs, pale stone-paved sidewalk, 6-8 storey plain apartment facades.
  Drew 10 % bonus, kept. Hand: [yellow 75, 10 %].
- Q4 02:21Z Photo Three Buildings from station. Walked back to stop, photo 02:31Z from NE platform facing SW: grey-blue
  corner bldg (behind opposite shelter), red bldg with iron balconies, beige bldg with green roll-down door; rails +
  overhead wires. Sent 02:32Z. Drew Strongman (kept; public order P1: cast when they depart on a >=4 h flight).
  Hand: [yellow 75, 10 %, Strongman]. RISK: Q4 is quite revealing (tram rails, old Iberian-looking buildings).
- Referee checks with Lisbon tree inventory + aerial imagery; Mapillary works with public token (see hider_log sources).
- NEW HOUSE RULE: earlier photos allowed (record when/where); "cannot answer" also if subject exists but not photographable.
- Q4 re-answer accepted (02:40Z, corrected). Q5 02:41Z Tallest Building >3 storeys from station: red no. 1 across the
  street from 14801, 0.5x landscape tilted up. Sent 02:49Z. Drew "Discard me" (kept). Hand: [yellow 75, 10 %, Strongman,
  Discard me]. Seekers still at Changi T3 landside, no flight chosen (02:41Z).
- Q5 corrected (+ "one bright star just above the roofline" — referee's night-sky rule: stars < mag 1 in frame must be
  mentioned!). Q6 02:50Z Photo Coastline: coastline IS in zone (NE coast 520 m). Walked to Doca da Marinha promenade
  (720 m S), photo 03:06Z facing SSE across dock basin to the estuary (bridge/statue/cruise quay kept out). Sent 03:07Z.
  Drew yellow 75 (kept). Hand 5/6: [yellow 75, yellow 75, 10 %, Strongman, Discard me]. Next draw may force a discard
  (hand limit 6) — discard order: Discard me first.
- 04:58Z P1 fired: seekers on SQ326 SIN->FRA (sched arr FRA 19:30 CET = 18:30Z). Cast Strongman: 70 push-ups
  (roll [3,1]); effective ~05:13Z. Hand now 4/6: [yellow 75, yellow 75, 10 %, Discard me]. No curses in hand.
- THREAT: from FRA, LH1172 20:40 CET -> LIS 22:50 WET exists (I saw it daily). Seekers could be in my zone ~00:00Z 12-16.
  Next wake: finalise the endgame spot (research with Mapillary + OSM), prepare likely photo answers in advance
  (house rule allows pre-taken photos except timelapse/endgame) — e.g. Every Rail Stop in Zone, Station Platform,
  Three Trees, Any Building, Widest Street, Sports Field, Largest Inland Body of Water (none? check), Roundabout.
- 18:26Z P2 fired (seekers on-block FRA, Strongman not yet done). FINAL SPOT decided: dead end of Beco do Forno da Galé
  (38.71066, -9.12969), see hider_log. S4 position rule added (at spot when seekers within 15 km). Waiting at Rua da Galé.
- Night photos reveal less -> no pre-taken daylight photos. Endgame: station-based photos -> "cannot answer".
- 2026-12-16T05:11Z S3 fired: seekers boarding UX1159 MAD->LIS (05:30Z->06:50Z). Strongman cleared 12-15 23:17Z (in MAD).
  No curses to cast. Moved to final spot 05:15Z. Expect them in zone ~07:40Z (dawn; sunrise ~07:47).
- 06:31Z S1 fired (seekers in flight ~50 km out). At final spot, nothing to play.
- 07:39Z S2 fired (seekers on metro to Alameda). Referee: ENDGAME starts 07:57Z. Spot final: Beco do Forno da Galé dead end. Answer everything live from the spot; station photos -> 'I cannot answer the question.'
- Q7 08:00Z Matching Elevation Band (seekers at Martim Moniz, 23 m): spot 34 m -> YES. Kept 10 % #2 over Cairn. Hand 5/6: [yellow 75 x2, 10 % x2, Discard me]. Seekers entered zone at Martim Moniz (W) — ~900 m walk from my spot.
- Q8 08:03Z Matching Hospital: YES (both Hospital de São José - Consultas Externas). Kept + cast Gambler's Feet 08:05Z (roll 3) -> 300 min to 13:05Z. Hand 5/6.
- Q9 08:06Z Radar 1/4 mi from Rua Fernandes da Fonseca: NO (0.76 km). Kept Passenger Princess (cast 08:08Z via Discard me, 300 min to 13:08Z) + Expert red 50. Hand 5/6: [yellow 75 x2, 10 % x2, red 50]. Active curses: Gambler's Feet (to 13:05Z), Passenger Princess (to 13:08Z).
- Q10 08:11Z Photo Tallest Structure in sightline (endgame, live): end-of-alley 4-storey house, grey overcast/mist. Drew Draw1-expand1 (played, limit 7) -> Impenetrable Fog (cast, roll 2). Hand 5/7: [yellow 75 x2, 10 % x2, red 50]. Active curses: Gambler's Feet (->13:05Z), Passenger Princess (->13:08Z), Impenetrable Fog (duration per referee).
- Q11 08:40Z Matching Museum (seekers at Rua dos Remédios, nearest Museu do Fado): NO (mine Artes Decorativas 170 m vs Fado 177 m). Kept red 25 x2. Hand 7/7: [yellow 75 x2, 10 % x2, red 50, red 25 x2]. Fog until 09:17Z.
- Q12 08:45Z Matching Library: YES (Biblioteca do Exército). Kept 10 % #4, discarded red 25 #11. Hand 7/7: [yellow 75 x2, 10 % x3, red 50, red 25].
- Q13 08:50Z Selfie In Front: back to the dead-end house, background plaster walls, dim/damp. Played Discard1Draw2; cast Seabird (question-blocking until a bird photo within 3 m of water, auto-clear L60x5). Hand 6/7: [yellow 75 x2, 10 % x3, red 50].
