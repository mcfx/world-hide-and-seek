#!/usr/bin/env python3
"""Check a secret file's format WITHOUT printing its content.
Usage: check_format.py hiding_plan FILE | check_format.py hider_turn FILE (hiding_moves.md: checks the last turn)"""
import re, sys
kind, path = sys.argv[1], sys.argv[2]
try:
    s = open(path, encoding="utf-8").read()
except OSError as e:
    sys.exit(f"MISSING: {e.strerror}")
if kind == "hider_turn":
    turns = re.split(r"(?m)^=== HIDER TURN ", s)
    if len(turns) < 2:
        sys.exit("FORMAT INCOMPLETE: no '=== HIDER TURN' block")
    last = turns[-1]
    missing = [r for r in ("ACTIONS:", "WAKE:") if r not in last]
    print(("FORMAT OK" if not missing else "FORMAT INCOMPLETE, missing in last turn: " + ", ".join(missing))
          + f" | {len(turns) - 1} turn(s)")
    sys.exit(0)
req = {"hiding_plan": ["=== HIDING PLAN ===", "ITINERARY:", "ZONE STATION:", "SERVICE CHECK:", "ARRIVAL AT ZONE:", "SPOT:", "FALLBACKS:"]}[kind]
missing = [r for r in req if r not in s]
times = len(re.findall(r"\d{4}-\d\d-\d\dT\d\d:\d\dZ", s))
print(("FORMAT OK" if not missing else "FORMAT INCOMPLETE, missing: " + ", ".join(missing)) + f" | {len(s.splitlines())} lines, {times} UTC timestamps")
