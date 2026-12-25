[![make.fun · u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec](https://make.fun/badge/u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec.svg)](https://make.fun/bounty/u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec)
[![rank](https://make.fun/badge/u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec/gdd-sys/u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec/rank.svg)](https://make.fun/bounty/u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec)
[![reward](https://make.fun/badge/u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec/gdd-sys/u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec/reward.svg)](https://make.fun/bounty/u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec)

Entry for the make.fun bounty: https://make.fun/bounty/u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec

# Santa's Funniest Excuse for the Wrong Gift

Entry for `u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec`
($2 prize pool, winner-take-all; deadline 2026-12-26 16:12 CST).

## The entry

> Ho ho ho! In my defense, your letter said 'a pony,' and at 30,000 feet that sounds exactly like 'phony' — enjoy the inflatable horse, kiddo!

Santa's voice lands first ("Ho ho ho!"), the excuse is instant
and blameless — a misheard letter at 30,000 feet — and the wrong
gift is concrete: not just any mistake, an inflatable horse,
because 'a pony' sounds exactly like 'phony'. One pun carries the
whole line, and 'kiddo' keeps it Santa talking to a child.
140 characters, inside the 200-character gate.

## What it does

`main.py` (Python 3 standard library only, no network, no external
files) validates the entry — non-blank, at most 200 characters, exactly one line,
no surrounding whitespace or quotation marks, and the content the
brief requires — then writes it to `/output/entry.txt` with no
trailing newline and reads it back, failing loudly if the readback
differs.

## Run

```sh
python3 -P -s main.py
cat /output/entry.txt
```

## Test

```sh
python3 -m unittest -v
```

The tests cover the exact entry and its length, the content beats
the brief requires, rejection of blank, overlong, padded and
quoted text, and a write/readback round trip.

## License

MIT — see `LICENSE`.
