# Jet Lag Hide + Seek — WORLD GAME: rules for this simulation

This file is authoritative for the simulation. It adapts the official home game (the full official text of every rule, question and card is built locally into
`rules/generated/` by `tools/import_rules.py`; it is not part of this repository) to a **global** map, following the rulebook's own
note for global games: *"Hiding periods would last 24 hours. Scalable time bonuses, time penalties, and time limits
would follow large-scale values multiplied by 5."* Where this file is silent, the official LARGE-game rules apply.

## 1. Setup

The concrete values below (start time and place, passports, round order) were game 1's settings; the GM sets them
anew for each game and announces them at the start.

- **Teams**: Team RED and Team BLUE, 2 players each. A team always acts as one unit and stays together (house rule:
  teams may not split up). Both teams hold **Singapore passports**.
- **Rounds**: each team hides once (2 rounds). Order was decided by die roll. The longer hiding time wins.
- **Round 1 start**: **Wednesday 2026-12-09 09:00 UTC (= 09:00 GMT London)**, both teams at **London St Pancras
  International** (51.5319, -0.1263). Round 2 starts 10 minutes after the round-1 hider is found, from the hiding spot.
- **Clock**: all game times are written in UTC with a `Z` suffix (e.g. `2026-12-10T14:05Z`); add local time in
  brackets when useful. The game master (GM) owns the clock.
- **No rest periods**: the game runs continuously. Players are assumed to sleep on transit/at stations as needed.
  Transit operating hours (no night metro, no flights) are the natural limit.

## 2. Map, transit, borders

- **Map**: the whole world except (a) Antarctica, (b) countries/territories a Singapore passport holder cannot enter
  without a visa obtained in advance from an embassy (e-visas, ETAs, ESTAs and visas on arrival are fine and are
  assumed to be approved instantly), and (c) areas with active armed conflict or where Singapore's MFA advises
  against all travel (e.g. Ukraine, Russia, Belarus, Israel/Palestine, Syria, Yemen, Afghanistan, Iran, Iraq, Libya,
  Sudan, South Sudan, Somalia, Mali, Niger, Burkina Faso, Haiti, North Korea, Myanmar, Venezuela). The referee rules on
  edge cases and records the ruling. Places outside the map **do not exist** for questions (null answers count as
  answered and the hider draws).
- **Allowed movement**: walking and **public transport only**: scheduled commercial flights, trains (incl.
  high-speed), metros, trams, light rail, scheduled buses and coaches (incl. airport buses), ferries, cable cars,
  funiculars. **No** taxis, rideshare, rental cars, private hire, hitchhiking, charter flights.
- **Flights**: any scheduled commercial flight that really operated (for dates already in the past in real life) or
  is really scheduled (for future dates). Seats are assumed available on every flight. Budget is unlimited.
  - Must be at the airport check-in ≥ 60 min before an international departure, ≥ 45 min before a domestic one
    (referee may vary by airport, e.g. US/Israel-style security, Schengen internal).
  - Minimum connection time: the airport's published MCT if known, else 60 min domestic / 90 min international.
  - After landing, allow realistic deplaning + immigration + baggage-free exit (referee estimates, typically 20–60 min).
  - **Real-world delays apply**: for dates up to real-world "now" (get it from an HTTP `Date` header; this machine's
    system clock is wrong), the referee uses the actual
    departure/arrival times recorded by FlightRadar24. Cancelled = didn't happen. For future dates, scheduled times.
  - **Players must plan using schedules only** (STD/STA). Do not use knowledge of actual delays/cancellations when
    choosing a flight — you only learn them from the referee as they happen.
- **Trains/buses/ferries**: real timetables where findable; otherwise the referee uses realistic published journey
  times and frequencies.
