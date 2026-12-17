# Game 1 — December 2026: 100 hours on Anafi

One round: **Team RED hid, Team BLUE sought.** Start: London St Pancras International, Wednesday 2026-12-09
09:00 UTC. Both teams held Singapore passports. The simulation itself ran on 13 December 2026 (real time), so most
transport events are real ones; the final game day was ruled from timetables and forecasts.

**Result:** BLUE found RED at 2026-12-14 13:33 UTC on public steps below the Kastro in Chora, Anafi (Greece).
RED's score: 6,033 min hidden + 550 min of time bonuses + 301.65 (5% bonus) + 301.65 (Duplicate copying the 5%) =
**7,186.3 min (119 h 46 min)**.

Start with the [recap page](recap.html) (Chinese, with maps). The spectator log, [log.zh-CN.md](log.zh-CN.md), is
also in Chinese; everything the agents wrote is in English.

## What happened, briefly

- **Hiding (9–10 Dec):** Thameslink to Gatwick, Sky Express to Athens, an ATR to Santorini, a 10.6 km night walk to
  Athinios port, and the Thursday 09:30 Maistros ferry to Anafi, berthing at 08:59 UTC — one minute before the
  hiding period ended. RED chose Anafi because it has no airport and no sailings from Friday to Sunday in winter.
- **Seeking from London (10 Dec):** bearing thermometers, weather comparisons, an 8,450 km radar, then two photos.
  "Midday" light in the first photo pointed to longitude 25–35° E, the chapel to a Greek island.
- **Narrowing (10–11 Dec):** a real flight delay sent BLUE via Munich to Athens; radars and a regional-unit match
  from Santorini pinned Anafi by Friday 06:40 UTC, under 22 hours into the round.
- **Waiting (11–14 Dec):** no boat until Sunday night; that Blue Star sailing was cancelled for a real gale, so BLUE
  took Monday's Maistros instead.
- **Endgame (14 Dec):** five questions in 90 minutes (half-mile and quarter-mile radars, a stepped-lane photo,
  distance to the airport, distance to the museum), then the find.

## Run statistics

| | |
|---|---|
| Model | Claude Opus 5.5 at xhigh effort, in Claude Code |
| Usage | about 5% of a Claude Ultra subscription's weekly usage limit for the whole game (setup, play and recap) |
| Wall-clock time | session 14:54–19:01 UTC on 13 Dec 2026; the round itself (team agents launched → hider found) 15:32–18:48 UTC, about 3 h 15 min for five days of game time |
| Agents | game master; Team RED, Team BLUE and the referee; one rules-research agent; four research sub-agents RED spawned while planning |
| Context at the end | Team BLUE about 700k tokens, referee about 530k, Team RED about 390k |

## Files

| Path | What it is |
|---|---|
| `recap.html`, `recap/` | the recap page and the scripts to rebuild it (`python recap/build.py`; needs `tools/fetch_data.py` first) |
| `log.zh-CN.md` | the game master's spectator log (Chinese) |
| `questions.md` | all 18 questions with answers, rewards and the seekers' intent |
| `gm_state.md`, `round_order.txt` | the game master's working state and the opening die roll |
| `teams/red/` | the hiding plan, RED's strategy notes, its in-zone log (`hider_log.md`) and referee feedback (`inbox.md`) |
| `teams/blue/` | BLUE's notes, its post-game reflection and the scripts it wrote (weather grids, candidate tracker, endgame planner) |
| `referee/` | all rulings, the hiding-plan validation, the hider "truth" file, the deck action log and the post-game reality check |

## Notes on the record

- The rules used in this game were the versions before the [changes since game 1](../../README.md#changes-since-game-1);
  in particular there was no service-frequency requirement and photos were not yet required to be pixel-objective.
- RED's post-game reflection could not be produced (two attempts stopped on model safety false positives); its
  notes and logs above record its reasoning.
- Events after real-world 13 Dec 18:00 UTC (the Monday ferry, revised Blue Star times, the light in the last photo)
  were ruled from timetables and forecasts. They were checked against AIS, operator notices, METARs and satellite
  radiation on 17 Dec 2026 ([referee/postgame_reality_check.md](referee/postgame_reality_check.md)): all held in
  direction. The Monday boat really ran about 9 minutes early, so the real-world endgame would have started earlier and
  RED would have scored about 10 minutes less; the last photo's light was clearer than the forecast said. Results
  stand, as the future-events rule says.
- Agent ids, the proxy used for some requests and raw transcripts are not included.
