# Jet Lag Hide + Seek — WORLD GAME: rules for this simulation

This file is authoritative for the simulation. It adapts the official home game (the full official text of every rule, question and card is built locally into
`rules/generated/` by `tools/import_rules.py`; it is not part of this repository) to a **global** map, following the rulebook's own
note for global games: *"Hiding periods would last 24 hours. Scalable time bonuses, time penalties, and time limits
would follow large-scale values multiplied by 5."* Where this file is silent, the official LARGE-game rules apply.

## 1. Setup

The concrete values below (start time and place, passports, round order) were game 1's settings; the GM sets them
anew for each game and announces them at the start.

- **Teams**: Team RED and Team BLUE, 2 players each. A team always acts as one unit and stays together (house rule:
  teams may not split up). Both teams hold the passport set at setup (game 1: **Singapore**).
- **Rounds**: set at setup. Game 1 played one round (RED hid, chosen by die roll); a one-round game's result is the
  hider's score. In a two-round game each team hides once and the longer hiding time wins.
- **Round 1 start**: **Wednesday 2026-12-09 09:00 UTC (= 09:00 GMT London)**, both teams at **London St Pancras
  International** (51.5319, -0.1263). Round 2 starts 10 minutes after the round-1 hider is found, from the hiding spot.
- **Clock**: all game times are written in UTC with a `Z` suffix (e.g. `2026-12-10T14:05Z`); add local time in
  brackets when useful. The game master (GM) owns the clock.
- **No rest periods**: the game runs continuously. Players are assumed to sleep on transit/at stations as needed.
  Transit operating hours (no night metro, no flights) are the natural limit.

## 2. Map, transit, borders

- **Map**: the whole world except (a) Antarctica, (b) countries/territories a holder of the players' passport cannot
  enter without a visa obtained in advance from an embassy (e-visas, ETAs, ESTAs and visas on arrival are fine and are
  assumed to be approved instantly), and (c) areas with active armed conflict or where the passport country's foreign
  ministry advises against all travel. The referee draws up the excluded list and the entry conditions at setup, from
  the advisories in force at the start date, and records them in the game's rulings; §7.1–7.2 are game 1's lists
  (Singapore passport, December 2026). The referee rules on edge cases and records the ruling. Transiting, connecting
  or stopping in an excluded country is forbidden; overflying on a nonstop flight is fine. Places outside the map
  **do not exist** for questions (null answers count as answered and the hider draws).
- **Allowed movement**: walking and **public transport only**: scheduled commercial flights, trains (incl.
  high-speed), metros, trams, light rail, scheduled buses and coaches (incl. airport buses), ferries, cable cars,
  funiculars. **No** taxis, rideshare, rental cars, private hire, hitchhiking, charter flights.
- **Flights**: any scheduled commercial flight that really operated (for dates already in the past in real life) or
  is really scheduled (for future dates). Seats are assumed available on every flight. Budget is unlimited.
  - Must be at the airport check-in ≥ 60 min before an international departure, ≥ 45 min before a domestic one
    (referee may vary by airport, e.g. US/Israel-style security, Schengen internal).
  - Minimum connection time: the airport's published MCT if known, else 60 min domestic / 90 min international.
  - After landing, allow realistic deplaning + immigration + baggage-free exit (referee estimates, typically 20–60 min).
  - **Real-world delays apply**: for dates up to real-world "now" (get it from an HTTP `Date` header; system clocks
    can be wrong), the referee uses the actual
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
   **The hiding period is played in turns** (since game 2): the hider decides only its next moves at each turn, then
   the clock runs. Its research takes game time (§6), so it cannot plan the whole day before leaving: what it decides
   takes effect only when its research is done, and research done while riding or waiting costs nothing extra. The
   referee rules each turn from actual times, tells the hider (through its inbox) what happened up to its next wake,
   including delays and cancellations as they are announced, and keeps the hider's clock secret from the audience. Before
   the hiding period ends, its zone station must be declared, with the service check (§2).
2. **Seeking**: the hider must stay inside the zone. Inside it they may move freely until the endgame. The hider's
   **score clock runs from the end of the hiding period** until they are found (paused during Move, and paused while
   an answer is overdue).