- **Valid hiding-zone centres**: any **rail-based station** (heavy rail, metro/subway, light rail, tram stop,
  funicular) or **passenger ferry terminal** with scheduled service, inside the map. Not bus stops, not airports
  themselves (an airport's rail station is fine). The station must also meet both service requirements below.
- **Service requirement A, the station itself** (after the show's Japan-season practice of at least one train an hour;
  a house rule, not in the home rulebook): on the local calendar day the hiding period ends, the station has scheduled
  passenger departures with **no gap longer than 60 minutes between 07:00 and 21:00 local time**, counting every line
  and direction that calls there. At a ferry terminal only ferry departures count.
- **Service requirement B, the last mile** (added for the global game): on that same day the station is reachable
  from a **commercial airport with at least 10 scheduled departures that day** by a public-transport route on which
  **every leg runs with no gap longer than 2 hours between 07:00 and 21:00 local time** (walking legs are fine). An
  island or valley served by a few boats, buses or flights a day fails, even if the station itself has hourly trains.
- Both requirements are checked against real published timetables. The hider cites them in the hiding plan
  (`SERVICE CHECK` field) and the referee verifies them. A new zone established with the Move card must meet them too.
  If the hider ends the hiding period at a station that fails, the referee assigns the nearest station (by walking
  route) that meets both requirements; if the hider cannot reach it within 60 minutes, the round counts as found at
  the end of the hiding period.
- **Hiding zone radius**: **½ mile (805 m)** around the station's map icon (official LARGE value; not scaled).

## 3. Round structure

1. **Hiding period: 24 hours.** The hider travels (public transport) to any valid station. Seekers stay at the
   starting location, ask no questions and do nothing game-related. At the end of the hiding period the hider must be
   at a valid station; it becomes the centre of the hiding zone (the hider names "their" station).
2. **Seeking**: the hider must stay inside the zone. Inside it they may move freely until the endgame. The hider's
   **score clock runs from the end of the hiding period** until they are found (paused during Move, and paused while
   an answer is overdue).
3. **Tracker**: the hider always knows the seekers' live location. The seekers never know the hider's location.
4. **Endgame**: begins once the seekers are inside the hiding zone **and off transit**. From that moment the hider's
   spot is final: they must stay put at a publicly accessible spot within ~3 m (10 ft) of a mapped path or road. The
   hider is **found** when the seekers are within 5 ft and have spotted them.
5. **Score** = hiding time + time bonuses in hand at the end (Duplicate may copy one) + percentage bonuses (on raw
   hiding time) + bonuses awarded during play (curse penalties, time traps, etc.).

## 4. Scaling for the global game ("Large ×5")

Cards print values as `[S x, M y, L z]`. In this game:
- **Times scale ×5 from the L value**: time bonuses, minutes-based awards to the hider (Water Weight, Egg Partner,
  Lemon Phylactery, Travel Agent souvenir, Endless Tumble…), curse **durations** (Jammed Door, Gambler's Feet,
  Right Turn, Shark, Runner, Passenger Princess, Zipped Lip, Express Route, Long Shot freeze, Seabird auto-clear,
  Plagued World duration…), minutes-of-time-bonus casting costs (Data Leak, Runner, Prosperous Home, Express Route),
  the Move window (300 min), Time Trap (every 300 min, +50 min).
- **Stay at the L value (not scaled)**: all **distances**; answer windows (5 min; photos 20 min); short
  re-attempt/wait/performance timers (Jammed Door doorway cooldown 15 min, Pong Champion wait between attempts,
  Bird Guide max filming 15 min, Labyrinth drawing time 30 min, Travel Agent dwell 10 min, Hangman timers, U-Turn
  service window 1 h, Hide-and-Seek-Ception and similar task timers).
- `rules/generated/cards.json` gives every time bonus its global value (`minutes_global`). Everything else (Move,
  Time Trap, curses) carries the printed [S/M/L] values: convert
  with the rule above; the referee's ruling (logged in the referee's rulings file) is final.
- **Hand limit**: 6 (official).

## 5. Investigation book (what seekers may ask)

Official LARGE book: all 80 questions in `rules/generated/questions.json` (`standard`) (Matching 20, Measuring 20, Thermometer 4,
Radar 10 incl. "Choose", Tentacles 8, Photos 18) with official rewards and answer times:
Matching D3K1, Measuring D3K1, Thermometer D2K1, Radar D2K1, Tentacles D4K2, Photos D1K1 (20 min).

**Added for the global game**:
- House question **Matching: Country** — "Is your current country the same as mine?" (D3K1). Country =
  sovereign state; dependent territories with their own ISO 3166-1 code (Hong Kong, Puerto Rico, Greenland…) count
  as separate countries.
