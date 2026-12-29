<div align="center">

<img src=".github/banner.svg" alt="delulu giveaway draw: a book giveaway you can verify" width="100%">

<h3>The code that picked the winners of the @aiwar_dev delulu book giveaway.</h3>

<p>
  <a href="#how-the-draw-works">The draw</a> ·
  <a href="#checking-without-the-list">Verify it</a> ·
  <a href="#why-the-entrant-list-is-not-here">Entrants</a> ·
  <a href="#repository">Files</a>
</p>

<p>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-8B5CF6?style=flat-square" alt="license: MIT"></a>
  <img src="https://img.shields.io/badge/python-3-3776AB?style=flat-square" alt="python: 3">
  <a href="https://drand.love"><img src="https://img.shields.io/badge/randomness-drand-111827?style=flat-square" alt="randomness: drand"></a>
</p>

</div>

---

A giveaway is only fair if someone else can check it. **This repo lets you recompute the result** of the [@aiwar_dev](https://t.me/aiwar_dev) delulu book giveaway, so you do not have to take my word for it.

**Winners (telegram):** `@semernur`, `@a_living_gem`
**Winners (newsletter):** two, contacted by email, not published

## How the draw works

Randomness came from [drand](https://drand.love), a public beacon run by 15+ independent organisations. I committed to a specific future round **before it existed**, so I could not sit refreshing until I got a result I liked.

**Round 6422838**: https://api.drand.sh/public/6422838

Then, for every entrant:

```
key(entrant) = SHA256(randomness + ":" + normalise(entrant))
winners      = entrants sorted by key ascending, first N

normalise    = strip whitespace, drop a leading "@", lowercase
```

That is the entire algorithm. Five lines, no seeded shuffle, so you can rewrite it in any language and get the same answer.

### Why not random.shuffle

The first version did exactly that, seeded from the drand value, and it was useless for proving anything. Python's Mersenne Twister produces different output from other languages' PRNGs, so checking my work would have meant running *my exact script*, which is "trust me" with extra steps. SHA-256 is SHA-256 everywhere.

## Checking without the list

You do not need the entrant list for most of what matters. `keys/` contains the SHA-256 key of every entrant, sorted. The winners are simply the first lines.

```bash
python3 verify.py
```

This confirms that the randomness in `commitment.json` really is what drand published for round 6422838, and that the winning keys really are the smallest in each list.

**Were you in the draw?**

```bash
python3 verify.py --key @yourhandle
```

It prints your key. If it appears in `keys/`, you were in. Nobody else can tell which line is yours.

> [!NOTE]
> Handles and email addresses are low-entropy, so someone with a good guess at who follows the channel could brute-force a key list back to identities. Publishing keys is better than publishing addresses, not a guarantee of anonymity. That is part of why the full list is on request.

## Why the entrant list is not here

The entrants are real people who signed up for a newsletter and followed a Telegram channel. They did not sign up to have their handles and email addresses published, and a giveaway is not a good enough reason to do that to them.

**DM [@aiwar_dev](https://t.me/aiwar_dev) and I will send you the list.** Drop it in beside `draw.py` and run:

```bash
python3 draw.py telegram.txt 2
python3 draw.py newsletter.txt 2
```

You should get the winners named above.

### The commitment

`commitment.json` records the SHA-256 of each entrant list. Hash the list you receive and check that it matches. That shows I did not quietly edit who was in it after seeing the result:

```bash
# entrants normalised, sorted, newline-joined
python3 -c "import hashlib,sys;\
ls=sorted(l.strip().lstrip('@').lower() for l in open(sys.argv[1]) if l.strip() and not l.startswith('#'));\
print(hashlib.sha256('\n'.join(ls).encode()).hexdigest())" telegram.txt
```

## Repository

```text
draw.py           the draw (needs the entrant list)
verify.py         checks the beacon and the published keys (needs nothing)
commitment.json   round, randomness, entrant-list hashes, winning keys
keys/             every entrant's key, sorted; winners are the first lines
```

## License

[MIT](LICENSE) © Anwar Misbah

<div align="center"><br><sub>Commit · Draw · Verify</sub></div>
