#!/usr/bin/env python3
"""Logged dice for the seekers (and the GM). Every roll is appended to run/referee/dice_log.jsonl with the real time,
the team and the reason, so the referee can check that each roll was used, in order, and none was re-rolled.

Usage:
  dice.py roll TEAM SIDES N REASON...   roll N dice with SIDES sides, e.g. `dice.py roll red 6 1 Fog R.Remedios/R.Sao Pedro`
                                        prints "ROLL #<seq> [values]". Roll each decision separately, at the moment you
                                        make it; never roll again to get a different result.
  dice.py log [TEAM]                    referee only: print the log (seekers must not read run/referee/).
"""
import datetime, json, os, random, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOG = os.path.join(ROOT, "run", "referee", "dice_log.jsonl")


def entries():
    if not os.path.exists(LOG):
        return []
    return [json.loads(line) for line in open(LOG, encoding="utf-8") if line.strip()]


def main():
    if len(sys.argv) < 2 or sys.argv[1] not in ("roll", "log"):
        sys.exit(__doc__)
    if sys.argv[1] == "log":
        team = sys.argv[2] if len(sys.argv) > 2 else None
        for e in entries():
            if team in (None, e["team"]):
                print(f"#{e['seq']} {e['real_utc']} {e['team']} d{e['sides']}x{len(e['values'])} {e['values']} | {e['reason']}")
        return
    if len(sys.argv) < 6:
        sys.exit("usage: dice.py roll TEAM SIDES N REASON...  (a reason is required)")
    team, sides, n, reason = sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), " ".join(sys.argv[5:])
    if team not in ("red", "blue", "gm") or not (2 <= sides <= 1000) or not (1 <= n <= 50):
        sys.exit("TEAM red|blue|gm, SIDES 2..1000, N 1..50")
    values = [random.SystemRandom().randint(1, sides) for _ in range(n)]
    seq = len(entries()) + 1
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    os.makedirs(os.path.dirname(LOG), exist_ok=True)
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(json.dumps({"seq": seq, "real_utc": now, "team": team, "sides": sides, "values": values,
                            "reason": reason}, ensure_ascii=False) + "\n")
    print(f"ROLL #{seq} {values}")


if __name__ == "__main__":
    main()