- **Expert Mode additions** (rewards per Expert Mode: on a **yes** answer Draw 2 Keep 1; on a **no** answer
  Draw 4 Keep 2; Weather always D2K1; Expert photos D1K1, 20 min):
  - Matching: Foreign Country (nearest country other than the one each player is in, measured to its nearest
    territory), Major City (city proper population ≥ 1,000,000 per Wikipedia; nearest one), Elevation Band
    (bands: <0, 0–50, 50–200, 200–500, 500–1000, 1000–2000, 2000–3000, >3000 m), Terrestrial Ecoregion (RESOLVE
    Ecoregions 2017), Major External Body of Water (nearest named ocean/sea/gulf/bay per IHO sea areas), Degree of
    Latitude (integer part, sign included), Degree of Longitude (integer part, sign included), Zoo or Aquarium.
  - Weather: "Is your [Temperature / Humidity / Wind Speed / Chance of Rain / Air Quality (US AQI)] higher or lower
    than mine?" — real data at the moment of asking (`tools/geo.py weather`). If equal, hider chooses.
  - Expert photos (those not already in the base book): Timelapse of the Sky, Nearest Street, Selfie From Above,
    Selfie In Front, Selfie From Below, Three Trees Nearest to Your Station, Tallest Building Above Three Stories
    Visible From Station, Three Buildings Visible From Your Station, Transit Station Platform, A Roundabout,
    Coastline, Largest Inland Body of Water, Your Station's Interior, A Sports Field, Every Rail Stop in Your Zone
    Apart From Your Station. (Framing rules: `rules/generated/questions.json`, `expert` → photos.)
- Every question may be asked once; asking again costs double/triple… (official re-ask rule). Only one question may
  be outstanding at a time.

**Definitions ("the mapping app" = OpenStreetMap)**: all "nearest X" use OSM objects measured to their map
icon/centroid (`tools/geo.py poi`). Museum `tourism=museum`; Zoo `tourism=zoo`; Aquarium `tourism=aquarium`;
Amusement park `tourism=theme_park`; Golf course `leisure=golf_course` (not miniature); Movie theater
`amenity=cinema`; Hospital `amenity=hospital`; Library `amenity=library`; Park `leisure=park`; Mountain
`natural=peak` (named); Foreign consulate `office=diplomatic` + `diplomatic=consulate|embassy` (exclude honorary);
Body of water: named `natural=water` (no pools) or sea; Rail station: `railway=station` / `station=subway|light_rail`;
High-speed line: OSM `highspeed=yes` lines (or official HSR); Commercial airport: OurAirports large/medium airport
with scheduled service (`tools/geo.py airports`); Coastline and international borders: Natural Earth 1:10m
(`tools/geo.py coast|border`); Admin divisions: OSM/Nominatim per country (1st = state/province/region etc.,
as the official book defines). Station name (for name length): OSM `name:en` if present, else `name`.

## 6. Simulation conventions

