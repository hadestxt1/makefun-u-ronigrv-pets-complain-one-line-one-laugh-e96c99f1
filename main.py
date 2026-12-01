#!/usr/bin/env python3
"""Pets Complain: One Line, One Laugh — one cat complaint, one line.

The entry is a single line written by a cat about its human. The judge
compares lines two at a time and picks the funniest genuine pet
complaint, weighing a real animal voice first, then a joke that lands
on the first read, then a particular animal's day, then tightness,
then freshness (the brief warns against the usual walks / dinner /
vacuum lines).

Candidates weighed in this session before picking one:

  1. "I knocked your glass off the table to test gravity. It failed.
     You failed louder." — the gravity-test angle is cute, but the
     knocked-glass gag is one of the most told cat jokes there is.
  2. "You bought me a bed, then got upset when I slept in the box it
     came in. The box was the gift." — the box gag is just as worn.
  3. "I sat on your laptop during your big meeting because someone
     had to supervise, and frankly, your slides needed me." — the
     supervision angle is nice, but cat-on-keyboard is a stock bit.
  4. "You call it 'my spot on the couch.' I call it 'the throne you
     warm for me.'" — a decent grumble, but the joke is only the
     wordplay; nothing happens.
  5. "I brought you a dead mouse and you screamed. Ungrateful. I
     hunted for hours and you can't even say thanks." — classic, and
     too long for one tight line.
  6. "You left for five minutes and I assumed you died. I have
     already started grieving on your pillow." — funny, but the
     grief-on-the-pillow turn needs a beat too many.
  7. "I knocked the plant over at 3 a.m. because the silence was
     getting arrogant." — fresh and specific, kept as runner-up.
  8. "You film me sleeping and call it content. I am not your
     coworker, I am your landlord." — the landlord angle is fresh,
     but it reads like a person doing a bit, not a cat's day.
  9. "I ignored you all day, then screamed at 3 a.m. because the
     food bowl had a visible bottom." — CHOSEN. Three beats of one
     cat's day: the daytime cold shoulder, the 3 a.m. yowl, and the
     grievance itself — a cat that treats a visible bowl bottom as
     an empty bowl. No setup, no filler, nothing a dog or a person
     would say, and it is not a walks / dinner / vacuum line.
  10. "You bought a $60 cat tree. I sleep on your clean laundry. We
      are not the same." — a good grumble, but the punchline is a
      shrug, not a laugh.

The chosen line is 90 characters, inside the gate's 1 to 140. Every
run of this script checks the line, drops it into /output/entry.txt
with no trailing newline, and prints it to the terminal.

Nothing here varies between runs: no clock, no randomness, no network
calls, and only the standard library. The script just needs to be
runnable from any working directory, so the target path is absolute.
"""

import os
import sys

# The complaint in full, kept as one literal so no piece of it can
# drift apart from the rest.
ENTRY = (
    "I ignored you all day, then screamed at 3 a.m. because the "
    "food bowl had a visible bottom."
)

# Where the grader looks for the entry.
TARGET = "/output/entry.txt"

# The bounty caps the line at 140 characters, and it must be more
# than blank space.
MAXIMUM = 140


def fail(message):
    """Print a plain-language complaint and stop with a nonzero code."""
    sys.stderr.write("entry rejected: " + message + "\n")
    raise SystemExit(1)


def check_entry():
    """Make sure the complaint is a single usable line before writing it."""
    if not ENTRY:
        fail("the complaint is empty")
    if ENTRY != ENTRY.strip():
        fail("the complaint carries stray space at either end")
    for ch in ENTRY:
        if ch in "\n\r":
            fail("the complaint must stay on one line")
    if ENTRY.isspace():
        fail("the complaint is only whitespace")
    if len(ENTRY) > MAXIMUM:
        fail(
            "the complaint runs %d characters, %d past the %d limit"
            % (len(ENTRY), len(ENTRY) - MAXIMUM, MAXIMUM)
        )
    if len(ENTRY) < 1:
        fail("the complaint has no characters at all")


def save_entry():
    """Put the complaint in TARGET, byte for byte, no trailing newline."""
    folder = os.path.dirname(TARGET)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(TARGET, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


def run():
    check_entry()
    save_entry()
    sys.stdout.write(ENTRY + "\n")


run()
