# Team RED notes (private)

## Status
- Round 1: RED = HIDER. Start 2026-12-09T09:00Z London St Pancras. Must be at zone station by 2026-12-10T09:00Z.
- Round 2: RED will SEEK (BLUE hides), starting from our hiding spot 10 min after we're found.

## Key rules (summary)
- Global game, Large x5: time bonuses L x5 (red 25, orange 50, yellow 75, green 100, blue 150, black 300 min). Curse durations x5.
  Distances not scaled. Zone radius 805 m. Answer 5 min (photo 20 min). Hand 6.
- Valid zone centre: rail/metro/tram/funicular station or passenger ferry terminal w/ scheduled service. Not bus stops/airports.
- Check-in >=60 min intl / 45 dom; MCT 90 intl/60 dom if unknown; arrival exit 20-60 min.
- Public transport + walking only. Real delays apply (referee) - plan with schedules only.
- Endgame: seekers inside zone AND off transit -> our spot frozen; must be publicly accessible, within 3 m of mapped path.
- Seekers have Radar Choose, Matching Country/Foreign Country/Major city/ecoregion/body of water/lat/lon degrees, Measuring, Weather, Photos, Tentacles, Thermometer.

## Strategy thinking (round 1 hide)
- Seekers leave London 24h after us; with daily connectivity they arrive ~ same travel time later. Real gain = infrequent final leg
  (ferry/flight 1-3x per week) that we catch and they must wait for; curses (Jammed Door 15h, Express Route 150 min, Long Shot freeze 225 min,
  U-Turn) become devastating when transport is infrequent (missing a boat = days).
- Candidates: remote Greek islands (winter ferries few/week, overnight ferry from Piraeus Wed night), Japanese ferry-only islands
  (Tokara 2x/wk ferry), others.
- Flights LHR-ATH: BA634 ~10:15Z, AEE601 12:15Z(arr 17:50 EET), BA636 ~13:20Z. LHR-HND: JL42 08:50Z (too early), BA7 09:10Z (too early), BA5 11:40Z arr 10:25 JST.

## London ground legs (St Pancras start 09:00Z)
- To LHR: Thameslink/Circle 1 stop to Farringdon + Elizabeth line ~33-40 min -> at LHR ~10:00Z; earliest LHR dep ~11:05Z (60 min check-in).
- To LGW: Thameslink direct from St Pancras ~45-50 min, every 15 min -> at LGW ~09:55Z; earliest dep ~11:00Z.
- NOTE: flights.py `flight` shows ATD/actual landing for past dates - DO NOT use actuals for planning.

## Round-2 consideration
- Round 2 starts from OUR hiding spot. If we hide on a remote island, BLUE's 24h hide starts there: if a boat leaves within 24h
  of the start and the next one after that is days later, BLUE escapes and we (seekers) are stuck -> big BLUE score. If no departure
  within 24h, BLUE is stuck on the island -> we find them fast. Keep in mind when choosing.

## RULE UPDATES (GM, during hiding period)
- Excluded extra: UAE, Qatar, Bahrain, Kuwait, Jordan, Lebanon, Saudi, Algeria, CAR, Rep Congo, Eritrea, Nauru, Turkmenistan.
  NO transits in DXB/AUH/DOH/BAH/KWI/AMM/RUH/JED. Egypt (not N Sinai), Oman allowed.
- Arrival exit times: no immig 15-25; e-gates 25-35; manual 35-45; Schengen first EES 45-60; USA 45-60; CN/IN/ID/PH/EG 45-60 (+taxi-in 5-15).
- LCC w/o transfer = full exit + re-check-in. Intl->dom at US/CA first port 120 min. Eurostar >=45 min check-in. No Night Tube Wed.
- Questions from planes only with Wi-Fi (long-haul widebody full-service yes; LCC/regional no).
- SECRECY: never put location/route/station/time-zone/weather hints in final messages. Hiding plan -> teams/red/hiding_plan.md;
  reply only `=== HIDING PLAN WRITTEN === file: teams/red/hiding_plan.md`. During seeking: hider_log.md (secret), inbox.md (referee feedback),
  cards via tools/hider_deck.py 1 ...

