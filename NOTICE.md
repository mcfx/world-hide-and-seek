# Notices

## Trademarks and affiliation

"Jet Lag: The Game" and "Hide + Seek" are trademarks of Wendover Productions LLC. This is an unofficial fan
project, not affiliated with, endorsed by or sponsored by Wendover Productions LLC, Jet Lag: The Game or Nebula. The
names are used only to describe what the project simulates.

## Official game text (not included)

The home game's rulebook, investigation book and card text are © Wendover Productions LLC and are **not**
distributed in this repository. `tools/import_rules.py` downloads them for local use from:

| Source | Used for | Licence of the source's own work |
|---|---|---|
| [monolu/jetlag-stockholm](https://github.com/monolu/jetlag-stockholm) `cards/cards.json`, `cards/questions.json` | hider deck, standard question book | none stated |
| [Patokyo/jetlagtools-hiderdeck](https://github.com/Patokyo/jetlagtools-hiderdeck) `data/cards.json` | cross-check of base-game cards | GPL-3.0 |
| [butlerx/jetlag](https://github.com/butlerx/jetlag) `game_modes.toml` | Expert Mode question lists | MIT |
| [jet-lag-web.pages.dev](https://jet-lag-web.pages.dev) / [jet-lag.pages.dev](https://jet-lag.pages.dev) | rulebook pages | fan site |
| [rules.jetlagthegame.com](https://rules.jetlagthegame.com/expansion/) | Expansion Pack Vol. 1 reference rules (official) | © Wendover Productions |

These licences cover only each project's own code and formatting, not the game's wording. The card data in
monolu/jetlag-stockholm derives from the community spreadsheet by u/Jim777PS3, adapted for the expansion by @d_ph.

## Data

- **OpenStreetMap** — © OpenStreetMap contributors, Open Database License 1.0
  (https://www.openstreetmap.org/copyright). Used live through Nominatim and Overpass by `tools/geo.py`. The extracts
  in `games/2026-12-game1/recap/osm/` and the maps drawn from them in the game-1 recap remain under the ODbL.
- **Natural Earth** — public domain (https://www.naturalearthdata.com). Downloaded by `tools/fetch_data.py`.
- **OurAirports** — public domain (https://ourairports.com/data/). Downloaded by `tools/fetch_data.py`.
- **Open-Meteo** — weather and air-quality data, CC BY 4.0 (https://open-meteo.com). Used live by `tools/geo.py`.
- **FlightRadar24, FlightAware, gtp.gr and operators' timetables** — `tools/flights.py` reads public pages of
  FlightRadar24 and FlightAware. Their terms of service restrict automated access; check them, keep request volumes
  low, or replace these functions with a licensed API. The game records cite flight and ferry times as observed
  facts.

## Game records

The notes, logs, rulings and reflections in `games/` were written by AI agents (Claude, by Anthropic) during the
simulation and lightly curated. They mention card names and paraphrase effects but contain no official card text.
They are released under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).
