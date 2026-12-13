#!/usr/bin/env python3
"""Check a secret file's format WITHOUT printing its content. Usage: check_format.py hiding_plan FILE"""
import re, sys
kind, path = sys.argv[1], sys.argv[2]
try:
    s = open(path, encoding="utf-8").read()
except OSError as e:
    sys.exit(f"MISSING: {e.strerror}")
req = {"hiding_plan": ["=== HIDING PLAN ===", "ITINERARY:", "ZONE STATION:", "SERVICE CHECK:", "ARRIVAL AT ZONE:", "SPOT:", "FALLBACKS:"]}[kind]
missing = [r for r in req if r not in s]
times = len(re.findall(r"\d{4}-\d\d-\d\dT\d\d:\d\dZ", s))
print(("FORMAT OK" if not missing else "FORMAT INCOMPLETE, missing: " + ", ".join(missing)) + f" | {len(s.splitlines())} lines, {times} UTC timestamps")