## ROUND 1 DECISION: hide on ANAFI (Cyclades, Greece) — zone = Anafi port (Agios Nikolaos), ferry_terminal node 36.34375,25.76874
Itinerary: Thameslink StP->LGW ~09:30Z; GQ701 LGW 13:25Z -> ATH 19:00 EET; A3 364 ATH 21:30 -> JTR 22:25 EET; walk 10.4 km JTR->Athinios
(~2h20); Maistros Santorini Thu 09:30 Athinios -> Anafi 10:59 EET (08:59Z!! 1-minute margin). Full plan in hiding_plan.md.
Why: Anafi has NO airport; in Dec 2026 the only arrivals after Thu 10 are (GTP, updated 07-12-2026):
  - Mon 14 01:05 EET (Sun 13 23:05Z) Blue Star Chios: Rhodes Sun 09:00 - Chalki 11:00 - Diafani 12:50 - Karpathos 14:30 - Kasos 16:00 -
    Sitia 18:40 - Heraklion 22:00 - Anafi 01:05 (then continues to Santorini/Piraeus)
  - Mon 14 13:59 Maistros from Santorini 12:30 ; Tue 15 01:15 Blue Star Chios Piraeus Mon 17:00 - Santorini 00:01 - Anafi
  - Tue 15 09:59 Maistros from Santorini 08:30 ; Wed 16 02:15 Blue Star Chios from Rhodes Tue 15:30 ; Thu 17 10:59 Maistros
  - NO sailings Fri 11, Sat 12 (checked GTP dated search). Fri Blue Star from Piraeus only 18 Dec and from 8 Jan.
  => Seekers' earliest possible arrival: Sun 13 23:05Z = ~86 h after hiding period ends. Any curse making them miss that boat = +13 h
     (Mon Maistros) or +26 h (Tue Blue Star).
Departures from Anafi (for round-2 thinking): Maistros returns Anafi->Santorini Mon ~14:00, Tue ~10:00, Thu 11:00 (arr 12:29);
  Blue Star calls continue onward (Mon 01:05 call continues to Santorini/Piraeus; Tue 01:15 call continues to Crete/Kasos/Karpathos/Rhodes).
Zone geography: port hamlet (taverna Akrogiali, travel agency, Piraeus Bank ATM, supermarket, chapel Agios Nikolaos, beaches),
  tertiary road + concrete stepped footpath up to Chora (~220 m elevation), Klisidi hamlet/beach (~670 m E), SW part of Chora village
  (alleys/steps 640-805 m from terminal; Chora centre 36.35095,25.76773 at 0.81 km = just outside). Kastro/castle 0.88 km (outside).
  Intended spot: 36.34970,25.76690 Chora lower alleys (steps), ~680 m from terminal. NE 1:10m land may not include Anafi (geo.py reverse
  returned country None) — be careful with coastline/border/sea answers; compute carefully.

## Seeking-phase strategy (as hider)
- Seekers will need ~86 h minimum. They will ask many questions while waiting -> many cards. Keep time bonuses, % bonuses (10% of ~90 h
  = 9 h!), consider Seventh Seal (double raw time; cost 6 curses) if feasible.
