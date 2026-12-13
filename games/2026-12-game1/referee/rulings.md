# REFEREE RULINGS & PRECEDENTS — Jet Lag World Game (Hide + Seek)

This file is the referee's memory. Every ruling, interpretation, scaled value and precedent is recorded here and
applied consistently. Precedence: world_rules.md > this file > rules_reference.md (official LARGE rules).
Real "now" ≈ 2026-12-13 15:00Z. Game: R1 starts 2026-12-09T09:00Z at London St Pancras Intl (51.5319, -0.1263).
RED hides first (R1); the hiding period ends **2026-12-10T09:00Z**. The deck has 181 cards (base 100 + Exp1 80 + Expert Sandman).

---------------------------------------------------------------------------------------------------------------
## 1. MAP RULINGS (who/where exists)

### 1.1 Excluded (does not exist: no hiding, no entry, **no airside transit**, null for questions)
- **world_rules list**: Ukraine, Russia, Belarus, Israel, Palestinian Territories, Syria, Yemen, Afghanistan, Iran, Iraq,
  Libya, Sudan, South Sudan, Somalia, Mali, Niger, Burkina Faso, Haiti, North Korea, Myanmar, Venezuela, Antarctica.
- **Visa that must be obtained from an embassy in advance** (Wikipedia "Visa requirements for Singaporean citizens",
  checked 2026-12-13): Algeria, Central African Republic, Republic of the Congo, Eritrea, Nauru, Turkmenistan
  (plus Mali, Niger, North Korea, Sudan and Yemen, already listed). Permit-only territories: Abkhazia, South Ossetia,
  British Indian Ocean Territory, Mount Athos, Jan Mayen.
- **Singapore MFA "defer all travel"**, verified on the live mfa.gov.sg pages on 2026-12-13:
  - The **regional Middle East advisory of 1 Mar 2026**, still live, covers **UAE, Qatar, Bahrain, Kuwait and Jordan**.
  - **Saudi Arabia** has its own advisory of 2 Dec 2026, citing missile and drone attacks on civil aviation.
  - **Lebanon** is also defer-all.
  - NOT excluded: **Egypt** (only North Sinai, N. South Sinai and E. Ismailiya are "reconsider non-essential", so they
    remain on the map), **Oman** (no advisory), Turkey, Cyprus.
  - Consequence: **no connections at DXB/AUH/SHJ/DOH/BAH/KWI/AMM/RUH/JED/DMM/BEY**, etc.
- **Transit through excluded places is forbidden.** This covers airside connections, landing at an intermediate stop
  (including a "direct" flight with a technical or tag stop), and trains or buses that stop there. **Overflight** on a
  nonstop flight between two in-map airports is allowed.
- **Armed-conflict sub-national areas**, ruled case by case when relevant. Provisional exclusions: eastern DR Congo
  (North Kivu, South Kivu, Ituri), the Thai–Cambodian border zone, and Pakistan's Khyber Pakhtunkhwa / Balochistan
  border districts. The referee records the final call.
- **DR Congo**: MFA says postpone non-essential travel (Ebola, 2026). That is not "all travel", so the rest of the
  DRC stays on the map.

### 1.2 Entry rules, Singapore passport (all e-authorisations are assumed instant)
- UK: visa-free plus **UK ETA**. Singaporeans may use UK ePassport gates.
- Schengen: visa-free 90/180. **ETIAS is NOT in operation** (Dec 2026). **EES is in full operation**: a first entry
  needs biometric registration (see the timing table).
- USA: **ESTA** (VWP). No airside transit in the US: connecting means immigration, customs and TSA.
- Canada: **eTA** when flying.
- Australia: **ETA**. New Zealand: **NZeTA**.
- South Korea: K-ETA exempt until 31 Dec 2026.
- China: **30-day visa-free** (since 9 Feb 2024).
- India: e-Visa. Sri Lanka, Japan, Taiwan, HK, Macau, Malaysia, Thailand, Indonesia, Philippines, Vietnam, Mexico,
  Brazil, Argentina, Chile, Peru, Colombia: visa-free or VoA/e-visa, so OK.
- Israel, St Kitts, Mozambique and Seychelles use e-auths. Israel is excluded anyway.
- Overland borders: the referee checks the crossing is open to third-country nationals and adds realistic queue time.

---------------------------------------------------------------------------------------------------------------
## 2. TRAVEL VALIDATION STANDARDS

### 2.1 Flight data conventions (tools/flights.py)
- `flight` (FR24) prints **local** times.
  - **STD/STA** are scheduled gate times.
  - **ATD** is the actual departure. Treat it as wheels-off: off-block ≈ ATD − taxi-out (10 min, or 15 at mega-hubs).
  - **"Landed HH:MM"** is wheels-down. Gate arrival = landed + taxi-in: 5 min small/medium airports, 10 min large,
    15 min mega-hubs (LHR, CDG, AMS for Polderbaan, FRA, IST, ATL, DFW, ORD, JFK, LAX, PEK/PKX, PVG, HND, NRT, ICN,
    BKK, DEL). Add 10 min more for a remote stand with a bus.
  - Without actuals (future dates), use STA as the gate arrival.
- **Past dates (≤ real now) use actual times.** A **cancelled flight did not happen**: the team is stranded at the
  origin at the time they would have checked in, then rebooks (seats always available) on the next real departure
  they submit. A diversion puts the team at the diversion airport at its actual landing.
- Future dates use the schedule.
- Codeshares: the operating flight's real times apply. A flight number must exist on that exact date.

### 2.2 Departure buffers (time at the departure terminal, landside, hand luggage only, online check-in assumed)
- **International (involves passport/exit control): ≥ 60 min before STD.**
- **Domestic, Schengen-internal, UK–Ireland CTA: ≥ 45 min before STD.**
- Upward exceptions, logged per case: Indian metro airports for international departures 75 min; US international
  60 min; any airport with documented extreme exit queues. No downward exceptions.
- **Delay rescue**: if a team arrives late because an earlier leg was late, it still makes a flight that really left
  late, provided it reaches the terminal ≥ 60/45 min before the flight's actual off-block time. Teams always plan
  against STD.
- **Arriving by train at an airport**: add station-to-terminal walking time.
  - 5 min: integrated stations (LHR CTA/T5, AMS, ZRH, FRA T1, MUC, CDG T2 TGV for 2E/2F, SIN, HKG AEL).
  - 10–15 min: CDG 2A–2D, T1 via CDGVAL, and other remote terminals.
  - LGW North Terminal: add the 5-min shuttle plus waiting time.

### 2.3 Connections
- Use the **published MCT** if found (web), otherwise **60 min domestic / 90 min international**. Recorded MCTs
  (this list grows): LHR T5–T5 60, LHR inter-terminal 90; CDG 60–90 by terminal pair; FRA 45; AMS 50; IST 60;
  SIN 60; HKG 60; NRT 60–90; ICN 60; HND intl↔dom 90+.
- All itineraries are effectively separate tickets, but with hand luggage and online check-in an airside transfer is
  allowed wherever the airport supports it, so MCT applies.
- **A landside transfer is required** in these cases. Use (landside time per 2.4) + (departure buffer per 2.2) when
  that is larger than MCT:
  - US/Canada first port of entry: **international → domestic fallback is 120 min**.
  - Low-cost carriers with no transfer product (Ryanair, easyJet, Wizz, Spirit, etc.).
  - A change of airport.
  - An airport without airside transfer for that terminal pair.

### 2.4 Arrival → landside (gate arrival to outside the terminal, hand luggage only; includes deplaning and walking)
| Arrival type | Default | Large hub / peak (local 06–10 and 16–20) |
|---|---|---|
| Domestic / Schengen-internal / CTA (no immigration) | 15 min | 25 min |
| E-gates usable by SG passport (UK, AU, NZ, CA kiosks/eGates, MY autogates; SG home = citizen lanes 10 min) | 25 min | 35 min |
| Manual immigration, typical (JP, KR, TW, TH, HK, VN, MX, LatAm, TR, ZA…) | 35 min | 45 min |
| Schengen external entry, **EES first registration** | 45 min | 60 min (CDG, AMS, FRA, MAD, FCO, BCN) |
| Schengen external entry, repeat (already EES-registered) | 35 min | 45 min |
| USA / Puerto Rico port of entry (ESTA) | 45 min | 60 min (JFK, EWR, MIA, LAX, IAD, ORD, SFO, ATL) |
| China, India, Indonesia, Philippines, Egypt | 45 min | 60 min |
- An airport-to-city rail leg starts no earlier than landside time + walk to the platform (5–10 min) + wait for the
  next real departure.
- The referee may deviate with evidence (airport queue data, time of night, arrival banks).

### 2.5 Rail / bus / ferry
- Use real timetables wherever they can be found.
  - Past dates: actual running if available (UK: RealTimeTrains; elsewhere use news of disruptions or strikes),
    otherwise on time.
  - Future dates: timetable.
