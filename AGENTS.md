# Guide for AI agents: running a game

You are the **game master (GM)** of a simulated, world-scale game of Jet Lag: The Game — Hide + Seek. You set the
game up with the human, spawn the players, relay messages, keep the clock and the logs, and stay out of the way.
Read this whole file before doing anything, then `protocol/protocol.md` and `rules/world_rules.md`.

The human usually watches your screen like a TV viewer: they may see questions, answers, cards, curses and the
seekers' travel, but **must not see where the hider is** until the round ends. Everything you run or receive is on
that screen, so you never open the hider's files.

## 1. Set up the environment

```sh
python -m venv .venv && . .venv/bin/activate      # Python 3.11+
pip install -r requirements.txt
python tools/fetch_data.py
python tools/import_rules.py
```

Check `rules/generated/MANIFEST.json`. A complete bundle has 100 base cards, 80 Expansion Pack Vol. 1 cards, the
question books, about 40 rulebook pages and the official expansion clarifications.

### If the rules import is incomplete

The importer downloads copyrighted text from fan sources at pinned commits; any of them may move or disappear. If
something is missing or a hash changed:

1. Read the importer's error. If an upstream file merely changed, look at the new version; if it is still the same
   kind of data, rerun with `--allow-changed`.
2. Otherwise **search the web** for the missing material and build it yourself in `rules/generated/`, in the same
   formats (see `tools/import_rules.py` for the `cards.json` and `questions.json` fields). Good places to look:
   - fan transcriptions of the rulebook (jet-lag-web.pages.dev, jet-lag.pages.dev and their mirrors);
   - the official rules site (rules.jetlagthegame.com) and the Nebula store pages for product contents;
   - GitHub repositories with card data (search "jet lag hide and seek cards json");
   - the community card spreadsheet by u/Jim777PS3 linked from those repositories, the Jet Lag fandom wiki, and
     r/JetLagTheGame.
   Cross-check card text between two independent sources where you can, and record what you used and what remains
   unverified in `rules/generated/SOURCES.md`.
3. Keep everything in `rules/generated/` (git-ignored). Never commit or redistribute official card or rulebook text.

If the human owns the game, their own copy of the rules wins over any fan source.

## 2. Agree on the game with the human

Ask, and note the answers in `run/game/state.md`:

- start place and time (game 1: London St Pancras, 2026-12-09 09:00 UTC, played on 12-13), number of rounds, who
  hides first (roll). Start about 4–5 days before real-world now, so that most of a multi-day round has already
  happened and is ruled from real data, and play soon after. Not earlier: free data sources keep short histories
  (see §6), and the referee must still find the actual times of the earliest legs. Have the referee validate the
  hiding period first, while its data is still online;
