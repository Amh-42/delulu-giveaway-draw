#!/usr/bin/env python3
"""Check the published result without needing the entrant list.

    python3 verify.py

Confirms two things:

  1. The randomness in commitment.json really is drand round 6422838, by
     fetching it live from the beacon.
  2. The winning keys published in commitment.json really are the smallest in
     the published key lists.

To check that a SPECIFIC person won, you need the entrant list — ask for it.
But to check that whoever won had the smallest key, you do not:

    python3 verify.py --key @yourhandle

prints your key so you can find it in keys/ and confirm you were in the draw
at all. Nobody else can tell which line is yours.
"""
import json
import sys
import urllib.request

import draw as d


def load_keys(path):
    return [ln.strip() for ln in open(path)
            if ln.strip() and not ln.startswith("#")]


def main():
    if len(sys.argv) == 3 and sys.argv[1] == "--key":
        entrant = sys.argv[2]
        print(f"{entrant} -> {d.key(entrant)}")
        print("Find that line in keys/. If it is there, you were in the draw.")
        return

    c = json.load(open("commitment.json"))

    url = c["round_url"]
    live = json.load(urllib.request.urlopen(url, timeout=20))
    ok = live["randomness"] == c["randomness"]
    print(f"drand round {c['round']} matches beacon : {'YES' if ok else 'NO'}")
    if not ok:
        print("  MISMATCH. The published randomness is not what drand says.")
        sys.exit(1)

    for pool, meta in c["pools"].items():
        keys = load_keys(f"keys/{pool}-keys.txt")
        sorted_ok = keys == sorted(keys)
        winners_ok = keys[:meta["winners"]] == meta["winning_keys"]
        print(f"{pool}: {len(keys)} keys, sorted={'YES' if sorted_ok else 'NO'}, "
              f"winning keys are the smallest={'YES' if winners_ok else 'NO'}")
        if len(keys) != meta["entrants"]:
            print(f"  WARNING: {len(keys)} keys but {meta['entrants']} entrants claimed")


if __name__ == "__main__":
    main()
