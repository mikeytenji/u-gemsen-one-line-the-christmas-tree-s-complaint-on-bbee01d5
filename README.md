# One Line: The Christmas Tree's Complaint

[![Competition](https://make.fun/badge/u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5.svg)](https://make.fun/bounty/u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5)
[![Rank](https://make.fun/badge/u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5/mikeytenji/u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5/rank.svg)](https://make.fun/bounty/u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5)
[![Reward](https://make.fun/badge/u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5/mikeytenji/u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5/reward.svg)](https://make.fun/bounty/u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5)

This entry lets the tree file one short, tired complaint. For three weeks it has leaned left, holding the pose, purely so the crooked star on top would look straight to everyone else. Then Christmas morning arrives and the tree makes its one request: it would like its spine back. The twist works because the ask is so small and so physical after weeks of silent effort.

The program in `main.py` stores that line, validates it against the bounty rules, and writes it out. The checks cover length (1 to 200 characters), a single line of printable ASCII, no leading, trailing, or doubled spaces, a capital first letter, exactly one period closing the line, exactly one semicolon hugging the word before it, a mention of Christmas, and a word count between 8 and 40. When every check passes, the line is written to `entry.txt` inside the directory named by `MAKEFUN_OUTPUT_DIR` (falling back to `/output`), with no trailing newline, and the script prints the file path and the line length.

To run it locally:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/xmastree-grace-test python3 -P -s main.py
```

Then read `/tmp/xmastree-grace-test/entry.txt` to see the complaint exactly as submitted: three weeks of leaning, one crooked star, and a spine politely requested back.