- **Eurostar** (London, Paris, Brussels, Amsterdam, Rotterdam, Lille, Marne-la-Vallée): be in the terminal **≥ 45 min
  before departure**. That is the 30-min gate closure plus EES kiosk and border margin. No checks on arrival:
  5 min to the station concourse.
- Trains with security or ID checks:
  - Spain AVE/Ouigo/Iryo: on the platform 15 min before.
  - Italy Frecciarossa at major hubs (gated platforms): 10 min before.
  - China HSR: 30 min before (passport ID check and security; gates close 5 min before).
  - Russia: excluded.
  - Otherwise ≥ 2 min on the platform after any transfer.
- **In-station transfers**: 5 min at small stations, 10 min at large ones, 15 min at mega-stations (London termini,
  Paris Nord↔Est walk 10 min, Shinjuku/Tokyo, Zürich HB, Frankfurt Hbf deep↔main).
  - Metro↔mainline at the same complex: 10 min.
  - Between separate stations: walking time.
- **Metros and trams**: use timetables. If none are available and the headway is ≤ 10 min, wait = headway/2 + 1 min.
  Night service only where it really runs. 9 Dec 2026 is a **Wednesday**, so London has no Night Tube.
- **Coaches**: be at the stop 10 min before (FlixBus etc.). Scheduled times; for past dates assume +10 min unless
  known otherwise.
- **Ferries (foot passengers)**: operator check-in time (typically 30–60 min for international routes with passport
  control, 5–15 min for urban ferries). The referee checks the route actually carries foot passengers. Dover–Calais and
  Dover–Dunkirk do NOT accept foot passengers (P&O, DFDS, Irish Ferries).
- **Walking**: **4.5 km/h** on the real routed path. With no router, use straight line × 1.3. Stairs and escalators
  are included in station-transfer allowances.
- No taxis, rideshare, cars or charters. Airport people-movers, shuttle buses and inter-terminal trains are allowed.

### 2.6 London start: realistic St Pancras (STP) access, to be re-checked against timetables per case
- **LHR T2&3**: ~55 min via Thameslink to Farringdon and the Elizabeth line, or the Piccadilly line from King's Cross
  St Pancras (~50–55 min). **LHR T5**: ~60 min. **LHR T4**: ~60 min.
- **LGW**: Thameslink direct from STP in ~45–50 min (every ~15 min). South Terminal is adjacent; North Terminal
  adds ~8 min.
- **LTN**: EMR Connect (~22 min) or Thameslink (~35 min) to Luton Airport Parkway, then the DART (4 min); ~40–55 min
  door to door.
- **STN**: Tube to Liverpool St (~10 min) then the Stansted Express (~47 min), or Victoria line to Tottenham Hale then
  the Stansted Express; ~65–75 min.
- **LCY**: ~35–40 min by Tube + DLR.
- **Eurostar**: departs from the same building (see 2.5). **Domestic mainline**: KX/STP 5–10 min walk;
  Euston 10 min walk.

### 2.7 Missed legs
- If a leg fails, the team is placed at the last point actually reached, at the real time they would be there.
  All later legs are void. The team must submit a new itinerary; the GM wakes them at that time.

### 2.8 Connectivity
- Seekers may send questions from an aircraft only if that flight has onboard Wi-Fi:
  - Default **yes** for widebody long-haul of major full-service carriers: BA, VS, AF, KL, LH, LX, TK, SQ, CX, JL, NH,
    QF, NZ, UA, DL, AA, AC, KE, OZ, CI, BR, EY*. (*EY is excluded by map anyway.)
  - Default **no** for low-cost and regional flights.
  - Unknown: no.
- **Trains and ground**: always connected.

