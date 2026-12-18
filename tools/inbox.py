#!/usr/bin/env python3
"""Time-gated inbox for referee -> team messages.

The referee does not write to a team's inbox.md directly. It queues each message with the game time from which the
team may read it; the GM releases queued messages up to the game time at which it wakes the team. A team can then never
read a message "from the future", because the message is not in its folder until that moment.

Usage:
  inbox.py post TEAM AT [TEXT]     referee: queue a message for TEAM (red|blue), readable from game time AT
                                   (e.g. 2026-12-16T08:00Z). TEXT from the argument, or from stdin if omitted or "-".
  inbox.py release TEAM UNTIL      GM: append every queued message with AT <= UNTIL to run/teams/TEAM/inbox.md, oldest
                                   first. Prints only how many were released and how many stay queued (no content).
  inbox.py release TEAM next       GM, when the team's clock is secret (the hider's turns in the hiding period):
                                   release the earliest queued batch (all messages with the earliest AT). Prints only
                                   counts, never the time.
  inbox.py pending TEAM            GM: how many messages are queued for TEAM and their AT times (no content).

The queue lives in run/referee/inbox_queue.json, which only the referee reads (it may hold hider secrets).
Run `release` with the wake time every time you wake a team, before sending the wake message.
"""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
QUEUE = os.path.join(ROOT, "run", "referee", "inbox_queue.json")
TIME = re.compile(r"^\d{4}-\d\d-\d\dT\d\d:\d\dZ$")


def load():
    return json.load(open(QUEUE, encoding="utf-8")) if os.path.exists(QUEUE) else []


def save(q):
    os.makedirs(os.path.dirname(QUEUE), exist_ok=True)
    tmp = QUEUE + ".tmp"
    json.dump(q, open(tmp, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    os.replace(tmp, QUEUE)


def check(team, t):
    if team not in ("red", "blue"):
        sys.exit("TEAM must be red or blue")
    if not TIME.match(t):
        sys.exit(f"time must look like 2026-12-16T08:00Z, got {t!r}")


def main():
    if len(sys.argv) < 3 or sys.argv[1] not in ("post", "release", "pending"):
        sys.exit(__doc__)
    cmd, team = sys.argv[1], sys.argv[2]
    if cmd == "pending":
        check(team, "2000-01-01T00:00Z")
        ats = sorted(m["at"] for m in load() if m["team"] == team)
        print(f"{len(ats)} queued for {team}" + (": " + ", ".join(ats) if ats else ""))
        return
    if len(sys.argv) < 4:
        sys.exit(__doc__)
    t = sys.argv[3]
    q = load()
    hide_time = False
    if cmd == "release" and t == "next":
        ats = sorted(m["at"] for m in q if m["team"] == team)
        if not ats:
            print(f"released 0 message(s) to {team}; 0 still queued")
            return
        t, hide_time = ats[0], True
    check(team, t)
    if cmd == "post":
        text = sys.argv[4] if len(sys.argv) > 4 and sys.argv[4] != "-" else sys.stdin.read()
        if not text.strip():
            sys.exit("empty message")
        q.append({"team": team, "at": t, "text": text.strip()})
        save(q)
        print(f"queued for {team}, readable from {t}")
        return
    # release
    out = sorted((m for m in q if m["team"] == team and m["at"] <= t), key=lambda m: m["at"])
    keep = [m for m in q if not (m["team"] == team and m["at"] <= t)]
    if out:
        path = os.path.join(ROOT, "run", "teams", team, "inbox.md")
        with open(path, "a", encoding="utf-8") as f:
            for m in out:
                f.write(f"\n## Referee, readable from {m['at']}\n{m['text']}\n")
    save(keep)
    left = sum(1 for m in keep if m["team"] == team)
    print(f"released {len(out)} message(s) to {team}" + ("" if hide_time else f" up to {t}") + f"; {left} still queued")


if __name__ == "__main__":
    main()