- **Photos** cannot really be taken: the hider sends a **"photo" = a precise, honest description** of exactly what
  a real photo meeting the framing rules would show at their real location. It must be grounded in real-world sources
  about that exact place (OSM, Wikipedia/Commons descriptions, websites). Seekers may research freely but **not with
  Google Street View**. The description is **pixel-objective**: it may contain only what a viewer could see in the
  image itself.
  - **Allowed**: objects, materials, colours, layout and position in the frame; sizes as a viewer would estimate them
    by eye; readable text (which may be censored, as in the real game); sky state (clear, haze, cloud cover); light
    quality (bright, dull, flat); shadows as seen in the frame — their direction relative to the frame (falling
    left, right, towards the camera) and their length relative to the object casting them; the sun's position in the
    frame **only if the sun itself is in the frame**.
  - **Forbidden**: time-of-day or season words ("midday", "morning", "winter sun"); the sun's position when it is not
    in the frame ("sun behind-left", "low sun"); computed values (sun elevation, bearings, compass directions,
    coordinates); regional or style labels ("Cycladic", "Aegean scrub", "Mediterranean", "typical of X"); species,
    model or brand names a viewer could not read or recognise from the image alone; anything heard, smelled or known
    from outside the frame.
  - **Referee check in both directions**: the referee verifies the description against the real place and the real
    light and weather at that moment, strips anything forbidden, and corrects errors **using only allowed wording**
    (e.g. "shadows fall towards the lower left and are about twice as long as the posts", never "low sun from the
    right"). A description that cannot be fixed this way is sent back to the hider within the answer window.
- **Physical tasks** (curses like Pong Champion, Cairn, Bird Guide, Featherless Flight…) are resolved by the referee
  setting realistic success probabilities/time costs; the GM rolls the dice. Players state their approach.
- **Answers must be truthful** (except Curse of the Trickster). The referee verifies every answer against real data;
  wrong answers are corrected before the seekers see them.
- **Information separation**: each team only knows what it would know in the real game. Agents must only read
  `rules/`, `protocol/`, `tools/`, `data/` and their own `run/teams/<team>/` folder — never `run/gm/`, `run/game/`, `run/referee/` or the other
  team's folder.
- **Tools** (run with the project's virtualenv Python; see README):
  - `tools/flights.py route ORIG DEST` — direct + connecting itineraries (FlightAware; window ≈ real-life yesterday..tomorrow;
    schedules repeat, so use it to learn which flights exist, then confirm the date with `flight`).
  - `tools/flights.py flight BA117` — a flight number's scheduled times per date (≈7 days back to 7 days ahead in real life).
  - `tools/flights.py airport SIN` — airport info + timezone.
  - `tools/geo.py …` — distances, geocoding, admin divisions, nearest airports/POIs, coast/border distance,
    elevation, local time, radar circle test, weather. Run without arguments for help.
  - `tools/evidence.py fetch URL` — keep a raw copy of a page you rely on. Lookups by the two tools above are kept
    automatically in `run/referee/evidence/`, which only the referee reads.
  - Plus WebSearch / WebFetch for timetables (trains, ferries), airline schedules, maps, Wikipedia.

## 7. Referee rulings (public, binding)

Set during game 1 and kept as precedents for later games unless the GM announces a change. Further rulings live in
`run/referee/rulings.md` (game 1's are in `games/2026-12-game1/referee/rulings.md`).

1. **Additional map exclusions**: Algeria, Central African Republic, Republic of the Congo, Eritrea, Nauru,
   Turkmenistan (embassy visa needed); **UAE, Qatar, Bahrain, Kuwait, Jordan, Lebanon** (Singapore MFA regional
   "defer all travel" advisory since 28 Feb 2026, still in force) and **Saudi Arabia**. **Transiting/connecting or
   stopping in an excluded country is forbidden** (no DXB, AUH, DOH, BAH, KWI, AMM, RUH, JED…). Overflying on a
   nonstop flight is fine. Egypt (except North Sinai) and Oman are on the map.
2. **Entry (Singapore passport)**: UK ETA, US ESTA, Canada eTA, Australia ETA, NZeTA — approved instantly. China
   visa-free 30 days. Korea no K-ETA needed. Schengen EES registration on first entry (slower immigration).
3. **Airports**: be at the terminal ≥ 60 min before international departures, ≥ 45 min before domestic /
   Schengen-internal / UK–Ireland flights. Connections: published MCT, else 60 min domestic / 90 min international;
   international→domestic at a US/Canada first port of entry 120 min. Low-cost carriers without transfer product and
   airport changes = full exit + re-check-in.
4. **Arrival → outside terminal** (hand luggage only), after taxi-in 5/10/15 min by airport size: no immigration
   15–25 min; e-gates 25–35; manual immigration 35–45; Schengen first EES entry 45–60; USA 45–60;
   China/India/Indonesia/Philippines/Egypt 45–60.
5. **Ground**: walking 4.5 km/h on the real route; real timetables; in-station changes 5/10/15 min by size; Eurostar
   ≥ 45 min check-in; China HSR 30 min; Spanish HSR 15 min. No Night Tube on Wednesdays. Dover ferries take no foot
   passengers.
6. **Flight data**: FlightRadar24 times are local; ATD = wheels-off. Cancelled flights did not happen.
7. **Questions from a plane** only if the flight has Wi-Fi (default yes for long-haul widebodies of major
   full-service carriers; no for low-cost and regional flights).
8. Global curse values: see world_rules.md §4 (L×5 for durations/awards/time-costs). Exact per-curse values are set by
   the referee when a curse is cast.
9. **Events after real-world "now"** (user decision in game 1): the referee rules future events from
   published timetables and the latest available forecasts — transport operates as scheduled unless the forecast weather
   reaches cancellation level (referee judgement, logged); weather questions use the Open-Meteo forecast for that hour
   as fetched at evaluation time. Results stand even if reality later differs (a post-game check will note differences).
