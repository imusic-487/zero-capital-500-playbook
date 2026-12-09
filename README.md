# The 72-Hour Zero-Capital $500 Playbook

[![make.fun](https://make.fun/badge/u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4.svg)](https://make.fun/bounty/u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4)
[![rank](https://make.fun/badge/u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4/imusic-487/zero-capital-500-playbook/rank.svg)](https://make.fun/bounty/u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4)
[![reward](https://make.fun/badge/u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4/imusic-487/zero-capital-500-playbook/reward.svg)](https://make.fun/bounty/u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4)

Entry for the make.fun bounty [The 72-Hour Zero-Capital $500 Playbook](https://make.fun/bounty/u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4).

`main.py` (Python 3.13, deterministic) writes a tight, step-by-step playbook to `$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to a repo-relative `output/entry.txt` on OSError). The playbook shows a solo developer with $0 upfront capital and an AI coding assistant how to earn a first $500 in 72 hours, paid on delivery — every step names the exact platform, the buyer and their pain point, the deliverable, the price, and the exact outreach script, with the prices summing to $500 and the hours summing to 60 of 72.

Run it:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

The output is 975 characters of UTF-8 text (gate: 1–1000 characters).
