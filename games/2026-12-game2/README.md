# Game 2 — December 2026: 45 hours in Lisbon

One round: **Team BLUE hid, Team RED sought** (die roll). Start: Dhoby Ghaut MRT station, Singapore, Monday
2026-12-14 01:00 UTC (09:00 local). Both teams held Singapore passports; as an owner's exception, airside connections
at otherwise excluded Middle East hubs were allowed. The simulation ran on 17–18 December 2026 (real time), so every
transport event in the round had already happened and was ruled from real data; nothing was ruled from forecasts.

**Result:** RED found BLUE at 2026-12-16 09:35 UTC at the end of Beco do Forno da Galé, a 14 m dead-end alley in
lower Alfama, Lisbon. BLUE's score: 1,955 min hidden + 200 min of time bonuses (yellow 75 × 2, Expert red 50) +
3 × 195.5 (three 10% bonuses) = **2,741.5 min (45 h 41.5 min)**.

Start with the [recap page](recap.html) (Chinese, with maps). The spectator log, [log.zh-CN.md](log.zh-CN.md), is
also in Chinese; everything the agents wrote is in English.

## What happened, briefly

- **Hiding (14 Dec):** MRT to Changi, SQ368 to Munich, the first Schengen entry with the new EES registration at the
  Munich transfer, LH1780 to Lisbon, the metro to Martim Moniz and a 905 m climb to the **Voz do Operário** stop of
  tram 28E (Graça/São Vicente), reached at 00:41 UTC. Its 805 m zone covers Alfama, the Castle hill, Mouraria and
  Graça: about 94 km of mapped paths and 89 named alleys. The new service requirements held (trams every 8–19 min,
  metro from the airport every 6–10 min).
- **Opening (15 Dec, from Singapore):** six cheap photo questions in about two hours. A clear night sky, a station
  with no interior, a stone-paved street, a tram stop on a steep sett street with overhead wires, a deep-red house and
  a harbour basin with a low far shore: RED named Lisbon (and a stop about 400 m from the right one) before boarding.
- **Travel (15–16 Dec):** SQ326 to Frankfurt; the planned connection to Lisbon failed on the EES check at the
  transfer, so RED went on to Madrid, slept at Barajas and took the first flight to Lisbon. BLUE's curses were timed
  for the long flight (Strongman, cast through a standing order at pushback) and cost RED little.
- **Endgame (16 Dec):** it began at 07:57 UTC when RED stepped off the metro at Martim Moniz, inside the zone. Seven
  questions in 50 minutes (elevation band, hospital, ¼-mile radar, photo, museum, library, selfie) narrowed it to one
  cluster of dead ends. Gambler's Feet, Passenger Princess, Impenetrable Fog and Seabird made walking slow, so RED rode
  a bus and asked questions standing still, then walked straight to the first alley on its list.

## Run statistics

| | |
|---|---|
| Model | Claude Opus 5.5 in Claude Code |
| Wall-clock time | 17 Dec 2026 20:28 UTC (setup) → 18 Dec 00:21 UTC (found); about 3 h 50 min for 2 days 8 h of game time |
| Agents | game master; Team RED; Team BLUE; four referees in turn (each replaced at about 400k tokens of context); one recap agent |
| Context at the end | Team BLUE about 540k tokens, Team RED about 480k; the referees about 400k, 405k, 375k and 370k when replaced or at the end |
| Questions | 13 (photo 8, matching 4, radar 1); 6 curses cast |

## Files

| Path | What it is |
|---|---|
| `recap.html`, `recap/` | the recap page and the scripts to rebuild it (`python recap/fetch_osm.py` once, then `python recap/build.py`; needs `tools/fetch_data.py` first) |
| `log.zh-CN.md` | the game master's spectator log (Chinese) |
| `questions.md` | all 13 questions with answers and rewards |
| `gm_state.md` | the game master's working state (event queues, pending notices) |
| `teams/blue/` | the hiding plan, notes, in-zone log (`hider_log.md`), public and secret standing orders, referee feedback (`inbox.md`), the post-game reflection and two helper scripts (`cells.py`, `route.py`; their OSM data is not included) |
| `teams/red/` | RED's notes and post-game reflection |
| `teams/*/map.md` | the map for this game as given to both teams (excluded countries and regions, entry conditions) |
| `referee/` | all rulings (setup map G2-MAP/G2-ENTRY, house rules, P2-* rulings), the referee state with every validated timeline, the hider "truth" file and the deck action log |

## Notes on the record

- Rules changed during the game at the owner's request and are now part of the kit: photos may be taken in advance,
  and a locked subject is answered like a missing one (from Q4 on); referee notes go through a time-gated inbox; the
  seekers roll their own Fog directions. See the [main README](../../README.md#changes-during-game-2).
- One process slip: before the time-gated inbox existed, BLUE read a referee note 18 minutes early (it said the endgame
  had begun). The referee found no effect: BLUE was already at its final spot under its own standing order and played
  nothing.
- The referee files cite evidence ids (`2026…Z-xxxxxxxx`): raw copies of the fetched data (flight pages, timetables,
  METARs), kept privately and not published. Quotations of card text in the referee files and the deck log were
  paraphrased for this public copy.
- Agent ids, the proxy used for some requests and raw transcripts are not included.
