#!/usr/bin/env python3
"""Hider deck engine. The HIDER runs it to draw/keep/play; the REFEREE audits it (log) and rolls dice.
Nobody may read the state file directly (it contains the deck order).

State lives in run/referee/deck_<round>.json. Cards come from rules/generated/cards.json (built by tools/import_rules.py),
plus rules/cards_extra.json if present (house additions in our own words, same fields):
  [{"id": "TB-RED-1", "name": "...", "type": "time_bonus|powerup|curse|time_trap|pct_bonus|...", "count": 3, "text": "...", ...}, ...]

Usage:
  hider_deck.py ROUND init [SEED]          build + shuffle the hider deck for a round
  hider_deck.py ROUND draw N REASON        draw N cards into the pending tray, REASON e.g. Q3-matching (logged; audited by referee)
  hider_deck.py ROUND keep ID [ID...]      keep these pending cards in hand, discard the rest of the tray
  hider_deck.py ROUND gain ID [ID...]      move pending cards to hand without discarding the rest
  hider_deck.py ROUND discard ID [ID...]   discard cards from hand (or tray)
  hider_deck.py ROUND play ID              play a card from hand (moves to played pile)
  hider_deck.py ROUND hand                 show hand, tray, hand limit, deck size
  hider_deck.py ROUND limit N              set max hand size
  hider_deck.py ROUND roll SIDES [N]       roll N dice (logged)
  hider_deck.py ROUND note TEXT            add a note to the log (e.g. curse cast, cost paid)
  hider_deck.py ROUND log                  show the action log (referee audit)
"""
import json, os, random, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
os.makedirs(os.path.join(ROOT, "run", "referee"), exist_ok=True)


def path(rnd):
    return os.path.join(ROOT, "run", "referee", f"deck_{rnd}.json")


def load(rnd):
    return json.load(open(path(rnd)))


def save(rnd, st):
    json.dump(st, open(path(rnd), "w"), indent=1, ensure_ascii=False)


def show(c):
    extra = f" — {c['text']}" if c.get("text") else ""
    cost = f" [cost: {c['cost']}]" if c.get("cost") else ""
    return f"{c['iid']}: {c['name']} ({c['type']}){cost}{extra}"


def main():
    rnd, cmd, args = sys.argv[1], sys.argv[2], sys.argv[3:]
    if cmd == "init":
        seed = int(args[0]) if args else int.from_bytes(os.urandom(6), "big")
        cards = json.load(open(os.path.join(ROOT, "rules", "generated", "cards.json")))
        extra = os.path.join(ROOT, "rules", "cards_extra.json")  # house additions, e.g. the known Expert Mode cards
        if os.path.exists(extra):
            cards += json.load(open(extra))
        deck = []
        for c in cards:
            for k in range(int(c.get("count", 1))):
                deck.append(dict(c, iid=f"{c['id']}#{k + 1}"))
        rng = random.Random(seed)
        rng.shuffle(deck)
        st = {"seed": seed, "deck": deck, "tray": [], "hand": [], "discard": [], "played": [], "limit": 6, "log": [], "rng_state": None}
        st["log"].append(f"init seed={seed} size={len(deck)}")
        save(rnd, st)
        print(f"round {rnd}: deck of {len(deck)} cards shuffled (seed {seed})")
        return
    st = load(rnd)
    rng = random.Random(st["seed"] + len(st["log"]))
    def take(src, iid):
        for i, c in enumerate(st[src]):
            if c["iid"] == iid:
                return st[src].pop(i)
        raise SystemExit(f"{iid} not in {src}")
    if cmd == "draw":
        n = int(args[0])
        reason = " ".join(args[1:]) or "UNSPECIFIED"
        if len(st["deck"]) < n:
            rng.shuffle(st["discard"])
            st["deck"].extend(st["discard"])
            st["discard"] = []
            st["log"].append("reshuffled discard into deck")
        drawn = [st["deck"].pop(0) for _ in range(min(n, len(st["deck"])))]
        st["tray"].extend(drawn)
        st["log"].append(f"draw[{reason}] " + ",".join(c["iid"] for c in drawn))
        for c in drawn:
            print("DRAWN", show(c))
    elif cmd in ("keep", "gain"):
        for iid in args:
            st["hand"].append(take("tray", iid))
        if cmd == "keep":
            st["discard"].extend(st["tray"])
            st["tray"] = []
        st["log"].append(f"{cmd} " + ",".join(args))
    elif cmd == "discard":
        for iid in args:
            src = "hand" if any(c["iid"] == iid for c in st["hand"]) else "tray"
            st["discard"].append(take(src, iid))
        st["log"].append("discard " + ",".join(args))
    elif cmd == "play":
        st["played"].append(take("hand", args[0]))
        st["log"].append("play " + args[0])
    elif cmd == "limit":
        st["limit"] = int(args[0])
        st["log"].append("limit " + args[0])
    elif cmd == "roll":
        sides, n = int(args[0]), int(args[1]) if len(args) > 1 else 1
        r = [random.SystemRandom().randint(1, sides) for _ in range(n)]
        st["log"].append(f"roll d{sides}x{n} -> {r}")
        print("ROLL", r)
    elif cmd == "note":
        st["log"].append("note " + " ".join(args))
    elif cmd == "log":
        print("\n".join(st["log"]))
    save(rnd, st)
    if cmd in ("hand", "keep", "gain", "discard", "play", "limit", "draw"):
        print(f"HAND ({len(st['hand'])}/{st['limit']}):")
        for c in st["hand"]:
            print("  " + show(c))
        if st["tray"]:
            print("TRAY (pending choice):")
            for c in st["tray"]:
                print("  " + show(c))
        print(f"deck {len(st['deck'])} | discard {len(st['discard'])} | played {len(st['played'])}")
        if len(st["hand"]) > st["limit"]:
            print(f"!! hand over limit by {len(st['hand']) - st['limit']} — hider must discard")


if __name__ == "__main__":
    main()