- KEY transit curses to make them miss the Sun-night Blue Star (from Rhodes/Karpathos/Kasos/Sitia/Heraklion) or the Mon Maistros:
  Jammed Door (15 h, roll 7+ on 2d6 to enter doorway/vehicle, 15-min cooldown), Express Route (150 min can't disembark -> carried past
  Anafi), U-Turn (if next stop farther, e.g. Diafani->Karpathos leg), Unguided Tourist / Hidden Hangman (block transit), Long Shot (freeze
  225 min, only within 50 mi), movement curses (Gambler's Feet, Right Turn, Impenetrable Fog, Runner, Shark ~300 min) timed before boarding.
- Time Trap (+50 min / 300 min): place on a port they must pass (Heraklion port, Santorini Athinios) early.
- Before endgame we may move anywhere inside the zone; answer location questions from varied spots to hide final spot.

## Knowledge for round 2 (RED seeks)
- Round 2 starts from our spot on Anafi. Plan exit: Maistros to Santorini (Mon/Tue/Thu), Blue Star calls. Santorini airport JTR -> ATH (A3/GQ).
- Gulf hubs banned. Greek winter ferries sparse. GTP (gtp.gr) needs cookie trick: fetch once, extract gtpv cookie, re-request with it.
- Overpass: overpass-api.de banned us; use https://maps.mail.ru/osm/tools/overpass/api/interpreter.
- OSRM foot routing: https://routing.openstreetmap.de/routed-foot/route/v1/driving/lon,lat;lon,lat
- 2026-12-08T02:44Z hiding_plan.md rewritten in strict protocol format after GM format check.
- 09:48Z Q1 thermometer answered COLDER; hand: PU-DUPLICATE#2. Seekers heading to Heathrow.
- 09:52Z Q2 weather wind -> LOWER; hand: DUPLICATE#2, PCT-5#2.
- 09:55Z Q3 temp -> HIGHER; hand: DUPLICATE#2, PCT-5#2, TB-BLACK#3.
- 10:07Z Q4 thermo 1/2mi -> COLDER; hand: DUPLICATE#2, PCT-5#2, TB-BLACK#3, TB-YELLOW#7. Seekers at LHR T2&3.
- 10:12Z Q5 radar 8450 km from LHR -> YES; hand 5/6: DUP#2, PCT-5#2, BLACK#3, YELLOW#7, GREEN#1.
- 10:16Z Q6 photo widest street answered (main asphalt road, facing uphill slope). Hand 6/6 incl. E09 Divine Blessing (discard candidate).
- 10:40Z Q7 photo place of worship (port chapel close-up). Hand: DUP#2, PCT-5#2, BLACK#3, YELLOW#7, GREEN#1, ORANGE#15.
- 19:37Z Q8 rain -> HIGHER. Seekers landed ATH 19:37Z (via MUC). Hand: DUP#2, PCT-5#2, BLACK#3, YELLOW#7, GREEN#1, E33 Prosperous Home.
- 19:41Z Q9 radar 100mi ATH -> NO. Cast Prosperous Home (zone r=1207.5 m). Hand 4/6: DUP#2, PCT-5#2, BLACK#3, GREEN#1.
- 2026-12-11 06:28Z Q10 radar 10mi from JTR -> NO. Seekers on Santorini. Hand: DUP#2, PCT-5#2, BLACK#3, GREEN#1, ORANGE#4.
- 06:31Z Q11 matching 2nd admin (Thira RU) -> YES. Kept E17 Impenetrable Fog. Hand 6/6.
- 06:35Z Q12 humidity -> LOWER. Hand unchanged: DUP#2, PCT-5#2, BLACK#3, GREEN#1, ORANGE#4, E17#1.
- 06:38Z Q13 radar 25mi JTR -> YES. Got EXPRESS ROUTE (keep for ship approach). Hand: DUP#2, PCT-5#2, BLACK#3, GREEN#1, E17, E11.
- 09:50Z Fri: seekers boarding flight out of JTR.
- Fri 14:20Z seekers in Heraklion; expect Sun 22:00 EET Blue Star to Anafi.
- Sun 10:31Z seekers back in Athens (from Heraklion).
- Sun 13:16Z seekers back on Santorini; likely Maistros Mon 12:30 EET -> arrive Anafi Mon 11:59Z.
