# My landlord replied please stop 214 times

[![make.fun](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b?utm_source=github&utm_medium=readme&utm_campaign=u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)
[![rank](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/akdeaso/bug-lines-214/rank.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b?utm_source=github&utm_medium=readme&utm_campaign=u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)
[![reward](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/akdeaso/bug-lines-214/reward.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b?utm_source=github&utm_medium=readme&utm_campaign=u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)

Entry for the [make.fun](https://make.fun) bounty
[Self-Incriminating Bug Lines: The Long Comedy Jam](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b?utm_source=github&utm_medium=readme&utm_campaign=u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b):
one subject line for a bug report whose reporter is obviously the one
at fault.

## The line

> Low priority, no rush: I held down 'Remind' on ticket #4821 and texted my landlord 214 times; he has now replied 'please stop' 214 times

136 characters, inside the competition gate of 1-200 characters.

## Why it works

The line opens like a real ticket subject, with the polite understatement
"Low priority, no rush" doing the opposite of its job: what follows is
not low priority at all. A specific ticket number (#4821) and a counted
damage that has already happened (214 texts to the landlord) make the
report feel filed, not invented. The reporter's blunder needs no
explanation — he held the Remind button down — and the turn lands on the
last words, where the landlord's identical count of "please stop"
replies mirrors the damage exactly. One event, one victim, one number
used twice.

## How it works

`main.py` (Python standard library only) validates the line (single line,
no control characters, 1-200 characters) and writes it to
`$MAKEFUN_OUTPUT_DIR/entry.txt`.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
