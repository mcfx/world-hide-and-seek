#!/usr/bin/env python3
"""Build the local rules bundle in rules/generated/ from public fan sources.

This repository does not contain the official card or rulebook text (it is copyrighted by Wendover Productions).
This script downloads it at pinned versions from fan-maintained sources onto your own machine, converts it to the
format the simulation uses, and checks it for completeness. Everything it writes goes to rules/generated/, which is
git-ignored: do not commit or redistribute it.

Usage:
  tools/import_rules.py                 download, verify and build everything
  tools/import_rules.py --offline       rebuild from the files already in rules/generated/upstream/
  tools/import_rules.py --allow-changed accept upstream files whose hash differs from the pinned one

Outputs (rules/generated/):
  cards.json             the hider deck (base game + Expansion Pack Vol. 1) for tools/hider_deck.py
  questions.json         the investigation book (standard + Expert Mode question lists)
  rulebook/*.md          the rulebook as transcribed on the fan docs site, one file per page
  expansion1_clarifications.txt   the official Expansion Pack Vol. 1 reference rules (from the official PDF)
  MANIFEST.json          what was fetched, from where, and what is missing

Exit status is non-zero if the deck could not be built. If something is missing, see AGENTS.md: an agent can fill
the gap by searching the web.
"""
import argparse, hashlib, html, io, json, os, re, sys, time, tomllib
from datetime import datetime, timezone

import requests

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GEN = os.path.join(ROOT, "rules", "generated")
UP = os.path.join(GEN, "upstream")
UA = {"User-Agent": "jetlag-world-sim/rules-import (+https://github.com/)"}

# Pinned upstream files: (repo, commit, path, sha256). Licences apply to each repo's own work only; the card and
# rulebook wording belongs to Wendover Productions.
SOURCES = {
    "monolu_cards": ("monolu/jetlag-stockholm", "493c140ac741088c0663704c193319f264afbc5b", "cards/cards.json",
                     "524ffd654f396b705faae5e5796bbd1262a9a8bae3e4644a42953d83d99802e6"),
    "monolu_questions": ("monolu/jetlag-stockholm", "493c140ac741088c0663704c193319f264afbc5b", "cards/questions.json",
                         "09803f60afca52afb9192dcec67af7bdb1ee34144d392c90d268480451ab4f18"),
    "patokyo_cards": ("Patokyo/jetlagtools-hiderdeck", "5b29aeaf538b920adfecc0a64382b97cdc47c787", "data/cards.json",
                      "5db57d29baad57c540be38125395aad7e09810ca9da94ab718090f8732d31c9e"),
    "butlerx_modes": ("butlerx/jetlag", "881956d8369d29412753ae4fde5bf130ce22693b", "game_modes.toml",
                      "7afd9753ce9c89e760c034107ecf2348eb2ab9461a53a0e174243026449fb892"),
}
DOC_HOSTS = ["https://jet-lag-web.pages.dev", "https://jet-lag.pages.dev"]
DOC_PATHS = [
    "/docs/quick_start_guide/", "/docs/quick_start_guide/creating_teams", "/docs/quick_start_guide/choosing_game_size",
    "/docs/quick_start_guide/setting_your_map", "/docs/quick_start_guide/round_start", "/docs/quick_start_guide/hiding_zones",
    "/docs/quick_start_guide/asking_questions", "/docs/quick_start_guide/the_hider_deck",
    "/docs/quick_start_guide/the_end_game", "/docs/quick_start_guide/rotating_rounds",
    "/docs/setting_up_your_map/", "/docs/setting_up_your_map/choosing_a_transit_system",
    "/docs/setting_up_your_map/setting_map_borders", "/docs/setting_up_your_map/considering_rest_periods",
    "/docs/setting_up_your_map/ending_your_game",
    "/docs/hiding/", "/docs/hiding/hiding_zones", "/docs/hiding/hiding_spots", "/docs/hiding/the_hider_deck/",
    "/docs/hiding/the_hider_deck/time_bonuses", "/docs/hiding/the_hider_deck/powerups",
    "/docs/hiding/the_hider_deck/curses", "/docs/hiding/the_hider_deck/customizing_your_deck",
    "/docs/seeking/", "/docs/seeking/a_note_about_mapping_apps", "/docs/seeking/matching_questions",
    "/docs/seeking/measuring_questions", "/docs/seeking/thermometer_questions", "/docs/seeking/radar_questions",
    "/docs/seeking/tentacle_questions", "/docs/seeking/photo_questions",
    "/docs/experimental_game_designs/", "/docs/experimental_game_designs/global_hide_and_seek",
    "/docs/experimental_game_designs/playing_with_cars_or_on_foot",
    "/docs/experimental_game_designs/playing_with_two_teams_of_seekers", "/docs/general_tips",
    "/investigation/matching", "/investigation/measuring", "/investigation/thermometer", "/investigation/radar",
    "/investigation/tentacles", "/investigation/photos",
]
OFFICIAL_PDF = "https://rules.jetlagthegame.com/expansion/JLTG-Home-Game-Expansion-1-Rules.pdf"

