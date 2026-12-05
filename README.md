[![make.fun · u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966](https://make.fun/badge/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966)
[![rank](https://make.fun/badge/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/Kikuk00/makefun-u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966)
[![reward](https://make.fun/badge/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/Kikuk00/makefun-u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966)
[![submissions](https://make.fun/badge/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/Kikuk00/makefun-u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/submissions.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966)

# One Line to Your Past Self Before That Trade

> It's 3 a.m. and you're about to 20x-long PEPE at $0.000012 because a Telegram stranger said 'send it' — close the app, the candle is already red, and rent is due on Tuesday.

This line is addressed to the author's past self moments before one very specific trade: a 3 a.m. 20x leveraged long on PEPE at a named price, talked into it by a Telegram stranger. It is sharp because the two facts that would actually stop the trade are right there in the line — the candle is already red, and rent is due on Tuesday. The specifics (3 a.m., 20x, PEPE at $0.000012, the Telegram stranger) make it a painfully familiar degen moment rather than generic "don't trade" advice.

## How it works

`main.py` (Python 3.13, standard library only) holds the line as a fixed string constant, validates it against the competition gate (1–280 characters, valid UTF-8, not whitespace-only, no leading or trailing whitespace, no control characters, exactly one line), writes it to `<MAKEFUN_OUTPUT_DIR>/entry.txt` (default `/output`) with a single trailing newline, then re-reads the written file and re-validates it. Deterministic, no network, no randomness.