---------------------------------------------------------------------------------------------------------------
## 3. CURSE SCALING TABLE (world_rules §4: time durations, bonuses and time-bonus costs = L × 5; distances, answer
##    windows and short task/re-attempt timers = L unchanged). Imperial printing is authoritative (zone = ½ mi = 805 m).
| ID | Curse | Printed L value(s) | **GLOBAL effective value(s)** |
|---|---|---|---|
| B02 | Bridge Troll | cost: seekers ≥ L30 mi | cost: seekers **≥ 30 mi (48.3 km)** from hider at cast |
| B04 | Water Weight | bonus L60 min | **+300 min** if liquid lost/abandoned (one award). Cost 1,000 ft (305 m) of a mapped water body (fixed). 2 L per seeker = **4 L** |
| B06 | Egg Partner | bonus L60 | **+300 min** if egg cracked/abandoned (one award). Not in endgame |
| B07 | Jammed Door | duration L3 h; doorway cooldown L15 min | **15 h (900 min)**; cooldown **15 min** (unscaled). P(2d6 ≥ 7) = 21/36 = **58.3 %** |
| B09 | Bird Guide | max filming L15 min | **15 min** (unscaled performance timer) |
| B12 | Mediocre Travel Agent | radius L0.5 mi; dwell L10 min; souvenir bonus L60 | radius **0.5 mi (805 m)**; dwell **10 min**; souvenir lost **+300 min** (one award) |
| B14 | U-Turn | service window L1 h | **1 h** (unscaled) |
| B17 | Lemon Phylactery | bonus L60 | **+300 min per lemon** that stops touching its seeker (max one award per lemon). Not in endgame |
| B18 | Gambler's Feet | duration L60 min | **300 min** |
| B19 | Hidden Hangman | L3 losses | **3 losses** (a count); the 10-min timers and 30 s response are fixed |
| B20 | Endless Tumble | bonus L30 | **+150 min** per stranger hit |
| B21 | Right Turn | duration L60 | **300 min** |
| B24 | Labyrinth | drawing time L30 | **30 min** (unscaled) |
| E04 | Blind Wanderer | effect L10 mi; cost L20 mi | next question **≥ 10 mi (16.1 km)** from the cast point; cost seekers **≥ 20 mi (32.2 km)** from hider |
| E07 | Curious Explorer | dwell L30 min | **30 min** (dwell = task timer, like the Travel Agent's 10 min, so unscaled). Cost: off-transit, museum within 0.5 mi, open ≥ 1 h |
| E08 | Data Leak | cost L10 min of TB | cost: discard **≥ 50 min** of time-bonus cards (global card values) |
| E11 | Express Route | duration L30; cost L20 (SHEET) | **150 min**; cost **≥ 100 min** of TB |
| E13 | Freewheeler | cost L50 mi | cost: seekers **≥ 50 mi (80.5 km)** from hider |
| E18 | Landline | cost L50 mi; duration printed "two hours" (no S/M/L) | cost **≥ 50 mi**; duration **2 h** (fixed, not scaled) |
| E19 | Long Shot | freeze L45; cost within L50 mi | freeze **225 min**; cost seekers **within 50 mi (80.5 km)**; guess window **5 min** (fixed) |
| E20 | Mind Meld | wait L5 | **5 min** between rounds |
| E22 | Non-Dominant Hand | L60 | **300 min** |
| E25 | Oracle | wait L5 | **5 min** after each wrong call |
| E26 | Passenger Princess | L60 | **300 min** |
| E27 | Plagued World | duration L2 h; radius L5 mi; cost L25 mi | **10 h**; no-question radius **5 mi (8.05 km)** around each question asked; cost seekers **≥ 25 mi (40.2 km)** |
| E30 | Pong Champion | wait L5 | **5 min** between seeker attempts |
| E33 | Prosperous Home | cost L20 min of TB | cost **≥ 100 min** of TB; zone radius 805 m → **1,207 m (0.75 mi)** |
| E37 | Runner | duration L60; cost L10 | **300 min**; cost **≥ 50 min** of TB |
| E38 | Seabird | auto-clear L60 | auto-clears after **300 min** |
| E40 | Shark | L60 | **300 min** |
| E41 | Shrewd Critic | wait L10 after a wrong guess | **10 min** (unscaled re-attempt timer) |
| E50 | Zipped Lip | L30 | **150 min** |

**Fixed values (no S/M/L printed), NOT scaled** (precedent: only "scalable" values ×5):
- Times: Landline 2 h; Impenetrable Fog 1 h; Queue 5 min; Strider 30 min; Strongman 15 min; Sniper 60 s;
  Long Shot 5-min guess; Hangman 10 min / 30 s; cast-before-next-question timers.
- Distances: Grass-Toucher 250 ft (76 m); Quill 500 ft (152 m); Hide-and-Seek-Ception 1,000 ft (305 m); Shrewd Critic
  500 ft; Seabird 10 ft (3 m) and 0.5 mi; Curious Explorer / Post Office 0.5 mi; Planespotter 10 mi (16.1 km);
  Endless Tumble 100 ft (30.5 m); Pong container ≤ 6 in (15 cm).
- Tiny Home halves the radius to 402 m and makes TB +50 %.
- Other scaled cards, already converted in cards.json:
  - Time bonuses: Red 25 / Orange 50 / Yellow 75 / Green 100 / Blue 150 / Black 300 min.
  - **Move** window 300 min.
  - **Time Trap**: +50 min every full 300 min after placement, starting at 0.

**Card-cost precedents**
- "X minutes worth of time bonuses" uses global card values; whole cards only; overpaying is allowed.
  - ≥ 50: one Orange or 2 Red.
  - ≥ 100: Green, 2 Orange, Yellow+Red, etc.
- **Percentage bonus cards (5 %/10 %)** count as "time bonus" cards for "discard a/three time bonus(es)" (Spotty
  Memory, Okaihau) and are kept by Sandman. They are worth **0 min** toward "≥ X minutes" costs.
- **"5-minute bonus"** (5-Minute King) = the **Red** card (printed L 5 min; global 25 min).
- **"Discard a power-up"** (Lemon, Shark, Zipped Lip): veto, randomize, duplicate, D1D2, D2D3, D3D4, D1E1 and D2E2
  count, and so does **Move** (printed as a base power-up). **Discard Me** pays the whole cost by its own text.
  **Nothing** and **Time Trap** never count.
- **"Discard a card / N cards"**: any card except Nothing, which can never pay a cost.
- **Discard Me** pays the *entire* cost of any curse whose cost involves discarding. That includes "discard your hand",
  "six curses" and "≥ X min of TB" (rules as written).
- Curse durations run on game wall-clock time and are **not paused** by Move, overdue answers or seeker freezes.
  Only a GM global pause stops them.

---------------------------------------------------------------------------------------------------------------
## 4. CURSE MECHANICS & ADJUDICATION DEFAULTS

### 4.1 One-blocking-curse rule (literal)
While any BLOCKING curse is active, the hider may not play ANY other curse. Several curses may be played in the same
instant, but at most one of them may be blocking. Seekers must tell the GM when they clear a curse.
- **BLOCKING, base** (per cards.json `blocks`): B01, B02, B04, B05, B06, B07 (T), B09, B10 (Q+T), B11, B12, B13,
  B14 (T, until disembarked), B15, B16, B17, B19 (Q+T), B20, B24.
- **BLOCKING, Exp1**:
  - Task curses: E01, E02, E03, E06, E07, E12, E16, E20, E23, E25, E28, E29, E30, E31, E34, E35, E38, E41, E44, E45.
  - Next-question location condition: E04, E15, E36. Cleared when the next question is validly asked.
  - **E19 Long Shot** blocks only during a freeze (225 min; frozen = no transit, no questions, no curse progress,
    stay at the freeze point/next station).
- **NON-BLOCKING**: B03, B08, B18, B21, B22, E05, E08, E09, E10, E11, E13, E14, E17, E18, E21, E22, E24, E26, E27,
  E32, E33, E37, E39, E40, E42, E43, E46, E47, E48, E49, E50, X01, and B23.
  - **Freewheeler** and **Urban Explorer** are non-blocking: they are multi-question manner restrictions, not a task.
  - **Express Route** does not prevent taking transit, so it is non-blocking.
- "Off-transit" (official): disembarked AND the vehicle has left. Airport terminals and stations count as "transit
  stations" (Urban Explorer, Quill, Hide-and-Seek-Ception), so an airport is a transit station.

### 4.2 Physical / chance tasks: probabilities per attempt and time per attempt (GM rolls)
- **Jammed Door**: one 2d6 roll per team per doorway; **58.3 %** success.
  - A failure bars that space for 15 min (re-attempt the same doorway after 15 min).
  - Train or bus: failing means missing that vehicle unless it dwells ≥ 15 min.
  - Flight: one check at the terminal entrance (or at the station↔terminal doorway if there is one) and one at the
    aircraft door. A boarding window of ~30–40 min allows 2–3 aircraft-door attempts if the team starts at boarding
    opening.
  - Doors inside the same building are free. If in doubt, roll.
- **Gambler's Feet**: on-foot legs take **×3.5** walking time. Escalators, moving walkways and seated transit are
  unaffected. Seekers may share one die.
- **Right Turn**: only at street intersections. The referee re-routes on-foot street legs with straight/right turns
  only; typically +30–80 % distance. No effect indoors or in airports.
- **Shark**: continuous stepping is required. Stepping on the spot counts as walking.
  - Crew or safety orders override (seated for take-off, landing, seatbelt sign, bus in motion).
  - No sleeping for the duration. No time penalty is modelled.
- **Runner**: run or stand still (≥ 5 s). Seated on transit = still.
  - On-foot legs: same time as walking for the first 3 km cumulative, then ×1.5.
  - Queues: hop forward, no penalty.
- **Water Weight**: 4 L total.
  - Airport security: liquids over 100 ml are LOST (+300 min) unless that airport allows ≥ 2 L containers in cabin
    bags (C3 scanners; check per airport), or the liquid was bought airside in a sealed STEB with receipt
    (EU/UK/US transfer screening accepts it).
  - Liquid ≥ 3 m (10 ft) from every seeker counts as abandoned.
  - Checked bags are not possible (hand luggage only).
- **Egg Partner**: buying an egg takes 10 min.
  - Crack risk: 1 % per transit leg and 1 % per hour on foot; halved with a protective box.
  - Biosecurity confiscation on entry counts as abandoned (+300 min): AU, NZ, US, JP, KR, TW, CN, CL, SG, CA (most
    origins), and others per case.
- **Lemon Phylactery**: buying lemons takes 10 min.
  - Fall-off risk: 2 % per transit leg per lemon and 1 % per hour on foot.
  - Airport security is OK if the lemon is attached to a garment that stays on (+5 min pat-down). A lemon attached to
    a jacket that goes through the X-ray is not touching the seeker, so the award triggers.
  - Citrus confiscation on entry counts as lost: US, AU, NZ, JP, KR, TW, CN, CL, CA (some), UK from non-EU origins
    without a phytosanitary certificate, and others per case.
- **Endless Tumble**: cast cost P(effect) = 2/3.
  - Per throw: long smooth downhill slope 50 % to roll ≥ 100 ft × 1/3 for a 5–6, so **1/6**; flat ground **1/60**.
  - About 2 min per throw. Finding a slope: 5 min in a hilly city, 10–20 min in a flat one (ramps, garages).
  - Hitting a stranger: 2 %/throw in a busy area, 0.5 % in a quiet one; **+150 min** each.
- **Gambler's Feet cast**: 50 % no effect. **Impenetrable Fog cast**: 50 % no effect.
- **Chasm / Void**: 4/6 per question.
- **Hidden Hangman**:
  - The hider submits the word privately to the GM.
  - Seekers win a game with P = 0.80 for a common word, 0.65 for a moderate one, 0.45 for a hard one (J/Q/X/Z/V,
    double letters, or ambiguous patterns like _ATCH/_IGHT). The referee grades the word. No solver tools.
  - About 5 min per game; 10-min cooldown after a loss. After 3 losses, wait 10 min and the curse clears.
- **Cairn**: per-rock stand probability p_k for rock k = 2:.97, 3:.92, 4:.82, 5:.68, 6:.52, 7:.38, 8:.26, 9:.17,
  10:.10, 11+:.06.
  - Hider: the GM rolls rock by rock; height = last success.
  - Seeker attempt for N rocks: P = Π p_2..p_N (N=3 .89, 4 .73, 5 .50, 6 .26, 7 .10, 8 .026); about N+2 min per
    attempt.
  - Finding rocks: 5–15 min in a park or riverbank. In a dense CBD, travel to a park first.
- **Pong Champion**: one throw per attempt, either player, for both sides. A die resting in a ≤ 15 cm container,
  P per throw by distance: 0.5 m .70 | 1 m .45 | 1.5 m .30 | 2 m .20 | 2.5 m .15 | 3 m .11 | 4 m .07 | 5 m .05 |
  6 m+ .03.
  - Hider cast = ≥ 1 success in 3 throws. A failed cast leaves the card in hand; it may be re-attempted ≥ 60 min later.
  - Seekers: unlimited attempts, 5 min wait between them.
- **Bird Guide**: daytime hider film length by 2d6: 2–3: 0.5 min, 4–5: 1.5, 6–7: 3, 8–9: 6, 10–11: 10, 12: 15.
  - Modifiers: +2 at a pond or ducks; −3 at night (needs a located roosting bird).
  - Seeker P per attempt to reach target T: ≤1 min .70, ≤2 .55, ≤3.5 .45, ≤6 .30, ≤10 .18, 15 .10 (+.10 at a pond).
  - Attempt time: about T/2 + 3 min.
- **Mind Meld**: convergence per round: 1st words 3 %, round 2 15 %, round 3 30 %, round 4 40 %, round 5+ 50 %.
  5 min between rounds.
- **Oracle**: the GM flips; 3 correct in a row are needed. Each wrong call costs a 5-min wait; about 20 s per flip.
- **Okaihau Express**: both seekers sing.
  - Study ≥ 45 min (allowed on transit); then P(clean take) = .50, +.15 per further take, capped at .90.
    With ≥ 90 min of study the first take is .70.
  - About 4 min per take.
- **Labyrinth**: seekers solve in 3 + 1d6 min (+1d6 if the hider used the full 30 min).
- **Ransom Note**: seekers about 20 min (get print material 5–10 min, compose 10–15). Hider's cost about 15 min.
- **Unguided Tourist**: the hider must describe a real Street View frame within 500 ft (152 m) of the seekers.
  Seekers search on foot: 25 % per 5-min sweep, found by 40 min at the latest. No transport or questions until found.
- **Hide-and-Seek-Ception**: 10 min to position, then a 2d6 × 5 min search.
- **Strongman**: hider count = 30 + 10 × 2d6 in 15 min. Seekers combined manage ~10/min, so time = count/10 min
  (minimum 5).
- **Strider**: hider walking = 2.4 km; running = 4 + 0.25 × 1d6 km. Each seeker covers it at 4.5 km/h walking or
  ≤ 9 km/h running (max 5 km run).
- **Featherless Flight**: hider flat-ground throw = 6 + 2d6 m (+50 % from an elevated public launch).
  - Seeker P(≥ target) per throw: 10 m .6, 12 .5, 14 .4, 16 .3, 18 .2, 20+ .1.
  - Build 5 min; 2 min per throw. Rain or wind −.1.
- **Anonymous Benefactor**: P(taken) per 10 min: busy pedestrian area .30, moderate .15, quiet .05. The team must watch.
- **Queue**: find a line with ≥ 2 people (security/immigration/ticket/café): 0–10 min, then 5 min in line.
- **Quill**: about 2 min per handwritten letter in busy commercial streets (5 min in quiet areas), plus 5 min.
  PHOTO 5, RADAR 5, WEATHER 7, MATCHING 8, MEASURING 9, TENTACLES 9, THERMOMETER 11 letters.
- **Clone**: the referee estimates per-stranger match probability q from season and climate. P per 5 min =
  1 − (1 − q)^N, with N ≈ 100 strangers on a busy street and 20 on a quiet one.
- **Shrewd Critic**: P(a ≥ 4.3★ guess) per guess .60 for a landmark, park or museum; .40 for a random shop or
  restaurant. 10 min wait after a miss.
- **Mediocre Travel Agent**: walk to the place (≤ 805 m, about 11 min), dwell 10 min, take 3 photos, get a souvenir.
  The destination must be farther from the hider than the seekers' current position.
- **Bridge Troll**: any elevated structure carrying a path, road or rail that pedestrians or vehicles cross. Indoor
  pedestrian bridges in terminals and airport departure-road viaducts count; a jet bridge does not (you cannot be under
  it).
- **Zoologist / Luxury Car / Distant Cuisine / Archaeologist / Bargain Hunter / Pomologist / Seabird / Planespotter /
  Impressionable Consumer / Curious Explorer / Post Office**: estimated per case from the real location, time of day,
  season and opening hours.
  - Default Impressionable Consumer: 15 min. Planespotter within 10 mi of an active airport in daylight: 5–15 min.
  - Distant Cuisine distance is measured from the seekers' location to the nearest point of the cuisine's country.
- **Landline**: phone use for the game only at a fixed mains socket. Train/plane seat sockets and station sockets
  count; power banks do not.
- **Passenger Princess, Zipped Lip, Non-Dominant Hand**: role-play, with no time penalty. Non-Dominant Hand gives −30 %
  relative success on dexterity tasks (Pong, Cairn, Featherless, Endless Tumble aim).
- **Spotty Memory**: this game has **7 categories** (Matching, Measuring, Thermometer, Radar, Tentacles, Photos,
  Weather). The GM draws uniformly 1–7 (d8, reroll 8). Expert Matching is part of Matching.
- **Overflowing Chalice**: +1 draw (not keep) for 3 questions, Expert yes/no variants included (e.g. D3K1/D5K2).
- **Trickster**: the hider must privately tell the GM which answer is the lie. The referee does not correct it.
- **Gilded Inquiry / Soothsayer**: secret picks or predictions are lodged with the GM before the next question.
- **Untethered Spirit**: the tracker is reversed for the rest of the round (seekers see the hider live).
- **Award events** (Water, Egg, Lemon, Souvenir, Tumble hit) are reported by the referee as soon as they happen.

---------------------------------------------------------------------------------------------------------------
## 5. QUESTION ADJUDICATION DEFAULTS
- Positions: the hider's true position and the seekers' true position (from the validated timeline) at the moment the
  question is asked. Data sources per world_rules §5: OSM via geo.py poi, Natural Earth for coast and borders,
  OurAirports.
- **Transit Line (Matching)** asked from a flight: always "no" (a flight never stops at a rail or ferry station).
- Thermometer: crow-flies START→END ≥ chosen distance (otherwise invalid and not counted). The answer compares the
  distances from the hider's position at the END time.
- Null and out-of-map answers count as answered, and the hider draws.
- Photos must be grounded in sources about that exact place; vague or inaccurate descriptions are returned for
  correction.

## 6. ENDGAME DEFAULTS (provisional)
- The endgame triggers at the first moment the seekers are inside the zone (≤ 805 m of the station icon) and
  off transit, meaning the vehicle has left. The spot is then frozen.
- A legal spot is publicly accessible during game hours and within 3 m of an OSM highway/footway that has a routable
  path.
- Search: walking 4.5 km/h along declared routes.
  - An exposed spot is spotted when line of sight is ≤ 30 m.
  - A concealed spot (crowd, pillar, behind an object): P(spot) per pass is .50 at ≤ 10 m and .85 at ≤ 3 m.
  - **Found = within 5 ft after spotting.**

---------------------------------------------------------------------------------------------------------------
## 7. RULINGS LOG (chronological; append every turn)
- [setup] Sections 1–6 established. Key calls: Middle East advisory countries (UAE, QA, BH, KW, JO, SA, LB) are
  excluded and **airside transit through them is forbidden**; ETIAS not required; EES first-entry timings apply;
  Eurostar 45-min buffer; fixed-value curse timers unscaled; Curious Explorer dwell unscaled (30 min).
- [protocol update] SECRECY: the final message never contains hider secrets. Hider details go to referee/r<N>_*.md files;
  feedback to the hider goes to teams/<hider>/inbox.md (append, timestamped). Hider deck: tools/hider_deck.py, state in
  referee/deck_<N>.json (never print the order). Audit its log each turn: draws must match rewards (D3K1 matching/measuring,
  D2K1 thermometer/radar, D4K2 tentacles, D1K1 photo, expert yes D2K1 / no D4K2, weather D2K1, Chalice +1 draw).
- [R1 hide] RED plan VALID (details in r1_hiding_validation.md / r1_hider_truth.md). The zone was fixed 2026-12-10T09:00Z.
- [R1 Q1] BLUE opening travel ADJUSTED:
  - Thameslink 09:12→09:16 (not 09:10). With the declared 10-min Farringdon change they miss the 09:24 and take the
    **09:27 Elizabeth line**: Ealing Broadway 09:48, Heathrow T2&3 10:07, landside about 10:12.
  - Q1 thermometer 3 mi: START St Pancras 09:00Z, **END Ealing Broadway 09:48Z** (12.28 km, valid).
  - Source: TfL Journey Planner API (works for past dates).
  - The 10 Dec Elizabeth line incident was east (Romford–Stratford, up to 20 min), so no western knock-on is assumed.

### Precedents added during play
- **P-PH1 (public)**:
  - Photo descriptions are checked against the computed sun position and observed weather (nearest METAR/SYNOP beats model
    data for visual conditions), plus OSM and other sources about the place.
  - Factual errors are corrected by the referee before sending. If the hider submitted within the window there is no late
    penalty.
  - Weather QUESTIONS still use tools/geo.py (P-WX1).
- **P-PH2 (public)**: "Widest street": the highest OSM class / width-tagged widest street in the zone. When there are no width
  tags, any street of the highest road class present is accepted. Squares, quays and piers are not streets.
- **P-WX1 (weather time convention, public)**:
  - Weather questions use exactly `tools/geo.py weather LAT LON <asking time>`. This returns the Open-Meteo hourly value for
    the **UTC hour containing the asking time** (floor; e.g. 09:52Z uses 09:00Z). No interpolation.
  - Both players are evaluated at the same hour, at their true positions at the asking time. Equal values: the hider chooses.
- **P-HP1**: at the end of the hiding period, being aboard a vehicle that is berthed or stopped at a valid station counts as
  being AT that station. The hider must alight immediately.
- **P-HP2**: if the hider is on a MOVING vehicle at the end of the hiding period, the zone is centred on the vehicle's next stop
  only if that stop was scheduled to be reached by the end of the hiding period (an unplanned delay). Otherwise the zone is
  centred on the last station the vehicle stopped at before the end of the hiding period. The hider must reach the zone by the
  fastest legal means; the clock still starts at the end of the hiding period.
- **P-WALK1**: on-foot legs with more than 50 m of ascent add 1 min per 10 m of ascent (on top of 4.5 km/h).
- **P-DELAY1**: disrupted rail with no actual running data: when it could matter, apply the officially announced maximum delay
  as the worst case. Otherwise assume on time.
- **P-FERRY1**: small ferries with no AIS history: scheduled times, if the weather (Open-Meteo wind/waves) was within operating
  limits and no sailing-ban news exists. Otherwise the referee rules a cancellation.
- **P-NE1 (keep SECRET until needed publicly)**: if a true position is on land per OSM but outside Natural Earth 1:10m
  land/country polygons (or NE's coast is visibly offset by more than 0.5 km), use:
  - the OSM country/admin;
  - OSM natural=coastline for coast distance;
  - distance from the true point to NE international land borders of the OSM country, for border questions.
- **Tools notes**:
  - Overpass is often down. Use the OSM API `api.openstreetmap.org/api/0.6/map.json?bbox=` or `/way/<id>/full.json`.
  - RealTimeTrains and the FR24 web pages are blocked (use flights.py).
  - GTP needs the gtpv cookie from the first response.
  - TfL Journey Planner (`api.tfl.gov.uk/Journey/JourneyResults/<naptan>/to/<naptan>?date=YYYYMMDD&time=HHMM&mode=`) gives
    London rail/Elizabeth-line timetables for past dates.

## 8. ACTIVE STATE TRACKER
- Round 1: hider RED, seekers BLUE. Hiding period 2026-12-09T09:00Z → 2026-12-10T09:00Z. **FOUND 2026-12-14T13:33Z; score 7,186.3 min.**
- Round 2: hider BLUE, seekers RED. Start 2026-12-14T13:43Z at 36.3511902, 25.7674161; hiding period ends 2026-12-15T13:43Z.
- R1 hider zone fixed 2026-12-10T09:00Z (see r1_hider_truth.md). The score clock runs from 09:00Z.
  **Radius 1,207.5 m since 19:43Z (Prosperous Home).**
- Active curses: none. Time traps: none. Deck log: init only (audited 2026-12-10T09:00Z).
- Q1 (BLUE): Thermometer 3 mi, START St Pancras 09:00Z, END Ealing Broadway 09:48Z. Send to hider at 09:48Z; due 09:53Z.
  Truth: COLDER. **ANSWERED "COLDER" 09:50Z (within window): CORRECT.** The hider was near the port at that time
  (~36.3440, 25.7700).
- Deck audit after Q1: draw[Q1-thermometer] 2 cards (PU-DUPLICATE#2, TB-ORANGE#11), keep 1 (PU-DUPLICATE#2) = D2K1, OK.
  Hand: 1 card (Duplicate).
- Q2 (BLUE) Weather/Wind speed, asked 09:52Z. Seekers ≈ 51.509, -0.360 (Elizabeth line, Hanwell–Southall). Hider ≈ 36.3440, 25.7700.
  - geo.py hour 09Z: seekers 18.7 km/h, hider 12.3 km/h, so **LOWER**. Answered LOWER 09:54Z: **CORRECT**.
  - (The 10Z hour would give 15.8 vs 17.2, i.e. higher; the convention below decides.)
  - Deck: draw[Q2-weather] PCT-5#2, E43#1; keep PCT-5#2 = D2K1, OK. Hand: PU-DUPLICATE#2, PCT-5#2.
- Q3 (BLUE) Weather/Temperature, asked 09:55Z. Seekers at Southall 51.5058, -0.3785. Hider ≈ 36.3440, 25.7700.
  - 09Z hour: hider 14.8 °C vs seekers 12.1 °C, so **HIGHER**. Answered HIGHER 09:57Z: **CORRECT** (also robust at 10Z).
  - Deck: draw[Q3-weather] TB-BLUE#1, TB-BLACK#3; keep TB-BLACK#3 = D2K1, OK.
  - Hand: PU-DUPLICATE#2, PCT-5#2, TB-BLACK#3.
- Q4 (BLUE) Thermometer ½ mi:
  - START Hayes & Harlington 51.5030, -0.4206 at **09:59Z** (TfL timetabled call of the 09:27 from Farringdon; BLUE said ~09:58).
  - END Heathrow T2&3 51.4713, -0.4524 at 10:07Z. Crow-flies 4.16 km, so valid.
  - Hider (~36.3440, 25.7700): 2,665.84 → 2,666.06 km, so **COLDER** (+0.2 km; colder anywhere in the zone).
    Answered COLDER 10:09Z: **CORRECT**.
  - Deck: draw[Q4-thermometer] TB-ORANGE#3, TB-YELLOW#7; keep TB-YELLOW#7 = D2K1, OK.
  - Hand: PU-DUPLICATE#2, PCT-5#2, TB-BLACK#3, TB-YELLOW#7.
- BLUE position: Heathrow T2&3 station 10:07Z; landside T2/T3 about 10:12Z (51.4713, -0.4524). No flight booked yet.
- Q5 (BLUE) Radar Choose 8,450 km, asked 10:12Z from landside LHR T2/T3 (51.4713, -0.4524).
  - Hider at 2,666 km, so **YES**. Answered YES 10:14Z: **CORRECT**. Radar Choose used (cannot be re-asked except at double cost).
  - Deck: draw[Q5-radar] E35#1, TB-GREEN#1; keep TB-GREEN#1 = D2K1, OK.
  - Hand 5/6: PU-DUPLICATE#2, PCT-5#2, TB-BLACK#3, TB-YELLOW#7, TB-GREEN#1.
- Q6 (BLUE) Photo "Widest street" (base framing), asked 10:16Z, sent 10:31Z (window to 10:36Z).
  - Street: OSM tertiary 118107207 (the zone's highest-class road; the other tertiary ways are the same road chain).
    No width tags exist anywhere in the zone, so the choice is ACCEPTED. The spot is 0.2 m from the way, 263 m from the
    station, in zone; the slope rises to the west (17 m → 33 m).
  - Honesty check:
    - Sun alt 30.6°, az 182–186°, so "sun to the left" is OK; shadows are about 1.7× object height, so **"short shadows" is
      FALSE**.
    - Sky: Open-Meteo models disagree (ICON 100 % overcast vs ECMWF/GFS with strong direct radiation). The nearest
      observation, METAR LGSR 1020Z, is 23012KT 9999 FEW020, so "cloudless" is slightly overstated.
  - **CORRECTED by the referee**: "short shadows" → "low winter sun, shadows longer than the objects casting them";
    "cloudless pale-blue sky" → "pale-blue sky with at most a few small low clouds". Sent on time (no late penalty).
  - Deck: draw[Q6-photo] E09#1, keep E09#1 = D1K1, OK. Hand 6/6: PU-DUPLICATE#2, PCT-5#2, TB-BLACK#3, TB-YELLOW#7,
    TB-GREEN#1, E09#1 (Divine Blessing).
- Q7 (BLUE) Photo "Place of worship" (base: 5'×5' section, 3 elements), asked 10:40Z, sent 10:56Z (window to 11:00Z).
  - Chapel Agios Nikolaos, OSM way 726925655 (36.34491, 25.77121), 256 m from the station, in zone. RED shot the WSW-facing
    end wall (normal 255°) from about 36.3446, 25.7709.
  - Sun at 10:40–10:56Z: alt 30.3→29.7°, az 188→192°. That is about 65° to the viewer's RIGHT, so light comes from the right
    and shadows fall down-LEFT.
  - The description said "from the left / down-right" (mirrored), so it was **CORRECTED**. Everything else is accepted
    (elements plausible, grounded in Commons "Hafenort Anafi.JPG"; METAR FEW020 is consistent).
  - Deck: draw[Q7-photo] TB-ORANGE#15, gain (hand 7), discard E09#1 (back to 6) = D1K1 + hand-limit discard, OK.
  - Hand: PU-DUPLICATE#2, PCT-5#2, TB-BLACK#3, TB-YELLOW#7, TB-GREEN#1, TB-ORANGE#15.
- BLUE bookings (10 Dec): LH907 LHR 13:30Z → FRA 15:05Z; LH1284 FRA 16:30Z → ATH 19:20Z; tentative A3218 / A3328.
  - **LH907 ACTUAL**: ATD (wheels-off) 14:38Z, so off-block ≈ 14:20Z; landed FRA 16:44 CET = 15:44Z; gate ≈ 15:59Z.
    The delay is announced to BLUE at **12:30Z** ("ETD 14:20Z").
  - **LH1284 ACTUAL**: ATD 17:44 CET (off-block ≈ 16:29Z), landed ATH 21:05 EET (19:05Z). Gate closes ≈ 16:10Z. The FRA
    transfer needs MCT 45 min plus EES first entry, so **MISSED** if BLUE stays on LH907. BLUE would be Schengen-side at FRA
    ≈ 16:59Z (EES peak 60 min).
  - No later FRA→ATH direct runs on Thursday (A3 833 is weekend-only; LH1284 is the last).
  - A3601 does not run Thu 10 Dec, and BA636 does not run Thu 10 Dec: BLUE's claims are CONFIRMED.
  - Secret actuals, not for BLUE before they happen:
    - A3603 LHR 16:35Z: ATD 17:20Z, landed ATH 22:17 EET (20:17Z).
    - A3218 ATH→RHO 10 Dec: ATD 22:53 EET (20:53Z), landed 23:35 EET (21:35Z).
    - A3328 ATH→HER: ATD 23:56 EET (21:56Z), landed 00:34 EET (22:34Z).
- **P-WIFI2**: Wi-Fi YES on Lufthansa A320-family (FlyNet/Starlink) and on Aegean A320/A321/neo jets (EAN, European
  routes). Olympic ATR turboprops: NO. These are exceptions to the "LCC/regional = no" default.
- BLUE replan at 12:30Z (LH907/LH1284 dropped):
  - Heathrow Express T2&3 12:42Z → T5 12:46Z; at T5 departures about 12:50Z. Deadline 12:55Z, so OK.
  - **BA952** (A320 G-EUU): off-block ≈ 14:07Z (ATD 14:25Z), landed MUC 16:47 CET = 15:47Z, gate ≈ 15:57Z (T1). Delay < 15 min:
    no notice.
  - **MUC** T1 (non-Schengen) → T2 (Schengen, Aegean): no official MCT found, so the 90-min international fallback applies.
    Scheduled 90 min, so the plan is valid. Actual: gate 15:57Z → A3807 off-block ≈ 17:28Z = 91 min, so MADE.
    (Bus T1→T2 every 20 min after 17:00 local, 5–7 min ride; EES first entry here.)
  - **A3807** (A21N SX-NA): off-block ≈ 17:28Z (ATD 17:41Z), on time; landed ATH 21:37 EET = 19:37Z; gate ≈ 19:47Z.
  - **A3218** ATH→RHO: scheduled connection 40 min, which is below the ATH Schengen→domestic MCT of 50 min (OAG standard,
    third-party; Aegean on-line ~45). Actual: gate 19:47Z → A3218 off-block ≈ 20:41Z (ATD 22:53 EET = 20:53Z) = 54 min,
    so FEASIBLE if BLUE commit by 19:51Z.
    A3218 landed RHO 23:35 EET = 21:35Z; gate 21:40Z; domestic landside 21:55Z.
  - No delay ≥ 15 min on any leg, so no delay notices.
- Q8 (BLUE) Weather/Chance of rain, asked 19:37Z. Seekers at ATH 37.9364, 23.9445 (19Z: 23 %). Hider in Chora lower alleys
  ≈ 36.3496, 25.7670 (19Z: 80 %), so **HIGHER**. Answered HIGHER 19:39Z: **CORRECT**.
  - Deck: draw[Q8-weather] B11#1, E33#1; keep E33#1 (B11 discarded); discard TB-ORANGE#15 (hand limit) = D2K1, OK.
  - Hand: PU-DUPLICATE#2, PCT-5#2, TB-BLACK#3, TB-YELLOW#7, TB-GREEN#1, E33#1 (Prosperous Home).
- Q9 (BLUE) Radar 100 mi from ATH airport, asked 19:41Z. Hider ≈ 36.3496, 25.7670 is 239.2 km (148.6 mi) away, so **NO**.
  Answered NO 19:43Z: **CORRECT**.
  - Deck: draw[Q9-radar] TB-RED#10, TB-RED#19; keep TB-RED#10 = D2K1, OK.
- **E33 Curse of the Prosperous Home CAST 19:43Z** (after the Q9 answer). LEGAL:
  - no blocking curse active; not the endgame; non-blocking;
  - cost: discarded TB-YELLOW#7 (75) + TB-RED#10 (25) = 100 min ≥ 100 (L20 × 5);
  - **zone radius 805 m → 1,207.5 m** from 19:43Z, same centre. The hider (0.67 km from the centre) is inside.
  - Deck: discard YELLOW#7, RED#10; play E33#1; note logged, OK. Hand 4: PU-DUPLICATE#2, PCT-5#2, TB-BLACK#3, TB-GREEN#1.
  - **P-ZONE1 (public)**: a changed radius applies to everything zone-based from the cast onward: the endgame trigger
    (seekers within 1,207.5 m and off transit), "in your zone" photos, and hider confinement. Tiny Home would halve the
    CURRENT radius (to 603.75 m) and requires the hider to be inside it.
- BLUE @19:50Z: no question. Overnight landside at ATH (Schengen arrival, no immigration: landside ≈ 20:05Z).
  - **GQ340** ATH → JTR, Fri 11 Dec (ATR 72-600 SX-TW): STD 07:40 EET = 05:40Z; ATD 07:51 EET (off-block ≈ 05:39Z, on time);
    landed 08:28 EET = **06:28Z**; stand 06:33Z; domestic landside JTR ≈ **06:48Z** (36.3992, 25.4793).
  - Check-in deadline 04:55Z, met (BLUE at the terminal all night). No notice due. **No Wi-Fi** (Sky Express ATR turboprop).
- Q10 (BLUE) Radar 10 mi from JTR (36.3992, 25.4793), asked 2026-12-11T06:28Z. Hider ≈ 36.3496, 25.7670 is 26.34 km
  (16.37 mi) away, so **NO**. Answered NO 06:30Z: **CORRECT**.
  - Deck: draw[Q10-radar] E03#1, TB-ORANGE#4; keep TB-ORANGE#4 = D2K1, OK.
  - Hand 5: PU-DUPLICATE#2, PCT-5#2, TB-BLACK#3, TB-GREEN#1, TB-ORANGE#4.
- Q11 (BLUE) Matching 2nd admin division, asked 2026-12-11T06:31Z at JTR. Seekers: Περιφερειακή Ενότητα Θήρας (Nominatim
  county). Hider (Anafi): Nominatim county = Περιφερειακή Ενότητα Θήρας, so **YES**. Answered YES 06:33Z: **CORRECT**.
  - Deck: draw[Q11-matching] TB-ORANGE#8, TB-RED#2, E17#1; keep E17#1 = D3K1, OK.
  - Hand 6/6: PU-DUPLICATE#2, PCT-5#2, TB-BLACK#3, TB-GREEN#1, TB-ORANGE#4, E17#1.
  - RED's log misstates Fog as 5 h; it is **1 h (fixed)**. RED told via inbox.
- Q12 (BLUE) Weather/Humidity, asked 2026-12-11T06:35Z at JTR. 06Z values: seekers 80 %, hider (≈ 36.3496, 25.7670) 76 %,
  so **LOWER**. Answered LOWER 06:37Z: **CORRECT**.
  - Deck: draw[Q12-weather] E20#1, TB-RED#9; keep TB-RED#9 then discard it (hand limit) = D2K1, OK. Hand 6/6 unchanged.
- Q13 (BLUE) Radar 25 mi from JTR, asked 2026-12-11T06:38Z. Hider 26.34 km (16.37 mi) away, so **YES**.
  Answered YES 06:40Z: **CORRECT**.
  - Deck: draw[Q13-radar] E11#1, E31#1; keep E11#1 (E31 discarded); discard TB-ORANGE#4 (limit) = D2K1, OK.
  - Hand 6/6: PU-DUPLICATE#2, PCT-5#2, TB-BLACK#3, TB-GREEN#1, E17#1, E11#1.
  - RED plans Express Route against a through-ship call. Note for adjudication: on a ship, "end of a line" = that vessel's
    final port of the voyage.
- BLUE plan @2026-12-11T06:45Z:
  - **A3355** JTR→ATH 11 Dec (A320 SX-DV): STD 12:20 EET = 10:20Z, ATD 10:23Z, off-block ≈ 10:18Z. FR24 has no landing
    record; with a 31–34 min airborne time, landed ≈ 10:56Z (est.), gate ≈ 11:06Z. Wi-Fi yes.
  - **A3316** ATH→HER (A320 SX-DV): STD 15:30 EET = 13:30Z, ATD 13:42Z (off-block ≈ 13:30Z), landed 16:20 EET = 14:20Z,
    gate 14:25Z, landside 14:40Z (35.3397, 25.1803). Wi-Fi yes. Domestic connection 2h24, OK.
  - HER airport → port: about 4 km. City bus or walk (~55 min).
  - **Blue Star Chios Sun 13 Dec** (Rhodes 09:00 → … → Heraklion 22:00 → Anafi Mon 01:05 local, per GTP):
    **DID NOT SAIL ON SUNDAY.**
    - VesselFinder (real ~13 Dec 17:50Z): MOORED at Rhodes since ATA 13 Dec 06:51Z; destination HALKI, ETA 14 Dec 10:45Z.
    - Forecast: Karpathos/Kasos straits Sun 25–31 kn sustained, gusts ~45 kn (Bft 7, typical Carpathian Sea ban); easing
      Mon from 08Z.
    - No operator notice found online (the announcement list loads via JS).
    - Ruling: Sunday call at Heraklion/Anafi CANCELLED. **BLUE notice at Sun 13 Dec 07:00Z** (scheduled Rhodes departure).
    - The revised Monday itinerary (Rhodes ≈ 08:45Z, Halki 10:45Z; the rest of the chain shifts about +25–26 h) must be
      checked from AIS when the time comes.
    - Knock-on: the Mon 17:00 Piraeus→Santorini→Anafi run of the same ship is very likely not operated as scheduled.
  - Earlier legal arrivals at Anafi on 11–13 Dec: NONE (GTP: 0 sailings Fri 11 and Sat 12; Sunday only this Blue Star call).
  - Backup Maistros Mon 14 Dec 12:30 Athinios → Anafi 13:59: schedule-valid (future). Monday weather near Anafi is easing.
- BLUE plan @2026-12-13T07:05Z (after the Blue Star notice). RED pinged at all checkpoints through 13 Dec 02:40Z and played
  nothing.
  - Heraklion town → airport by city bus, at the terminal by 08:45Z (domestic deadline 08:45Z): OK, as planned.
  - **A3307** HER→ATH (A21N SX-NA): off-block ≈ 09:44Z (14 min late, so no notice), ATD 09:54Z, landed ATH 12:31 EET =
    **10:31Z**, gate 10:41Z. Wi-Fi yes.
  - "Earlier ATH–JTR Sunday afternoon flight" = **OA366 / A3366**, STD 14:10 EET = 12:10Z. It is the first departure after
    the 50-min domestic MCT (≥ 11:31Z). Actual: ATD 14:39 EET = 12:39Z, off-block ≈ 12:27Z (+17 min, so a NOTICE at 11:10Z);
    landed JTR 15:16 EET = **13:16Z**, landside ≈ 13:36Z. ATR, no Wi-Fi.
    GQ346 / OA364 not needed. (A3358 14:55Z also existed.)
  - Walk JTR → Athinios: 10.55 km (OSRM), +438 m ascent, so 185 min under P-WALK1 (not BLUE's 2h10). Arrival ≈ 16:41Z
    (18:41 local, after dark). Legal road walking.
    KTEL: airport–Fira (line 11) runs in winter but no Fira→Athinios service except before ship departures; no confirmed
    Sunday-evening bus. The walk is valid.
  - Wait at Athinios port overnight (36.3866, 25.4293).
  - **Maistros Mon 14 Dec** 12:30 → 13:59 EET (10:30Z → 11:59Z): future, per §7.9. Forecast Mon 10–12Z: wind 7–9 kn,
    waves 0.6–0.8 m, so it OPERATES ON SCHEDULE.
  - Blue Star Chios revised (referee ruling, §7.9): departs Rhodes Mon 14 Dec ≈ 08:45Z (10:45 local); everything about
    +26 h. Heraklion ≈ Mon 22:05Z (Tue 00:05 local), Anafi ≈ Tue 01:10Z (03:10 local), Santorini ≈ Tue 02:30Z.
    **Mon 17:00 Piraeus → Santorini → Anafi sailing CANCELLED** (the ship is elsewhere). Notice Mon 14 Dec 06:00Z.
- **Mon 14 Dec, Maistros at Anafi (§7.9, calm)**: berthed 11:59Z; BLUE on the quay **12:01Z** (36.3434, 25.7696, port bus
  stop / pier root). Maistros departs Anafi for Santorini (scheduled 14:00 local = 12:00Z) at **12:03Z** (minimum realistic
  turnaround). So BLUE are **OFF TRANSIT at 12:03Z**.
  - **ENDGAME TRIGGERED 2026-12-14T12:03Z** (BLUE ~90 m from the station icon, inside 1,207.5 m). SECRET: not to be told to the
    GM/public.
  - Hider's final spot: **36.3511902, 25.7674161** (OSM node 10087638325 on steps way 1102412497, upper Chora below the Kastro,
    small church ~13 m E). On the mapped path (0 m), public, 835 m from the icon. LEGAL. BLUE→spot crow-flies 0.89 km.
  - The hider was there continuously from 08:45Z (hider_log).
- **P-OFF1 (public)**: off transit = disembarked AND the vehicle has left that stop. If the vehicle terminates and stays,
  the seekers are off transit once they have left the vehicle and its boarding area (gangway/platform edge).
- **P-END1**: endgame search adjudication.
  - Seekers declare routes on mapped paths/streets with times. Walking 4.5 km/h plus 1 min per 10 m of climb (P-WALK1);
    stepped alleys ≈ 3.5 km/h effective.
  - The hider is FOUND when a declared route or search passes within 5 ft after spotting. Spotting: open, unobstructed
    spot with line of sight ≤ 30 m → spotted; partially concealed → .50 at ≤ 10 m, .85 at ≤ 3 m (GM rolls).
  - The public message says only "not found" or "FOUND at <UTC>".
- 12:03Z **E17 Impenetrable Fog cast** in the endgame: legal (no blocking curse; not prohibited in the endgame). Cost roll
  logged by the deck tool: d6 = 5 (odd), so **NO EFFECT**. Card played. Deck OK.
- Q14 (BLUE) Radar ½ mi, asked 12:04Z from the quay (36.3434, 25.7696). Hider at 0.89 km, so **NO**. Answered NO 12:06Z:
  **CORRECT**.
  - Deck: draw[Q14-radar] E34#1, B06#1; keep E34#1 = D2K1, OK.
  - Hand 6/6: PU-DUPLICATE#2, PCT-5#2, TB-BLACK#3, TB-GREEN#1, E11#1, E34#1.
- SEARCH 1: BLUE quay → first hairpin on the main road, from 12:04Z.
  - Road route 532 m (OSRM car profile along the road; BLUE's ~450 m is short); climb about 50 m. 7.1 + 5 = 12 min, so
    arrival **12:16Z** at 36.3475, 25.7702.
  - At 12:06Z: about 140 m along the road, 36.3442, 25.7705.
  - Closest approach to the hider ≈ 478 m, with the hider about 150 m higher inside the village alleys. **Not found, no roll.**
- Q15 (BLUE) Expert photo "Nearest street", asked 12:17Z, sent 12:33Z (in window).
  - Taken from the FIXED spot (36.3511902, 25.7674161) on steps way 1102412497 (0 m); facing ~N up the steps; the way turns W
    after ~6 m (consistent with "steps turn out of sight"). Nearest street = this stepped lane under P-STREET1. ACCEPTED.
  - Light, per the §7.9 forecast for the 12Z hour: high cloud 73–100 % (thin cirrostratus) but direct radiation 280–330 W/m²
    with the sun at alt 22–23°, az 212–215° (behind-left). So the sun is a bright hazy disc and shadows are soft but clear;
    the left wall shades the steps and the upper right-hand wall is in hazy sunlight.
  - **CORRECTED**: "uniformly pale grey-white sky (thin high cloud, sun a faint bright patch) → very faint soft shadows; one
    side wall slightly brighter" → "milky pale sky with thin high cloud, sun a bright hazy disc behind-left → soft-edged but
    clear shadows: steps and left wall in shade, upper part of the right-hand wall in hazy sunlight".
  - Deck: draw[Q15-photo] TB-YELLOW#5, gain, discard E34#1 = D1K1 + hand limit, OK.
  - Hand: PU-DUPLICATE#2, PCT-5#2, TB-BLACK#3, TB-GREEN#1, E11#1, TB-YELLOW#5.
- **P-STREET1 (public)**: in photo questions a "street" is any mapped public thoroughfare (OSM highway road classes, plus
  pedestrian streets and stepped/footway lanes running between buildings in a built-up area). Paths and tracks in open
  country are not streets.
- SEARCH 2: BLUE hairpin (36.3475, 25.7702) → ARGO junction (36.3507, 25.7736) from 12:17Z.
  - Road route 1,672 m, about 120 m climb: 34 min, so arrival ≈ **12:51Z** (BLUE's 1.1 km is short).
  - At 12:33Z: 780 m along, 36.3467, 25.7724.
  - Closest approach to the hider so far 431 m (at the start). **Not found.**
- SEARCH 3 / Q16: BLUE from 36.3467, 25.7724 at 12:35Z → lower switchbacks → paths 497980772 / 497980762 → declared Q16
  point 36.3481, 25.7698.
  - OSRM foot 774 m, about 75 m climb (down then up): 17.8 min, so **arrival and asking time 12:53Z** (BLUE estimated
    12:46Z).
  - RED's pre-committed answer "NO" (logged 12:48Z) is **delivered at 12:55Z**, inside the window. P-ANS1 applies.
- Q16 Radar ¼ mi (402.3 m) at the declared point. Geodesic (Vincenty) to the hider: **404.2 m**. The point lies on path
  497980762 (1.3 m off; that path point is 403.1 m away), so the hider is outside, **NO**: **CORRECT**, by about 1–2 m.
  - The declared coordinates are used as given (P-ASK1). BLUE are not yet on footway 118631908 at that point (16.8 m away;
    its nearest point is 393 m, which would have been YES).
  - Deck:
    - draw[Q16-radar] PU-D1D2#3, E50#1; keep D1D2 = D2K1, OK.
    - play D1D2 (discard E11): draw and keep TB-RED#21 + PU-D2E2#2; hand 7 > 6, resolved by playing D2E2 immediately.
    - D2E2: limit 8; draw and keep E07#1 + B17#1; discard B17. All legal.
  - Hand 7/8: PU-DUPLICATE#2, PCT-5#2, TB-BLACK#3, TB-GREEN#1, TB-YELLOW#5, TB-RED#21, E07#1.
- BLUE position at 12:55Z: about 70 m beyond the Q16 point on the old footpath, ≈ 36.3486, 25.7695. Closest approach so far
  ≈ 402 m. **Not found.**
- SEARCH 4 / Q17: BLUE from 12:56Z (36.3486, 25.7695): old footpath → village southern lane → W to 36.350053, 25.766886.
  - OSRM foot 936 m, net climb about 114 m (the DEM's 225 m cumulative is noise); 130 m used. 12.5 + 13 + 2.5 min of
    junction scans = 28 min, so **Q17 asked at 13:24Z**.
  - RED's answer (stamped 13:17Z) is held and **delivered 13:26Z** (P-ANS1).
  - Closest approach to the hider ≈ 124 m (36.3503, 25.7682), across the dense stepped village with ~30 m height difference.
    No line of sight, so **not spotted / not found**. BLUE at 13:26Z: at the Q17 point.
- Q17 Measuring, commercial airport: both nearest = JTR (OurAirports large, scheduled). Vincenty: seekers 26,454 m, hider
  26,474 m, so **FURTHER**: **CORRECT**.
  - Deck: draw[Q17-measuring] TB-ORANGE#1, TB-ORANGE#14, B19#1; keep TB-ORANGE#1 = D3K1, OK.
  - Hand 8/8: PU-DUPLICATE#2, PCT-5#2, TB-BLACK#3, TB-GREEN#1, TB-YELLOW#5, TB-RED#21, E07#1, TB-ORANGE#1.
- SEARCH 5 / Q18 (Measuring, museum): BLUE from 13:27Z at node 10087144476.
  - Route: 118107211 → 1103789290 → 497465029 → 506995938 to the Q-point (node 4965967945), 103.6 m: **asked 13:30Z**.
    RED's answer (stamped 13:29Z) is delivered **13:32Z**.
  - Museum: the only OSM tourism=museum near Chora is Αρχαιολογική Συλλογή Ανάφης (node 10090375773, 36.35148, 25.76765),
    nearest for both. Hider 38.6 m, seekers 75.1 m, so **CLOSER**: **CORRECT**.
  - Deck: draw[Q18-measuring] TB-ORANGE#10, PU-VETO#1, NOTHING#2; keep VETO; discard E07 (limit) = D3K1, OK.
  - Declared continuation: 1102368240 → 1103820002 → 1102368235 → 1102368234, which DEAD-ENDS on the hider's steps (way
    1102412497) at node 10087144485. BLUE are there at 13:32Z.
  - The shortest mapped link to their declared next way 506995938 is east along the steps, through the hider's node
    10087638325 (P-ROUTE1).
  - The hider is exposed on the steps; first clear sight at the bend about 7 m away. **FOUND 2026-12-14T13:33Z** (no roll).
- **P-ROUTE1 (public)**: when a declared route names consecutive ways that are not directly connected, the referee joins
  them by the shortest mapped walking connection.
- **ROUND 1 RESULT (RED hider)**:
  - Raw hiding time 2026-12-10T09:00Z → 2026-12-14T13:33Z = **6,033 min (100 h 33 min)**. No pauses (no overdue answers,
    no Move).
  - Hand at the end: TB-BLACK#3 300, TB-GREEN#1 100, TB-YELLOW#5 75, TB-ORANGE#1 50, TB-RED#21 25 (= 550);
    PCT-5#2 = 5 % × 6,033 = 301.65; PU-DUPLICATE#2 copies the best time bonus (PCT-5 301.65 > Black 300) = 301.65;
    PU-VETO#1 has no value.
  - **TOTAL = 6,033 + 550 + 301.65 + 301.65 = 7,186.3 min = 119 h 46.3 min.** No other awards or traps.
  - Prosperous Home ends with the round.
- **ROUND 2**: BLUE hides. Starts 10 min after the find = **2026-12-14T13:43Z** from the hiding spot 36.3511902, 25.7674161
  (Chora, Anafi; now public). The 24 h hiding period ends **2026-12-15T13:43Z**. The deck is reshuffled (deck_2). The §7.9
  future-events rule applies to everything (all after real now).
- **GM reminder (binding)**: public output must contain no margins or distances relating seekers to the hider, only
  answers, positions of the seekers, and found / not found.
- **P-ANS1 (public)**: a question is asked when the seekers actually reach the declared trigger point or time, as computed by
  the referee. An answer the hider sends earlier is held and counts as sent at (asking time + the hider's stated delay,
  here 2 min). Content is re-checked at the true asking moment.
- **P-ASK1 (public)**: declared asking coordinates are used as given (radar and measuring are computed from them with
  geodesic distances). It is the seekers' responsibility to declare the point they mean.
- **P-MAISTROS**: small passenger vessel. Cancelled if the forecast or observed sustained wind on the route is ≥ 22 kn
  (Bft 6) or the significant wave height is ≥ 2.0 m at sailing time.
- **P-FERRY2**: when a ferry cancellation or weather hold has no timestamped operator notice, the team learns it at the
  scheduled departure from the voyage's origin port (or when AIS shows non-departure, if earlier and relevant). Revised
  timetables are ruled from AIS/operator data.
- **P-FERRY3**: Greek domestic ferries: foot passengers must be at the port ≥ 30 min before departure (ticket/ID check;
  boarding closes about 15 min before).
- **P-ADM-GR (public)**: Greece admin levels for questions follow Nominatim:
  - 1st = Region (Περιφέρεια, "state", ISO 3166-2:GR);
  - 2nd = Regional unit (Περιφερειακή Ενότητα, "county");
  - 3rd = Municipality (Δήμος);
  - 4th = Municipal unit (Δημοτική Ενότητα, where it exists; otherwise community).
  - Decentralized administrations are ignored.
  - General precedent: use the Nominatim state / county / municipality hierarchy unless the country's official structure
    clearly differs.
- **P-WIFI4**: Sky Express ATR 72 = no Wi-Fi. Sky Express A320neo/A321neo: unknown, so no unless shown.
- **P-MCT2**: MUC has no official MCT, so the 60/90 fallback applies. ATH Schengen/domestic ↔ domestic is 50 min (separate
  tickets).
- **P-CONN1**: connection feasibility is judged on ACTUAL gate arrival vs ACTUAL off-block (off-block = ATD − taxi-out:
  10 min, 15 at mega-hubs; ATH 12). A tight or sub-MCT scheduled plan still works if reality gives ≥ MCT, and fails if not.
- **P-DELAY2**:
  - Delays < 15 min (off-block vs STD) are not announced in advance; the team just experiences them.
  - Delays ≥ 15 min are announced at the later of (STD − 60 min) and (the moment the team is at that airport or about to
    leave for it), with the real estimated off-block time.
- **P-WIFI3**: BA A320-family short-haul: Wi-Fi YES (EAN). Aegean A320ceo/A321neo: YES.
- **P-TH1 (public)**: a thermometer START/END given as "when the train calls at X" uses the timetabled (or actual, if known)
  call time at X, and the station's position.
- BLUE timeline: 09:00 St Pancras → 09:12 Thameslink → 09:16 Farringdon → 09:27 Elizabeth line → 09:48 Ealing Broadway →
  10:07 LHR T2&3 station → about 10:12 landside T2/T3 (51.4716, -0.4540).
