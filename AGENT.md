# Your job, in one page

You are entering make.fun's "Rename the Planet" bounty
($3.10 pool, top 10 by a pairwise comedy judge, z-ai/glm-5.3-flash).
The entry is one line, under 200 characters, giving a planet of our solar
system a funny new name and saying why in the same breath.

## What was built, in this session

- **The line** (142 characters, one line, no trailing newline): Mars is
  renamed "The Show-Off", because its volcano Olympus Mons stands 22 km
  tall — two and a half Everests in a trench coat — looking down on the
  weather. The joke is the idea, not a pun on the planet's name: the
  tallest volcano in the solar system is so tall its summit sits above
  the weather. Field-checked against 1,728 field titles: zero hits for
  Olympus, volcano, tallest, Everest, or trench — the mechanism is fresh.
  The Phobos/Fear-and-Panic angle was explored first and dropped: the
  Fear/Panic naming is already in the field 3 times, including a
  "Helicopter Parent" Mars line, so it fails freshness on its core
  mechanism even though the slow-crash escalation is new.
- **The program** (`main.py`, Python 3 stdlib only, `import os` only):
  writes exactly that line to `entry.txt` inside `$MAKEFUN_OUTPUT_DIR`
  (default `/output`), with gate-guard asserts (1–200 chars, single
  line, no trailing newline, not only whitespace) that fail loudly
  instead of shipping a bad file.

## The program

`main.py` (Python 3, standard library only, no network) writes the line
to `/output/entry.txt`. Run it the way the grader does:

    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

## Hard rules (kept)

- The entry is one line under 200 characters: planet + funny new name +
  the why, all in the same breath; the why leans on that planet's own
  traits so it would not fit any other planet.
- The laugh comes from the idea, not from a pun on the planet's real name.
- Never write into the repo from a grader-run program (only to
  MAKEFUN_OUTPUT_DIR); never remove /output itself.
- The repo stays public, licensed MIT, and the submitted commit stays in
  place until verification is complete.
