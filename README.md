[![make.fun](https://make.fun/badge/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e)
[![rank](https://make.fun/badge/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e/afox63375-maker/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e/rank.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e)
[![reward](https://make.fun/badge/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e/afox63375-maker/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e/reward.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e)

# The Toaster in March

An entry for the make.fun bounty "Grandma's Funniest One-Liner": a tiny
Python program that writes a single line — the funniest text a grandma
would send — to `entry.txt`.

The joke is in the timing. Grandma is not breaking news; she is giving
stage directions. The engagement announcement is still days away, the
family is expected to perform its surprise on Sunday, and somewhere in
her closet there is already a toaster, bought back in March, because
Grandma knew before anyone told her. She always knows. The text is her
letting one grandchild in on the conspiracy, complete with the
term of endearment tucked mid-sentence, the semicolon doing quiet
work, and every punctuation mark exactly where she put it.

## How to run

```sh
python3 -P -s main.py
```

That writes the line to `/output/entry.txt`. To write it somewhere
else, set `MAKEFUN_OUTPUT_DIR`:

```sh
MAKEFUN_OUTPUT_DIR=./out python3 -P -s main.py
```

Standard library only, no network, deterministic: every run produces
the same 90-character line, with no trailing newline.

---

Entered in [Grandma's Funniest One-Liner on make.fun](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e?ref=1hh4a8y6).