3. **Tracker**: the hider always knows the seekers' live location. The seekers never know the hider's location.
4. **Endgame** (Expert Mode rules since game 2): begins once the seekers are inside the hiding zone **and off
   transit**; the hider need not tell them. From that moment the hider's spot is final. The hider is **found** when the
   seekers are within **10 ft (3 m)** and have spotted them (game 1: 5 ft). Should the seekers be outside the zone for
   20 minutes or longer after the endgame began, the endgame ends for the hider, who can move again.
   - **The hiding spot**: publicly accessible without paid entry; within 10 ft (3 m) of a mapped path or road both
     horizontally and vertically; reachable without leaving the zone (other public transit inside the zone, such as a
     ferry, only if it runs at least hourly); nowhere that would put the seekers at risk of harm, legal trouble or
     real social discomfort to reach.
   - **Spotting** (simulation, since game 2): when the endgame begins, the hider records in `hider_log.md` exactly how
     it is placed: where it stands or sits, its posture, and anything that partly hides it (a doorway recess, a parked
     vehicle, a stall, other people), within the hiding-spot rules above; it may not change this afterwards. The seekers
     declare not only their route but how they search each place (look from the end of a street, walk an alley to its
     end, check doorways, look up at terraces). For each moment the hider is in the seekers' line of sight, the referee
     sets the chance that the seekers notice it, from distance, light, crowds, the concealment and the declared method,
     and the GM rolls it with `tools/dice.py roll gm 100 1 <reason>`. A hider in clear, uncrowded sight within 30 m is
     spotted for certain (game-2 precedent). After spotting, the seekers must still get within 3 m.
5. **Score** = hiding time + time bonuses in hand at the end (Duplicate may copy one) + percentage bonuses (on raw
   hiding time) + bonuses awarded during play (curse penalties, time traps, etc.).

## 4. Scaling for the global game ("Large ×5")

Cards print values as `[S x, M y, L z]`. In this game:
- **Times scale ×5 from the L value**: time bonuses, minutes-based awards to the hider (Water Weight, Egg Partner,
  Lemon Phylactery, Travel Agent souvenir, Endless Tumble…), curse **durations** (Jammed Door, Express Route, Long Shot
  freeze, Seabird auto-clear, Plagued World duration…), except the on-foot curses below, minutes-of-time-bonus casting costs (Data Leak, Runner, Prosperous Home, Express Route),
  the Move window (300 min), Time Trap (every 300 min, +50 min).
- **Stay at the L value (not scaled)**: all **distances**; answer windows (5 min; photos 20 min); short
  re-attempt/wait/performance timers (Jammed Door doorway cooldown 15 min, Pong Champion wait between attempts,
  Bird Guide max filming 15 min, Labyrinth drawing time 30 min, Travel Agent dwell 10 min, Hangman timers, U-Turn
  service window 1 h, Hide-and-Seek-Ception and similar task timers).
- **On-foot and behaviour curses keep the printed L duration** (house rule since game 2): Gambler's Feet, Right Turn,
  Runner, Shark, Passenger Princess, Zipped Lip and Non-Dominant Hand last 60 min (Zipped Lip 30 min), like the fixed
  hour of Impenetrable Fog. They only bite while the seekers walk a street search at city scale, where ×5 made them
  last a whole endgame. The rule depends only on the card, never on whether the endgame has begun, which the seekers
  are not told. Time bonuses, minutes-based awards and minutes-of-time-bonus costs stay ×5.
- `rules/generated/cards.json` gives every time bonus its global value (`minutes_global`). Everything else (Move,
  Time Trap, curses) carries the printed [S/M/L] values: convert
  with the rule above; the referee's ruling (logged in the referee's rulings file) is final.
- **Hand limit**: 6 (official).
- **Hider deck** (since game 2): the base deck and Expansion Pack Vol. 1, plus the three Expert Mode cards whose text is
  known: Curse of the Sandman, Curse of the Pocketwatch and the Expert red time bonus (4/6/10 min, global 50 min), one
  copy each. The rest of the 50-card Expert deck is not documented, so it is not used. `tools/hider_deck.py` reads them
  from `rules/cards_extra.json` (described in our own words).

