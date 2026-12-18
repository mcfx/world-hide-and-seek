#!/usr/bin/env python3
"""Rebuild ../recap.html from template.html and the maps (runs maps.py first; fetch_osm.py must have run once)."""
import json, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
subprocess.run([sys.executable, os.path.join(HERE, "maps.py")], check=True)
maps = json.load(open(os.path.join(HERE, "maps.json"), encoding="utf-8"))
page = open(os.path.join(HERE, "template.html"), encoding="utf-8").read()
for key, slot in (("world", "{{WORLD}}"), ("europe", "{{EUROPE}}"), ("lisbon", "{{LISBON}}")):
    page = page.replace(slot, maps[key].replace(' xmlns="http://www.w3.org/2000/svg"', ""))
assert "{{" not in page
open(os.path.join(HERE, "..", "recap.html"), "w", encoding="utf-8").write(page)
print(f"wrote recap.html ({len(page.encode('utf-8')):,} bytes)")
