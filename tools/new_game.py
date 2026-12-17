#!/usr/bin/env python3
"""Create the working folders for a new game under run/ (git-ignored).

Usage: tools/new_game.py [--force]

run/
  game/      GM files: log.md (spectator log), questions.md, state.md (the GM's memory)
  gm/        GM-only scratch
  referee/   referee files: rulings.md, r<N>_state.md, r<N>_hider_truth.md, deck_<N>.json, weather_draws.json
  referee/evidence/   raw copies of fetched data (tools/evidence.py): secret during a round, private for good
  teams/red/, teams/blue/   each team's private folder (notes.md, hiding_plan.md, hider_log.md, inbox.md, orders*.md)

Referee rulings carry over between games only if you copy them in on purpose (e.g. from games/*/referee/rulings.md).
"""
import os, shutil, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RUN = os.path.join(ROOT, "run")

FILES = {
    "game/log.md": "# Spectator log\n\n",
    "game/questions.md": "# Question log\n| # | asked UTC | category | question | seekers at | answer | reward | notes |\n|---|---|---|---|---|---|---|---|\n",
    "game/state.md": "# GM state\n- clock: -\n- outstanding question: none\n- active curses: none\n- agents: (ids)\n",
    "referee/rulings.md": "# Referee rulings (precedents, binding)\n\n",
    "teams/red/notes.md": "# Team RED notes (private)\n",
    "teams/blue/notes.md": "# Team BLUE notes (private)\n",
}


def main():
    if os.path.exists(RUN) and "--force" not in sys.argv:
        sys.exit(f"{RUN} already exists. Archive it (e.g. move it to games/<name>/) or pass --force to wipe it.")
    shutil.rmtree(RUN, ignore_errors=True)
    for rel, body in FILES.items():
        path = os.path.join(RUN, rel)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        open(path, "w", encoding="utf-8").write(body)
    os.makedirs(os.path.join(RUN, "gm"), exist_ok=True)
    os.makedirs(os.path.join(RUN, "referee", "evidence"), exist_ok=True)
    if not os.path.exists(os.path.join(ROOT, "rules", "generated", "cards.json")):
        print("warning: rules/generated/cards.json is missing; run tools/import_rules.py first")
    print(f"created {RUN}. Next: shuffle the round-1 deck with tools/hider_deck.py 1 init")


if __name__ == "__main__":
    main()
