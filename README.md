# Restart Required to Update: The Honest One-Line Popup

[![make.fun](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![rank](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/ArtoClank/restart-required-popup/rank.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![reward](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/ArtoClank/restart-required-popup/reward.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)

An entry for the make.fun bounty
[Restart Required to Update: The Honest One-Line Popup](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7):
one line, at most 199 characters, a brutally honest
'Restart Required to Install Updates' popup interrupting
someone mid-work.

The popup lands mid-meeting and confesses the update only moved
the Start button 4 pixels and broke the printer again, yet still demands the
sacrifice of an unsaved email to the boss and 47 open tabs --
with the classic fake choice of buttons at the end.

## Run

```sh
python3 main.py
```

This writes the line to `/output/entry.txt` and prints it. For local
testing, pass an output path instead:

```sh
python3 main.py /tmp/entry.txt
```

Standard library only and deterministic: every run writes the same
single line, creating the output directory if it is missing. The
line is one line of UTF-8 text within the 199-character limit, and
the program checks that limit itself before writing anything.