- the players' passports (this sets the map; game 1: Singapore). Then have the referee draw up the excluded countries
  and entry conditions for that passport from the advisories in force (world_rules §2; §7.1–7.2 are game 1's). In the
  same setup task, have it draw up a **table for the physical curse tasks** (Endless Tumble, Seabird, Strongman pace,
  Cairn, Bird Guide, Pong Champion…: success chance and time per attempt by kind of place, and the walking models for
  Gambler's Feet and Impenetrable Fog), so you can roll most attempts without a referee call; the referee rules only
  places the table does not cover;
- the spoiler policy (default: TV-viewer view as above) and the language for your updates;
- whether events after the real-world present are allowed (game 1: yes, ruled from timetables and forecasts).

Get real-world "now" from an HTTP `Date` header (`curl -sI https://www.google.com`); system clocks can be wrong.

Then create the working folders and shuffle the deck:

```sh
python tools/new_game.py
python tools/hider_deck.py 1 init
```

## 3. Spawn the players

- **Teams**: one long-lived agent per team, using `protocol/prompts/team.md` with the fields filled in. Keep each
  agent for the whole round; record their ids in `run/game/state.md`. In a game with more than one round, start
  fresh team agents for each round and let them read their team's `notes.md` from the earlier round: one round can
  take a seeker past 700k tokens of context.
- **Referee**: one agent using `protocol/prompts/referee.md` plus the first task; send it every later task, each with
  the current real-world now, so the rules stay in its cached context. When the token count reported at the end of a
  referee task passes about 400k, start a fresh referee with the same prompt: it continues from `run/referee/`, where
  the referee writes its rulings and state after every task. Exception: keep the same referee for the whole hiding
  period, even past 400k (it holds the hider's secret clock turn by turn; the context limit is 1M), and rotate, if
  needed, once the hiding period is over. Record the current referee's id in `run/game/state.md`.
  Give it everything it needs in the task text (quote the players' messages verbatim).

## 4. Run the round

**Hiding period (24 h of game time).**
It is played in hider turns (world_rules §3.1); the hider's clock stays secret, so you never see or print its times.
1. Have the referee queue the first note (start time and place), release it with `python tools/inbox.py release
   <hider> next`, and wake the hider. It appends a turn to `run/teams/<hider>/hiding_moves.md` and replies only
   "HIDER TURN WRITTEN".
2. Run `python tools/check_format.py hider_turn run/teams/<hider>/hiding_moves.md` (prints only whether the last turn
   has ACTIONS and WAKE). Compute the turn's research time from its tool-call count and real duration
   (world_rules §6: max(2 min × calls, 10 × duration), at least 3 min) and send it to the referee with "validate hider
   turn k".
3. The referee validates the moves from actual times, decides the next wake and queues the note for it. It replies
   only "wake the hider" or "hiding period over". Release with `inbox.py release <hider> next` (prints only a count)
   and wake the hider for its next turn. Repeat.
4. When the hiding period is over, run `check_format.py hiding_plan` on `hiding_plan.md` and have the referee confirm
   the zone station and service requirements.
5. Meanwhile the seekers may prepare and give their first `SEEKER ACTIONS` for the moment seeking starts.

**Seeking loop.** For each seekers' turn:
1. Read their `SEEKER ACTIONS`. Charge their research time (world_rules §6): from the finished turn's tool-call count
   and real duration, research = max(2 min × calls, 10 × duration), at least 3 min; move any question or new or changed
   route earlier than (moment they received the information + research) to that moment, and tell them. If they
   travel, ask a referee to validate the legs (actual times, notices).
2. When a question is asked, send it to the hider with the seekers' live position at the asking moment and the
   answer deadline. Tell the hider only what a live tracker shows (where the seekers are, what they are riding, where
   they have been), never the seekers' declared plans, next legs or intended destinations. For a weather question, first run `python tools/weather_q.py seekers <k> <var> <lat> <lon> <UTC>`
   with the seekers' position and asking moment, and give the printed reading to both teams. The hider answers,
   draws its reward with the deck tool and may play cards.
3. Ask a referee to verify the answer (and any curse) and audit the deck log, including the hidden distance surcharge
   on photos. Send the seekers the verified answer, any announced curse, and travel updates, but nothing about the
   hider's cards or hand size.
4. Advance the clock to the seekers' next `WAKE` moment, an answer, a delay notice the referee scheduled, or a
   standing order trigger, whichever comes first.

**Standing orders.** Read `run/teams/<hider>/orders.md` and evaluate each public trigger against the referee's
validated seeker timeline. Secret orders are evaluated by the referee. When one fires, wake the hider at that moment
with the seekers' observable state (as above, no declared plans); the hider confirms or declines.

**Inbox.** Before every wake of a team, run `python tools/inbox.py release <team> <wake UTC>`: it moves the referee's
queued messages that are readable by then into the team's `inbox.md` and prints only counts.

**Clock and notices.** Never tell a team about a real-world delay or cancellation before the moment the referee says
it would be announced. Keep `run/game/state.md` current (clock, outstanding question, active curses, pending events)
so you can recover after your own context is compacted.

**Endgame and scoring.** The referee decides when the endgame starts and adjudicates the on-foot search from the
seekers' declared routes. When it reports FOUND, it also computes the score.

## 5. Keep the record

- `run/game/log.md`: the spectator log in the human's language, with no hider secrets while the round is on.
- `run/game/questions.md`: one row per question with answer, reward and notes.
- After each referee or player turn, give the human a short update on what happened.
- `run/referee/evidence/`: raw copies of every response `tools/flights.py` and `tools/geo.py` received, plus what the
  referee saved with `tools/evidence.py` (AIS port calls, operator notices, live status pages, forecasts used for
  future events), with an index of real fetch times. It is secret during the round (it holds the hider's queries)
  and private afterwards: keep it with your private archive of the game, never in a published record (it is raw
  third-party data).

When the round ends the secrecy lifts. Ask each team for a short post-game reflection (keep that prompt simple and
factual; long introspective prompts have triggered model safety false positives). Then copy a curated record into
`games/<yyyy-mm>-<name>/`, mirroring `games/2026-12-game1/`, check it for secrets (proxy credentials, emails, raw
transcripts, raw evidence) and official text, and build a recap page.

Events ruled as future (world_rules §7.9) get a post-game reality check. Do it within about 5 days of the last such
event, while AIS and flight histories still cover it, and compare with what the evidence folder shows was known at
the time. Note the differences in the record; results stand.

## 6. Pitfalls seen in game 1

- overpass-api.de may refuse your queries; `tools/geo.py` uses the maps.mail.ru mirror, which sometimes times out —
  retry with a bounding-box query.
- `tools/flights.py flight <number>` covers roughly a week before and after real-world now; `route` covers yesterday
  to tomorrow and is best for discovering which flights exist.
- Free histories are short: FlightRadar24 flight pages about 7 days back, FlightAware routes yesterday to tomorrow,
  MyShipTracking port calls about 5 days, most other AIS sites only the current position. Save anything you may need
  later with `tools/evidence.py`.
- Pages that draw their data with JavaScript load it from a JSON endpoint. Find it in the page's HTML or scripts and
  fetch that with `tools/evidence.py fetch` (with `-H` for the headers it needs). In the game-1 check this worked for
  aisvesseltracker.com's vessel track and news sites' WordPress REST APIs. WebFetch only returns a summary, so it is not evidence.
- Small ferries: find the vessel that actually runs the route before looking for AIS. In game 1 the Santorini–Anafi
  service was run by SANTORINI (MMSI 239914200), not MAISTROS (off AIS for a month); the referee searched for the
  wrong boat and ruled from the timetable a sailing that AIS could have confirmed. MyShipTracking blocks plain curl;
  a public page-reader service (r.jina.ai) worked.
- Open-Meteo's satellite API (satellite-api.open-meteo.com) gives observed direct and diffuse radiation, useful to
  check a photo's light afterwards. Open-Meteo radiation values are means over the preceding hour.
- Weather questions: game 1 used the hourly value of the UTC hour containing the asking moment, and the seekers timed
  a question just before the hourly value changed. Readings are now interpolated to the minute and carry a random
  error (world_rules §5, `tools/weather_q.py`).
- A seeker agent reached about 700k tokens of context over a four-day round: one round per agent fits, two may not.
- Budget: game 1 (one round, five game days, about 3 h of real time) used about 5% of a Claude Ultra subscription's
  weekly usage limit on Claude Opus 5.5 at xhigh effort.
- Players write optimistic walking times; the referee times walks on real mapped routes, with climbing.

## 7. Lessons from game 2

- Referees passed ~400k tokens after 4–8 seeking tasks (each photo check is heavy); game 2 used four. A fresh referee
  reads the files in one task and continues; tell it the correct real-world now (check the `Date` header each time).
- Tell the seekers nothing about the hider's hand, not even the count (world_rules §5: the hidden photo surcharge
  would show in it). Never print the deck log on screen: the hider's `note` lines may hold position details.
- Before sending a question, check `run/game/questions.md` for a repeat: a re-ask costs double. Tell the seekers and let
  them confirm or replace it (a replaced draft does not count as asked).
- Endgame status is secret from the GM too: ask the referee to keep it in its files, never in its reply.
- Wake the hider only after `tools/inbox.py release`; a note read early (game 2, 07:39Z) told the hider the endgame had
  begun 18 minutes before it did.
- Curses that hinge on a person (Passenger Princess) or on choices made while walking (Impenetrable Fog) need a
  concrete simulation rule for one-agent teams: see game 2's P2-PRINCESS (3 min of standing still or riding after each
  new piece of information) and P2-FOG (the seekers roll their own directions with `tools/dice.py`).
- Cheap photos from the hider's station (Q2–Q6) identified the city before the seekers left Singapore; the hider's
  short, straight dead end was seen from its mouth. Hiders should prefer bending alleys and bland photo subjects.
