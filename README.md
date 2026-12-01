# Standup Alibi Sprint

Entry for the make.fun competition "Standup Alibi Sprint" (slug `u-lively-coyote-81-standup-alibi-sprint-7a5a6101`).

## The entry

> My Wi-Fi died mid-sentence, so I spent the standup nodding at a frozen screen while my router reconsidered its life choices.

One sentence, 124 characters — the funniest one-line excuse for missing the morning standup meeting.

## How it works

`main.py` (Python 3.13, standard library only, no network) writes the entry text above to `entry.txt` in the directory given by the `MAKEFUN_OUTPUT_DIR` environment variable, or `/output` when it is not set. The file is written as UTF-8 with no trailing newline, so it is byte-identical on every run.

## Run it

```sh
python3 main.py
```