## 5. Investigation book (what seekers may ask)

**Since game 2: the Expert Mode book at Large size, plus house questions for the global map.** Expert Mode replaces
the standard book; Measuring and Tentacles are not used. (Game 1 used the standard Large book plus the Expert
additions; see `games/2026-12-game1/`.) Question names below; the framing rules of the photos and the official
wording are built locally in `rules/generated/` (`questions.json` → `expert`; `expert/expert_mode.md`), not in this
repository. Answer time 5 min; photos 20 min.

**Rewards** (Expert): Matching, Radar and Thermometer: **yes → draw 2 keep 1, no → draw 4 keep 2**. For a thermometer,
hotter = yes, colder = no. Weather: draw 2 keep 1. Photos: draw 1 keep 1. House questions follow their category.

**Hidden distance surcharge on photos** (house rule since game 2): photos are the seekers' strongest tool from far
away, since one street scene can show the country or even the city. If, at the asking moment, the seekers are more
than **1,000 mi (1,609 km)** from the hider's true position (great-circle distance), a photo question (any photo,
the Timelapse of the Sky included) costs double: the hider draws and keeps twice, separately, as for a re-ask. It
multiplies with the re-ask cost. The hider applies it, the referee audits it, and the seekers are not told whether it
applied. So that the cost does not give the distance away, **the seekers learn nothing about the hider's hand during
the round**: not the cards drawn, kept or held, and not their number. They are told only what the hider announces
(curses cast, time traps, Move). Everything is revealed after the round.

- **Matching** ("Is your nearest ___ the same as mine?"; 21 Expert questions plus one house question):
  1st, 2nd, 3rd and 4th admin division; Foreign Country (nearest country other than the one each player is in,
  measured to its nearest territory); Major City (city proper ≥ 1,000,000 per Wikipedia); Landmass; Elevation Band
  (<0, 0–50, 50–200, 200–500, 500–1000, 1000–2000, 2000–3000, >3000 m); Terrestrial Ecoregion (RESOLVE Ecoregions 2017);
  Major External Body of Water (nearest IHO sea area); Commercial Airport; Transit Line; Degree of Latitude and Degree
  of Longitude (whole degrees, sign included, no rounding); Park; Movie Theater; Zoo or Aquarium; Golf Course; Museum;
  Hospital; Library.
  **House: Country** — "Is your current country the same as mine?" Country = sovereign state; dependent territories
  with their own ISO 3166-1 code (Hong Kong, Puerto Rico, Greenland…) count as separate countries.
- **Radar** ("Are you within ___ of me?"): ¼, 5, 10, 25 and 50 mi (Expert Large; no "Choose", no 100 mi).
  **House, global**: 250, 1,000 and 2,500 mi.
- **Thermometer** ("After travelling ___, am I hotter or colder?"): 2, 5, 10, 25 and 50 mi (the printed rulebook's
  cumulative list for Large; one fan app lists only 25 and 50 for Large). **House, global**: 1,000 mi, meant for
  flights: START at the departure, END on arrival (asked on the ground; while it runs no other question may be asked).
- **Weather** ("Is your ___ higher or lower than mine?"): Temperature, Humidity, Wind Speed, Chance of Rain, Air
  Quality (US AQI). Each side compares a **phone-app reading**, so close comparisons give only rough information:
  the Open-Meteo value interpolated linearly to the asking minute, plus that side's own random error drawn from a
  normal distribution, clipped and rounded to whole units. Error (one standard deviation): temperature 1 °C,
  humidity 5 %, wind speed 3 km/h, chance of rain 10 points, US AQI 10 % of the value. The error is drawn once per
  question and side with `tools/weather_q.py`, which logs it for the referee. The seekers are told their own reading
  when they ask; the hider's reading stays secret. If the readings are equal, the hider chooses.
