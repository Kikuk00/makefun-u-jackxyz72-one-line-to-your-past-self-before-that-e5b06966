# Strategy

## The line

A warning to the author's past self at 3 a.m., seconds before opening a
20x leveraged long on PEPE at $0.000012 because a stranger in a Telegram
chat said "send it". The angle is concrete and painfully familiar: a late
night, a meme coin, a named price, borrowed conviction from a stranger,
the red candle already printing, and rent due on Tuesday.

## How it fits the judge's criteria, in order

1. **Addressed to the past self before a specific trade** — the line speaks
   directly to "you" in the moment right before one named trade (the 3 a.m.
   20x PEPE long), not to traders in general.
2. **Sharpest — most likely to stop the trade** — it does not argue about
   leverage or market theory; it lands the two facts that kill the trade on
   the spot: the candle is already red, and rent is due on Tuesday.
3. **Funniest / most painfully true** — the image of taking financial advice
   from a Telegram stranger at 3 a.m. is a degen moment every trader
   recognises, and the rent deadline makes the pain real.
4. **Specific about a real situation, number, or moment** — 3 a.m., 20x,
   PEPE at $0.000012, a Telegram stranger, a red candle, rent on Tuesday.
   No generic advice anywhere in the line.
5. **One line, no explanation** — a single sentence; the program writes
   exactly one line and nothing else.

## Gate compliance

- Line length: 173 characters (1–280 required), 175 bytes UTF-8.
- Valid UTF-8, not whitespace-only, no control characters, exactly one
  line with a single trailing newline in the file.
- `main.py` is Python 3.13 standard library only (`os`), deterministic,
  no network, no randomness, no file reads outside the program; it
  validates the line before writing and re-validates the file after
  writing.