# Expected printed composition: base deck 100 cards, Expansion Pack Vol. 1 adds 80.
EXPECTED = {"base": 100, "expansion-1": 80}


def log(msg):
    print(msg, file=sys.stderr)


def get(url, binary=False):
    for attempt in range(3):
        try:
            r = requests.get(url, headers=UA, timeout=60)
            r.raise_for_status()
            return r.content if binary else r.text
        except requests.RequestException as e:
            last = e
            time.sleep(2 * (attempt + 1))
    raise last


def fetch_sources(offline, allow_changed, manifest):
    os.makedirs(UP, exist_ok=True)
    files = {}
    for key, (repo, sha, path, digest) in SOURCES.items():
        local = os.path.join(UP, f"{key}{os.path.splitext(path)[1]}")
        url = f"https://raw.githubusercontent.com/{repo}/{sha}/{path}"
        entry = {"repo": repo, "commit": sha, "path": path, "url": url}
        try:
            if not offline:
                data = get(url, binary=True)
                open(local, "wb").write(data)
            data = open(local, "rb").read()
            got = hashlib.sha256(data).hexdigest()
            entry["sha256"] = got
            if got != digest:
                entry["warning"] = "hash differs from the pinned value"
                if not allow_changed:
                    raise RuntimeError(f"{key}: hash mismatch (use --allow-changed to accept)")
            files[key] = local
            entry["ok"] = True
            log(f"ok   {key}  {repo}@{sha[:8]}/{path}")
        except Exception as e:
            entry["ok"] = False
            entry["error"] = str(e)
            log(f"FAIL {key}: {e}")
        manifest["sources"][key] = entry
    return files


