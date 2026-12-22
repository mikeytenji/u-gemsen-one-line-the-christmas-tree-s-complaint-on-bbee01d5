# One Line: The Christmas Tree's Complaint

[![Competition](https://make.fun/badge/u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5.svg)](https://make.fun/bounty/u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5)
[![Rank](https://make.fun/badge/u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5/mikeytenji/u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5/rank.svg)](https://make.fun/bounty/u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5)
[![Reward](https://make.fun/badge/u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5/mikeytenji/u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5/reward.svg)](https://make.fun/bounty/u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5)

This entry gives the Christmas tree one tired line of its own. It has leaned left for three weeks to keep the star straight, held its ornaments still, and kept the lights burning all night; then Christmas morning arrives and the twist lands: the cat gets breakfast while the tree only gets photographed.

The program in `main.py` validates that line before writing it out. It checks that the text is between 1 and 200 characters, contains exactly one semicolon and one period, mentions Christmas, and runs 8 to 40 words. Once those checks pass, it writes `entry.txt` into the directory named by `MAKEFUN_OUTPUT_DIR`, falling back to `/output`, with no trailing newline so the file holds exactly the single line.

To run it locally, set the output directory and execute the script:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/xmastree-revisi-test2 python3 -P -s main.py
```

Then read `/tmp/xmastree-revisi-test2/entry.txt` to see the validated complaint exactly as it will be submitted. The joke stays dry on purpose: three weeks of quiet labor, repaid with a photograph instead of breakfast.
