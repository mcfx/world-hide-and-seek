#!/usr/bin/env python3
"""Download the open geographic datasets the tools need into data/ (git-ignored).

  - OurAirports airports/countries/regions (public domain)            -> data/airports.csv etc.
  - Natural Earth 1:10m coastline, countries, states/provinces, land  -> data/ne_10m_*.geojson (public domain)

Usage: tools/fetch_data.py [--force]
"""
import os, sys
import requests

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
OURAIRPORTS = "https://davidmegginson.github.io/ourairports-data/"
NATURAL_EARTH = "https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/"
FILES = [(OURAIRPORTS + f, f) for f in ("airports.csv", "countries.csv", "regions.csv")] + \
        [(NATURAL_EARTH + f + ".geojson", f + ".geojson") for f in
         ("ne_10m_coastline", "ne_10m_admin_0_countries", "ne_10m_admin_1_states_provinces", "ne_10m_land")]


def main():
    force = "--force" in sys.argv
    os.makedirs(DATA, exist_ok=True)
    for url, name in FILES:
        path = os.path.join(DATA, name)
        if os.path.exists(path) and not force:
            print(f"have {name}")
            continue
        r = requests.get(url, timeout=300)
        r.raise_for_status()
        open(path, "wb").write(r.content)
        print(f"got  {name} ({len(r.content) // 1024} KB)")


if __name__ == "__main__":
    main()
