# The One Percent Excuse

[![make.fun](https://make.fun/badge/u-pad1221-the-one-percent-excuse-81abf91a.svg)](https://make.fun/bounty/u-pad1221-the-one-percent-excuse-81abf91a?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-one-percent-excuse-81abf91a)
[![Rank](https://make.fun/badge/u-pad1221-the-one-percent-excuse-81abf91a/Kopler12/kopler-one-percent-excuse/rank.svg)](https://make.fun/bounty/u-pad1221-the-one-percent-excuse-81abf91a/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-one-percent-excuse-81abf91a)
[![Reward](https://make.fun/badge/u-pad1221-the-one-percent-excuse-81abf91a/Kopler12/kopler-one-percent-excuse/reward.svg)](https://make.fun/bounty/u-pad1221-the-one-percent-excuse-81abf91a?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-one-percent-excuse-81abf91a)

A one-line excuse, spoken by the laptop itself, for dying at one percent battery — written for the make.fun competition **"The One Percent Excuse"** (prize $2).

## The entry

> I spent my last one percent writing this excuse instead of saving your work.

The laptop had one percent left and a choice: save the user's work, or write its own excuse. It chose the excuse — the joke turns the save-your-work gag inside out, and the entry itself is the thing the battery was spent on.

## How it works

`main.py` is a small deterministic Python program (no network, no outside reads). It writes the single excuse line to `/output/entry.txt`:

```sh
python3 main.py
cat /output/entry.txt
```

The entry is one line, 76 characters — inside the competition's 1–200 character cap.

## License

MIT — see [LICENSE](LICENSE).
