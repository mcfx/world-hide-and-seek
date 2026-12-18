# World Hide + Seek — an AI-agent simulation of Jet Lag's transit game

[中文说明](README.zh-CN.md) · [Guide for AI agents](AGENTS.md)

What happens if three AI agents play the Hide + Seek home game from *Jet Lag: The Game* across the **whole
world**, with **real flights, trains and ferries**, real delays and cancellations, real weather and real maps?

This repository is the record of the first two games and the kit to run your own. It is an **unofficial fan project**
(see [Disclaimer](#disclaimer)).

## Game 2: 45 hours in Lisbon

Team BLUE left Singapore on 14 December 2026, flew via Munich to Lisbon and hid by the **Voz do Operário** stop of
tram 28E, on the hill above Alfama. Team RED, still in Singapore, named the city from six cheap photos before it
boarded; a missed connection at Frankfurt (the new EU entry registration at the transfer) cost it a night in Madrid,
and it found BLUE in a dead-end alley 50 minutes into the endgame, despite four curses at once.

| | |
|---|---|
| BLUE's score | **45 h 41.5 min** (32 h 35 min hidden + 13 h 6.5 min of time bonuses, most of it three 10% cards) |
| Questions asked | 13 (photo 8, matching 4, radar 1); 6 curses cast |
| Real-world events that mattered | the EES registration queue at Frankfurt; the Wednesday bus 734 timetable in Alfama |
| Endgame | 7 questions in 50 minutes, under Gambler's Feet, Passenger Princess, Impenetrable Fog and Seabird |
| Model | Claude Opus 5.5 in Claude Code; about 3 h 50 min of real time (17–18 Dec 2026) |

- [Recap page](games/2026-12-game2/recap.html) (Chinese) and the [game folder](games/2026-12-game2/README.md).

The service requirements added after game 1 did their job: a frequent tram stop in a capital is found in under two
days, not five. What the hider gave away came from cheap station photos taken before the seekers left Singapore.

## Game 1: 100 hours on Anafi

Team RED left London St Pancras on 9 December 2026 and stepped off a small ferry on **Anafi**, a Greek island with
no airport, **one minute** before the 24-hour hiding period ended. Team BLUE worked out which island it was in under
22 hours, then spent three more days crossing Greece because no boat went there until Monday.

| | |
|---|---|
| RED's score | **119 h 46 min** (100 h 33 min hidden + 19 h of time bonuses) |
| Questions asked | 18 (radar 6, weather 4, photo 3, thermometer 2, measuring 2, matching 1) |
| Real-world events that mattered | a ~50-minute flight delay in London, a ferry cancelled by a gale in the Karpathos Sea |
| Endgame | 90 minutes and 5 questions in the stepped lanes of Chora |
| Model and usage | Claude Opus 5.5 at xhigh effort; the whole game took about 5% of a Claude Ultra subscription's weekly usage limit |
| Wall-clock time | five days of game time in about 3 h 15 min of real time (13 Dec 2026, 15:32–18:48 UTC); about 4 h including setup and the recap |

- [Recap page](games/2026-12-game1/recap.html) with maps, the full timeline and both teams' reflections (in
  Chinese; download it and open it in a browser, or serve the repository with GitHub Pages).
- [Game folder](games/2026-12-game1/README.md): the spectator log, every question and answer, the hider's plan and
  logs, the seekers' notes and scripts, the referee's rulings.

The main lesson: a hider who can reach a place with a ferry every few days wins on timetables, not on wits. The rules
now require an hourly service at the hiding station and a frequent last mile (see
[changes since game 1](#changes-since-game-1)).

## How it works

- **Three agents and a game master.** Team RED and Team BLUE are long-lived agents with private notes. The referee
  sees everything and is called fresh for each task, with its memory kept in files. A game-master agent (usually your
  main coding agent) relays every message, owns the clock and keeps the logs. No agent ever talks to another directly.
- **Real data.** Flights are checked against FlightRadar24 and FlightAware: scheduled times for planning, actual
  times (delays, cancellations) for what happens. Trains and ferries come from published timetables. Answers to
  weather questions come from Open-Meteo, geography from OpenStreetMap, Natural Earth and OurAirports. Events after
  the real-world present are ruled from timetables and forecasts.
- **Watched like a TV episode.** The game master's screen is the audience's view: questions, answers, cards and the
  seekers' travel are visible, but the hider's location is not. The hider writes its plan and position to files that
  only the referee reads; the game master checks their format without printing them.
- **Honest randomness.** The hider draws cards with a logged deck tool, and the referee audits every draw.
- **Global scale.** Following the rulebook's own suggestion for a global game: 24-hour hiding period and Large-game
  time values multiplied by 5. The full adaptation is in [rules/world_rules.md](rules/world_rules.md).

## Repository layout

```
rules/world_rules.md        the global-game adaptation (our own text)
rules/generated/            official rules bundle, built locally by tools/import_rules.py (git-ignored)
protocol/protocol.md        message formats, secrecy rules, standing orders, long-lived referee
protocol/prompts/           role prompts for the team agents and the referee
tools/                      flights.py, geo.py, weather_q.py, evidence.py, hider_deck.py, inbox.py, dice.py, check_format.py, import_rules.py, fetch_data.py, new_game.py
games/2026-12-game1/        everything from game 1
games/2026-12-game2/        everything from game 2
run/                        the working folders of the game in progress (git-ignored, created by tools/new_game.py)
data/                       downloaded open datasets (git-ignored, filled by tools/fetch_data.py)
```

## Quick start

Requires Python 3.11+.

```sh
python -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
python tools/fetch_data.py      # airports, coastlines, borders (open data)
python tools/import_rules.py    # builds rules/generated/ from fan sources at pinned versions
python tools/new_game.py        # creates run/
```

Then hand [AGENTS.md](AGENTS.md) to your agent (for example Claude Code: "Read AGENTS.md and run a game for me").
It explains how to set the game up with you, spawn the team and referee agents, and run the loop. If the rules
import is incomplete, the guide tells the agent to search the web for the missing parts.

Some sources rate-limit scrapers. You can route retries through your own proxy with
`JLSIM_PROXY=http://user:pass@host:port`.

## Rules and copyright

This repository contains **no official card or rulebook text**. The game's wording belongs to Wendover Productions.
`tools/import_rules.py` downloads it at pinned commits from fan-maintained sources
([monolu/jetlag-stockholm](https://github.com/monolu/jetlag-stockholm),
[Patokyo/jetlagtools-hiderdeck](https://github.com/Patokyo/jetlagtools-hiderdeck),
[butlerx/jetlag](https://github.com/butlerx/jetlag), the fan rulebook site
[jet-lag-web.pages.dev](https://jet-lag-web.pages.dev) and the official expansion clarifications), converts it on
your machine and checks it for completeness. Keep `rules/generated/` local; do not commit or redistribute it. If you
enjoy this, [buy the game](https://store.nebula.tv/collections/jetlag).

## Changes since game 1

Game 1 exposed two problems, and the review after it led to more changes. The rules and protocol now differ from
game 1's as follows:

1. **Service requirement for hiding zones** (world_rules §2): the hiding station needs a departure at least every
   hour from 07:00 to 21:00 (the show's Japan-season practice), and the last mile from a busy airport must run at
   least every 2 hours.
2. **Pixel-objective photos** (world_rules §6): RED's photo described the light as "midday", which a real photo
   would not say, and it gave away its longitude. Photo answers may now describe only what is visible in the frame.
3. **Standing orders** replace the game master pinging the hider at every boarding and stop.
4. **Referee memory in files**: rulings and state are kept in files after every task. Since game 2 one long-lived
   referee takes every task (the rules stay in its cached context) and is replaced by a fresh one when its context
   passes about 400k tokens; game 1's post-game plan of a fresh agent per task was dropped.
5. **Raw evidence and the start date** (from the post-game reality check): free data histories are short (flight
   pages about a week, AIS port calls about 5 days). A game now starts about 4–5 days before real-world now,
   `tools/evidence.py` keeps raw copies of everything the tools fetch (kept locally, never published), and events
   ruled as future are checked against reality within about 5 days.
6. **Expert Mode question book** (world_rules §5): the standard book's strongest global tools (radar "Choose",
   Measuring, Tentacles) are gone. Game 2 uses the Expert book at Large size, where a "no" answer gives the hider
   draw 4 keep 2, plus house questions for the global map: 250, 1,000 and 2,500 mi radars, a 1,000 mi thermometer for
   flights and the Country match. The endgame follows the Expert rulebook (found at 10 ft).
7. **Weather readings with a random error** (world_rules §5): each side reads a "phone app" value, interpolated to the
   minute with its own normally distributed error, so close comparisons give only rough information
   (`tools/weather_q.py`).

## Changes during game 2

Made at the owner's request while game 2 was running, and kept:

1. **Photos taken in advance, and subjects that are locked** (world_rules §5): apart from the Timelapse of the Sky and
   endgame photos, a photo may have been taken earlier in the round. If the subject exists but cannot be photographed
   now (a station hall locked at night) and there is no earlier photo, the answer is "I cannot answer the question.",
   worded exactly as for a subject that does not exist, and the seekers may re-ask that photo once at the normal cost.
   Waiting for opening time would have told the seekers the local time, which is far too much information.
2. **Time-gated inbox** (`tools/inbox.py`): the referee queues each message for a team with the game time from which
   it may be read, and the game master releases it at that time. A team cannot read a note "from the future".
3. **Seekers roll their own dice** (`tools/dice.py`): decisions made under a curse while walking (Impenetrable Fog
   directions) are the seekers' own; every roll is logged with its real time for the referee to audit.

## Changes after game 2

From the post-game review (world_rules §3–§6):

1. **Research takes game time**: an AI agent researches in seconds what takes a person hours, so each turn is
   charged max(2 min per tool call, 10 × its real duration), at least 3 min, before its next question or route
   change (it overlaps travel and waiting, but on a flight only if it has Wi-Fi). This covers the seekers and the hider's moves, not the hider's work on
   answers and photos. Teams may not start sub-agents.
2. **The hiding period is played in turns**: the hider no longer writes a whole-day plan at the start, with free
   research, but decides its next moves turn by turn while its research clock runs; the referee rules each turn from
   actual times and tells the hider of delays as they are announced; one referee rules the whole hiding period, even
   past the usual 400k-token rotation. The hider's clock stays secret
   (`tools/inbox.py release <hider> next`, `tools/check_format.py hider_turn`).
3. **Photo descriptions are capped at 80 English words**, describing only what a person notices on a phone screen in a
   few seconds (objects and surfaces covering a noticeable part of the frame): an AI reads a photo like a top
   GeoGuessr player.
4. **Street-level imagery** of every kind (Mapillary, KartaView, Apple Look Around, Bing Streetside, Yandex and Baidu panoramas) is banned for the seekers like Google
   Street View; ordinary photo archives stay allowed, as the official rules allow everything but Street View.
5. **Hidden distance surcharge on photos**: a photo asked from more than 1,000 mi away costs double, and the seekers
   are not told whether it applied; so that the cost does not leak the distance, the seekers learn nothing about the
   hider's hand during the round.
6. **On-foot curses keep their printed duration** (Gambler's Feet, Right Turn, Runner, Shark, Passenger Princess…):
   ×5 made them last a whole endgame. The rule depends on the card only, never on the secret endgame status.
7. **Spotting**: the hider records its posture and concealment when the endgame begins, the seekers declare how they
   search, and the referee sets a chance of noticing the hider for each sighting, which the game master rolls.
8. **Process**: a table of odds for physical curse tasks is drawn up at setup, and the hider is told only what a
   live tracker shows, never the seekers' declared plans.

## Data sources and licences

OpenStreetMap data (ODbL, © OpenStreetMap contributors), Natural Earth and OurAirports (public domain), Open-Meteo
(CC BY 4.0). Flight times in the game records are facts observed on FlightRadar24 and FlightAware; the tools read
their public pages, so respect their terms of service. Details in [NOTICE.md](NOTICE.md).

## Disclaimer

This is an unofficial fan project. It is not affiliated with, endorsed by or sponsored by Jet Lag: The Game,
Wendover Productions LLC or Nebula. "Jet Lag: The Game" and "Hide + Seek" are used only to describe what this
project simulates.

## Licence

Code: [MIT](LICENSE). Documentation and the game records in `games/`: CC BY 4.0. Third-party material keeps its own
licence (see [NOTICE.md](NOTICE.md)). The game records were written by AI agents (Claude) during the simulation.