- **Photos** (all 20 Expert photos): Timelapse of the Sky; Nearest Street; A Selfie From Above; Three Trees Nearest to
  Your Station; A Selfie In Front; A Selfie From Below; Tallest Structure in Your Current Sightline; Tallest Building
  Above Three Stories Visible From Station; A Random Location; Any Building Visible From Your Station; Widest Street;
  Transit Station Platform; A Roundabout; Coastline; Largest Inland Body of Water; Three Buildings Visible From Your
  Station; Your Station's Interior; A Sports Field; Every Rail Stop in Your Zone Apart From Your Station; Tallest
  Mountain Visible From Your Station.
  - **A Random Location** (house procedure, as seen on the show; the book's own instructions were not found): the
    referee rolls with the logged dice (`tools/hider_deck.py <round> roll 8 3`): a direction (1 = N, 2 = NE … 8 = NW),
    a distance (roll × 100 m) from the station's map icon, and the camera direction. The spot is the nearest publicly
    accessible point on a mapped path to that target, pulled back towards the station along the same direction if it
    falls outside the zone. The hider walks there (its position changes) and answers within 20 min plus the walking
    time. Not available during the endgame.
  - During the endgame, and for the Timelapse of the Sky at any time, the hider takes the photo when answering, from
    where it is; earlier photos do not count.
  - **Photos taken in advance** (house rule since game 2): apart from those two cases, the hider may send a photo it
    took earlier in the round (hiding period included), as players do in the show. The hider records privately when
    and where it was taken (it must really have been there then); the description must match that moment (light,
    weather, people), and the referee checks it against that moment.
  - **Subject exists but cannot be photographed now** (house rule since game 2; the game runs round the clock, so a
    station hall may be locked at night): if no photo meeting the framing can be taken from a publicly accessible
    point (through glass doors counts) and the hider has no earlier photo of it, the answer is "I cannot answer the
    question.", worded exactly as when the subject does not exist, after the official end-game rule for photos the
    hider cannot take. The hider draws the normal photo reward. The seekers are not told which case applies, so that
    the answer does not reveal local opening hours. After any "I cannot answer the question." (either case, questions
    asked from game 2's Q4 on), the seekers may ask the same photo once more later at the normal cost (no doubling).
- Every question may be asked once; asking again costs double/triple… (official base re-ask rule; a "no re-asking"
  rule reported for Expert Mode is unverified and not used). Only one question may
  be outstanding at a time.

**Definitions ("the mapping app" = OpenStreetMap)**: all "nearest X" use OSM objects measured to their map
icon/centroid (`tools/geo.py poi`). Museum `tourism=museum`; Zoo `tourism=zoo`; Aquarium `tourism=aquarium`;
Golf course `leisure=golf_course` (not miniature); Movie theater
`amenity=cinema`; Hospital `amenity=hospital`; Library `amenity=library`; Park `leisure=park`; Mountain
`natural=peak` (named); Body of water: named `natural=water` (no pools) or sea; Rail station: `railway=station` /
`station=subway|light_rail`; Transit line: an OSM public-transport route relation (train, metro, tram, bus, ferry)
serving the nearest station or stop; Landmass: the continent or island (Natural Earth land polygon) the player is on;
Commercial airport: OurAirports large/medium airport
with scheduled service (`tools/geo.py airports`); Coastline and international borders: Natural Earth 1:10m
(`tools/geo.py coast|border`); Admin divisions: OSM/Nominatim per country (1st = state/province/region etc.,
as the official book defines; see P-ADM-GR in game 1's rulings for an example).

## 6. Simulation conventions

- **Photos** cannot really be taken: the hider sends a **"photo" = a precise, honest description** of exactly what
  a real photo meeting the framing rules would show at their real location. It must be grounded in real-world sources
  about that exact place (OSM, Wikipedia/Commons descriptions, websites). Seekers may research freely but **not with
  Google Street View or any other street-level imagery service** (Mapillary, KartaView, Apple Look Around, Bing
  Streetside, Yandex or Baidu panoramas), which let one walk a street virtually just like Street View; ordinary photo
  archives and image search remain allowed, as the official rules allow everything but Street View.
  The description is **at most 80 English words** (house rule since game 2), written as a person would describe
  the photo after looking at it on a phone for a few seconds: only objects and surfaces that take up a noticeable part
  of the frame (roughly 2 % or more) or text large enough to read at that size, each by colour, material and rough
  shape; no small items (bollards, poles, small signs, house numbers), no counts of small things, no fine textures or
  patterns unless they cover a large part of the frame. A short framing line (lens, orientation, where it was taken
  from as the question requires) does not count towards the 80 words. An AI reads a photo like a top GeoGuessr player;
  the cap keeps a photo's information close to what the show's players get from one. The referee enforces it in both
  directions: large objects may not be left out, sub-threshold details may not be put in, and its own corrections
  keep within the cap. The description is **pixel-objective**: it may contain only what a viewer could see in the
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
    light and weather at that moment (for a moment already past, from observations: satellite radiation from
    Open-Meteo's satellite API for sun and haze, nearby METARs for cloud; forecasts only for future moments), strips anything forbidden, and corrects errors **using only allowed wording**
    (e.g. "shadows fall towards the lower left and are about twice as long as the posts", never "low sun from the
    right"). A description that cannot be fixed this way is sent back to the hider within the answer window.
- **Research takes game time** (house rule since game 2): an AI agent can do in one turn what would take a person
  hours, so research is charged in game time. For each turn the GM takes the tool-call count and the real duration
  the agent harness reports and sets **research time = max(2 min × tool calls, 10 × real duration), at least 3 min**.
  A question asked, or a route started or changed, in that turn can happen no earlier than the moment the team
  received the information that started the turn plus the research time; the GM (for the seekers) or the referee (for
  the hider's moves) moves earlier timestamps later. Research runs in parallel with travel and waiting (people
  research on the move), so it costs nothing when the team would be riding or sitting still anyway, **provided it
  can get online there**: on a flight only if the flight has Wi-Fi (§7.7: yes by default for long-haul widebodies of
  major full-service carriers, no for low-cost and regional flights; the referee rules doubtful cases). On a flight
  without Wi-Fi the research time starts counting when the aircraft lands. Trains, buses, ferries, metros and
  stations are assumed to be online. It applies to the
  seekers' turns and to the hider's turns in the hiding period (and to the hider's moves while seeking, such as a Move
  to a new zone). It does not apply to the hider's work to compose an answer or a photo, which is part of answering
  and bound only by the answer windows. Teams may not start sub-agents: all research is done by the team agent itself.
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
  - `tools/weather_q.py` — readings for weather questions (the GM draws the seekers', the hider its own).
  - `tools/evidence.py fetch URL` — keep a raw copy of a page you rely on. Lookups by the two tools above are kept
    automatically in `run/referee/evidence/`, which only the referee reads.
  - Plus WebSearch / WebFetch for timetables (trains, ferries), airline schedules, maps, Wikipedia.

## 7. Referee rulings (public, binding)

Set during game 1 and kept as precedents for later games unless the GM announces a change. Where a game-1
precedent conflicts with this file as revised for game 2 (for example the 5 ft found distance in P-END1, or questions no
longer in the book), this file wins. Further rulings live in
`run/referee/rulings.md` (game 1's are in `games/2026-12-game1/referee/rulings.md`).

1. **Game 1's map exclusions** (Singapore passport, December 2026; redo at each game's setup): armed conflict or
   Singapore MFA "all travel" advisories: Ukraine, Russia, Belarus, Israel/Palestine, Syria, Yemen, Afghanistan, Iran,
   Iraq, Libya, Sudan, South Sudan, Somalia, Mali, Niger, Burkina Faso, Haiti, North Korea, Myanmar, Venezuela; embassy
   visa needed: Algeria, Central African Republic, Republic of the Congo, Eritrea, Nauru, Turkmenistan; **UAE, Qatar,
   Bahrain, Kuwait, Jordan, Lebanon** (Singapore MFA regional "defer all travel" advisory since 28 Feb 2026, still in
   force) and **Saudi Arabia**. **Transiting/connecting or stopping in an excluded country is forbidden** (no DXB, AUH,
   DOH, BAH, KWI, AMM, RUH, JED…). Overflying on a nonstop flight is fine. Egypt (except North Sinai) and Oman are on
   the map.
2. **Game 1's entry conditions (Singapore passport)**: UK ETA, US ESTA, Canada eTA, Australia ETA, NZeTA — approved instantly. China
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
