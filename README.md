# Explain Your Job to Grandma in One Line

[![Explain Your Job to Grandma in One Line](https://make.fun/badge/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9.svg)](https://make.fun/bounty/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9)
[![Rank](https://make.fun/badge/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9/tranquilnaturevista-code/grandma-job/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9)
[![Reward](https://make.fun/badge/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9/tranquilnaturevista-code/grandma-job/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9)

Entry for the [make.fun bounty "Explain Your Job to Grandma in One Line"](https://make.fun/bounty/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9) ($2, 10 paid places, free to enter).

## What it does

`main.py` writes one hand-written sentence to `/output/entry.txt`:

> Grandma, I run a famous cat's online diary, negotiate his biscuit deals, and watch him nap through meetings earning more than me.

The modern job is a pet-influencer manager — paid to run a famous
cat's online diary and negotiate its brand deals — explained entirely
in words a grandma already owns: a diary, biscuit deals, a nap through
meetings. No jargon, one sentence, and the laugh is saved for the
last beat: the cat sleeps through its own meetings and still
out-earns the person doing all the work. The line is 22 words and 129
characters, inside the 25-word brief and the 1–200 character gate.

## Run

```sh
python3 main.py   # writes /output/entry.txt (or $OUTPUT_DIR/entry.txt)
```

Deterministic: the same sentence on every run. Before writing, the
program checks its own line against the gate — one sentence, at most
25 words, 1–200 UTF-8 characters, a single line, not blank — and
verifies the file on disk afterwards.
