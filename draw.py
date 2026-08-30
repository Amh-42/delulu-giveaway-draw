#!/usr/bin/env python3
"""Reproduce the delulu giveaway draw.

    python3 draw.py entrants.txt 2

One entrant per line. Blank lines and lines starting with # are ignored.

You need the entrant list to run this, and it is not in this repo — the
entrants are real people who signed up for a newsletter and a Telegram
channel, not for having their addresses published. DM @aiwar_dev and you will
get it, then drop it in beside this script.

THE RULE

    key(entrant) = SHA256(randomness + ":" + normalise(entrant))
    winners      = entrants sorted by key ascending, first N

    normalise    = strip whitespace, drop a leading "@", lowercase

That is the whole algorithm. It is deliberately five lines you could rewrite in
any language, because a draw you can only check by running my exact script is
not a draw you can check.

WHERE THE RANDOMNESS COMES FROM

drand round 6422838 — https://api.drand.sh/public/6422838

drand is a public randomness beacon run by 15+ independent organisations
(Cloudflare, EPFL, Protocol Labs and others). It publishes a signed random
value every 30 seconds and no single member can predict or bias it.

The round number was committed to BEFORE that round existed, so the randomness
could not be shopped for. See commitment.json.
"""
import hashlib
import sys

RANDOMNESS = "1208e5098fff6675c96541937a7e67697330c49bad26c0a8c02df78ab49fd626"


def normalise(entrant):
    return entrant.strip().lstrip("@").lower()


def load(path):
    """Read entrants, dropping comments and duplicates.

    Deduplication is case-insensitive and ignores a leading @, so signing up
    twice does not buy two tickets. That is a fairness rule, not tidying.
    """
    entrants, seen = [], set()
    for line in open(path):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        k = normalise(line)
        if k in seen:
            continue
        seen.add(k)
        entrants.append(line)
    return entrants


def key(entrant, randomness=RANDOMNESS):
    return hashlib.sha256(f"{randomness}:{normalise(entrant)}".encode()).hexdigest()


def draw(entrants, count, randomness=RANDOMNESS):
    return sorted(entrants, key=lambda e: key(e, randomness))[:count]


def main():
    if len(sys.argv) != 3:
        print(__doc__)
        sys.exit(1)

    entrants = load(sys.argv[1])
    count = int(sys.argv[2])

    print(f"randomness : {RANDOMNESS}")
    print(f"entrants   : {len(entrants)}")
    print(f"winners    :")
    for w in draw(entrants, count):
        print(f"   {w}   ({key(w)[:16]}…)")


if __name__ == "__main__":
    main()
