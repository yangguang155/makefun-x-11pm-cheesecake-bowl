# makefun-x-11pm-cheesecake-bowl

[![make.fun · u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700](https://make.fun/badge/u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700.svg)](https://make.fun/bounty/u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700)
[![rank](https://make.fun/badge/u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700/yangguang155/makefun-x-11pm-cheesecake-bowl/rank.svg)](https://make.fun/bounty/u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700)
[![reward](https://make.fun/badge/u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700/yangguang155/makefun-x-11pm-cheesecake-bowl/reward.svg)](https://make.fun/bounty/u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700)

An 11pm cheesecake that is really a protein bowl: Greek yogurt
thickened with vanilla whey, hot microwaved-berry jam on top,
graham crumbs for the crust illusion. 29g protein, 3 minutes,
one bowl.

## Run

```bash
python3 main.py
```

Writes the recipe (180 characters, one line) to `/output/entry.txt`.
Set `MAKEFUN_OUTPUT_DIR` to write elsewhere. Offline, standard
library only.

## Notes

- Brief: one vivid plain-text recipe line, at most 180 characters,
  best 5-minute high-protein snack bowl from simple everyday
  ingredients. No explicit judge weights; judged presumably on
  tasty, fast, high-protein, everyday, vivid — in that order.
- Protein math: 170g Greek yogurt at ~10g/100g = 17g, plus half a
  scoop of vanilla whey (~24g/scoop) = 12g; total 29g. Berries and
  graham crumbs add ~1g and are not counted.
- Selection (quality gate v2.3): eight drafts with different bowl
  concepts (buffalo chicken dip, savory egg yogurt, edamame over
  cottage cheese, egg-white scramble, shrimp cocktail bowl, silken
  tofu peanut, whey cheesecake, lentil feta) plus three decoy
  benchmarks (generic yogurt-granola, vague smoothie bowl, strong
  quantified tuna bowl) were blind-judged pairwise (55 pairs). The
  whey cheesecake draft won 10/10, beating every decoy. Five
  mutation variants were then blind-judged against the original and
  the strong benchmark (21 pairs); the 11pm-scene variant won 6/6.
- Editor revision (2026-12-25): re-counted the final line at 180
  characters, one line, no trailing newline; recipe unchanged.
