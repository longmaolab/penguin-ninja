# Penguin Ninja · 企鹅忍者

A 2D parkour game with a blade. Play it at **https://sushigamelab.com/penguin-ninja/**

One file, no build step — open `index.html` in a browser and it runs. On
sushigamelab.com it also sends each run's distance to the site's rankings; anywhere
else, or when that service is down, it makes no network calls and plays the same.

## Moves

| Keys | Move |
|---|---|
| `A` `D` | run |
| `W` | jump · hold into a wall to slide, `W` again to wall-jump |
| `S` | crouch |
| `SPACE` | blade strike |
| `S` + `SPACE` | low sweep |
| `A/D` + `SPACE` | dash (once more in mid-air) — jump out of it to keep the speed |
| `W` + `SPACE` (airborne) | down slam → shockwave on landing |
| `A/D` + `W` + `SPACE` | dive → lands into a speed burst |
| `A/D` + `S` | roll · ducks low, can't be touched |
| `J` | throw / shoot · hold to draw the bow |
| `W`/`S` + `J` | aim up or down |
| `1` `2` `3` `4` / `K` | pick a weapon |
| `ESC` / `P` | pause (looking away pauses too) |
| `H` · `M` · `R` | moves list · sound · restart |

## How it's meant to play

**Every kill heals you.** Three clean hits still end a run, so backing off doesn't
save you — it just spends the clock. Getting in and killing is the survival strategy.

**Weapons are found, never given.** You start with the blade. The four ranged
weapons lie around in the world; picking one up keeps it for the run, but its ammo
only ever comes from finding more. The blade is the one thing that never runs out.

Armour decides which tool works:

|  | grunt | shield | heavy | thrower |
|---|---|---|---|---|
| blade / sweep / dash | kill | blocked from the front | blocked | kill |
| dive / slam | kill | kill | kill | kill |
| throwing star | kill | blocked from the front | blocked | kill |
| chakram | kill | kill *(on the return leg — it comes back at their back)* | blocked | kill |
| bow ¼ / ⅔ / full draw | kill | blocked / kill / kill | blocked / blocked / **kill** | kill |
| crossbow | kill | kill | blocked | kill |

The chakram's backstab isn't a special case — the projectile asks the same
"is this hitting its shield or its back?" question a melee hit does, using its own
position, so flying home from the far side counts as behind them.

## Layout

    index.html      the whole game
    tools/serve.py  static server + a POST /shot/<name>.png sink, so the page can
                    hand its own canvas to disk (screenshotting through a browser
                    extension needs the window focused; this doesn't)

## Notes for whoever touches this next

- **A wall jump throws you away from the wall**, so a tall wall standing across the
  path is a dead end, not an obstacle — no wall-jump puzzle can gate forward
  progress. One level was built that way and was genuinely impossible.
- Levels are stitched from the chunks in `CHUNKS`. Each keeps solid floor in its
  first and last 200px so any two connect. A full-speed run-jump clears ~344px and
  rises ~176px; anything past that needs a dash-jump, and much past it is a dead end.
- Complex visuals are driven by a fixed 1/120s physics step so fast moves can't
  tunnel through thin platforms.