def build_cards(files, manifest):
    if "monolu_cards" not in files:
        manifest["missing"].append("cards.json: primary source monolu_cards unavailable")
        return None
    src = json.load(open(files["monolu_cards"], encoding="utf-8"))
    cards = []
    for c in src["cards"]:
        t = c["type"]
        out = {"id": c["id"], "name": c["name"], "count": int(c["copies"]), "set": c["set"]}
        if t == "time_bonus" and "percent" in c:
            out |= {"type": "pct_bonus", "pct": c["percent"],
                    "text": f"Worth {c['percent']}% of your raw hiding time at the end of the round (not compounded with other bonuses)."}
        elif t == "time_bonus":
            large = c["minutes"]["large"]
            out |= {"type": "time_bonus", "minutes": c["minutes"], "minutes_global": large * 5,
                    "text": f"Time bonus: {c['minutes']['small']}/{c['minutes']['medium']}/{large} min (S/M/L); "
                            f"global game = {large * 5} min. Scores only if in hand at the end of the round."}
        else:
            out |= {"type": t, "text": c.get("text", "")}
            if c.get("casting_cost"):
                out["cost"] = c["casting_cost"]
            if c.get("notes"):
                out["notes"] = c["notes"]
            if c.get("sizes"):
                out["sizes"] = c["sizes"]
        cards.append(out)
    by_set = {}
    for c in cards:
        by_set[c["set"]] = by_set.get(c["set"], 0) + c["count"]
    manifest["deck"] = {"distinct": len(cards), "copies_by_set": by_set}
    for s, n in EXPECTED.items():
        if by_set.get(s) != n:
            manifest["missing"].append(f"cards.json: set {s} has {by_set.get(s)} cards, expected {n}")
    # cross-check base curses against the second transcription
    if "patokyo_cards" in files:
        p = json.load(open(files["patokyo_cards"], encoding="utf-8"))
        norm = lambda s: re.sub(r"[^a-z0-9]", "", (s or "").lower())
        pc = {norm(x.get("title")): x for x in p["cards"] if x.get("kind") == "curse"}
        diffs = []
        for c in cards:
            if c["type"] == "curse" and c["set"] == "base":
                q = pc.get(norm(c["name"]))
                if not q:
                    diffs.append(f"{c['name']}: not in second source")
                elif norm(q.get("effect"))[:60] != norm(c["text"])[:60]:
                    diffs.append(f"{c['name']}: wording differs")
        manifest["cross_check_base_curses"] = diffs or "all 24 base curses agree"
    path = os.path.join(GEN, "cards.json")
    json.dump(cards, open(path, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    log(f"wrote {path}: {len(cards)} distinct cards, copies by set {by_set}")
    return cards


def build_questions(files, manifest):
    out = {"standard": None, "expert": None, "notes": []}
    if "monolu_questions" in files:
        q = json.load(open(files["monolu_questions"], encoding="utf-8"))
        for cat in q["categories"]:
            if cat["id"] == "measuring":
                before = len(cat["questions"])
                cat["questions"] = [x for x in cat["questions"] if "4th-admin" not in x["id"]]
                if len(cat["questions"]) != before:
                    out["notes"].append("Dropped a 21st Measuring entry (4th admin division): it is a spreadsheet "
                                        "error; the printed book has 20 Measuring questions (80 in total).")
                cat["count"] = len(cat["questions"])
        out["standard"] = q["categories"]
    else:
        manifest["missing"].append("questions.json: standard investigation book unavailable")
    if "butlerx_modes" in files:
        t = tomllib.load(open(files["butlerx_modes"], "rb"))
        modes = []
        for m in t["game_modes"]:
            modes.append({"category": m["title"], "expert": bool(m.get("expert")),
                          "groups": [{"title": c["title"], "questions": [f.get("label") or f.get("id") for f in c.get("fields", [])],
                                      **{k: v for k, v in c.items() if k not in ("title", "fields")}}
                                     for c in m["categories"]]})
        out["expert"] = [m for m in modes if m["expert"]]
        out["standard_alt"] = [m for m in modes if not m["expert"]]
        out["notes"].append("Expert Mode question lists come from a single fan app (butlerx/jetlag) and are unverified.")
    else:
        manifest["missing"].append("questions.json: Expert Mode question lists unavailable")
    path = os.path.join(GEN, "questions.json")
    json.dump(out, open(path, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    log(f"wrote {path}")


def html_to_md(page):
    m = re.search(r"<article[^>]*>(.*?)</article>", page, re.S) or re.search(r"<main[^>]*>(.*?)</main>", page, re.S)
    s = m.group(1) if m else page
    s = re.sub(r"<(script|style|nav|footer|svg)[^>]*>.*?</\1>", " ", s, flags=re.S)
    for n in range(1, 7):
        s = re.sub(rf"<h{n}[^>]*>(.*?)</h{n}>", lambda x, n=n: "\n\n" + "#" * n + " " + x.group(1) + "\n\n", s, flags=re.S)
    s = re.sub(r"<li[^>]*>", "\n- ", s)
    s = re.sub(r"<(p|div|tr|br|table|ul|ol)[^>]*>", "\n", s)
    s = re.sub(r"<(td|th)[^>]*>", " | ", s)
    s = re.sub(r"<img[^>]*alt=\"([^\"]*)\"[^>]*>", r"[image: \1]", s)
    s = re.sub(r"<[^>]+>", "", s)
    s = html.unescape(s)
    s = re.sub(r"[ \t]+", " ", s)
    s = re.sub(r"\n\s*\n\s*\n+", "\n\n", s)
    return s.strip() + "\n"


def build_rulebook(offline, manifest):
    d = os.path.join(GEN, "rulebook")
    os.makedirs(d, exist_ok=True)
    got, failed = [], []
    for p in DOC_PATHS:
        name = p.strip("/").replace("/", "__") or "index"
        local = os.path.join(d, name + ".md")
        if offline:
            (got if os.path.exists(local) else failed).append(p)
            continue
        for host in DOC_HOSTS:
            try:
                md = html_to_md(get(host + p))
                if len(md) < 200:
                    raise RuntimeError("page too short")
                open(local, "w", encoding="utf-8").write(f"<!-- source: {host}{p} (fan transcription of the official rulebook) -->\n\n{md}")
                got.append(p)
                break
            except Exception:
                continue
        else:
            failed.append(p)
    manifest["rulebook"] = {"pages": len(got), "failed": failed}
    if failed:
        manifest["missing"].append(f"rulebook: {len(failed)} pages could not be fetched")
    log(f"rulebook: {len(got)} pages, {len(failed)} failed")


def build_clarifications(offline, manifest):
    path = os.path.join(GEN, "expansion1_clarifications.txt")
    if offline and os.path.exists(path):
        return
    try:
        from pypdf import PdfReader
        pdf = get(OFFICIAL_PDF, binary=True)
        text = "\n\n".join((pg.extract_text() or "") for pg in PdfReader(io.BytesIO(pdf)).pages)
        open(path, "w", encoding="utf-8").write(f"Source: {OFFICIAL_PDF}\n\n{text}")
        manifest["clarifications"] = {"ok": True, "url": OFFICIAL_PDF}
        log(f"wrote {path}")
    except Exception as e:
        manifest["clarifications"] = {"ok": False, "error": str(e)}
        manifest["missing"].append("expansion1_clarifications.txt: official PDF unavailable")
        log(f"FAIL clarifications: {e}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--offline", action="store_true")
    ap.add_argument("--allow-changed", action="store_true")
    a = ap.parse_args()
    os.makedirs(GEN, exist_ok=True)
    manifest = {"built_at": datetime.now(timezone.utc).isoformat(timespec="seconds"), "sources": {}, "missing": [],
                "notice": "Card and rulebook text (c) Wendover Productions LLC. Local use only; do not commit or redistribute."}
    files = fetch_sources(a.offline, a.allow_changed, manifest)
    cards = build_cards(files, manifest)
    build_questions(files, manifest)
    build_rulebook(a.offline, manifest)
    build_clarifications(a.offline, manifest)
    json.dump(manifest, open(os.path.join(GEN, "MANIFEST.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    if manifest["missing"]:
        log("\nMISSING / INCOMPLETE:\n  - " + "\n  - ".join(manifest["missing"]))
        log("See AGENTS.md ('If the rules import is incomplete') for how to fill the gaps.")
    else:
        log("\nRules bundle complete.")
    sys.exit(0 if cards else 1)


if __name__ == "__main__":
    main()
