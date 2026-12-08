"""The Daily Solana Research Formula — entry picker.

Goal: a practical AI workflow formula (<=600 chars incl. newline)
for daily Solana research and alerting. Scored on ordered buildable
steps, named sources/tools (Pyth, Jupiter, Helius, LunarCrush,
GitHub), the daily loop, alert thresholds with dedupe/cooldown,
and failure handling (retry, data-gap alert, stale-data guard).
"""

import os

LIMIT = 600

CANDIDATES = [
    "Every day, check Solana prices and news, analyze sentiment with AI, and send alerts when something important happens.",
    "Run a morning scan of DEX volume, funding rates and whale wallets, summarize with an LLM, and post a digest with the top three movers and why they moved.",
    "00:05 UTC daily: pull SOL price/volume (Pyth, Jupiter), on-chain flows (Helius: transfers >$250k, new pools), sentiment (LunarCrush X/Telegram), dev activity (GitHub). A small LLM scores signals 0-3 each and writes the 3-line why; alert only when 2+ independent signals agree (e.g. +3%/1h AND whale inflow). Route score>=5 to Telegram instantly, else daily digest; dedupe by signal hash, 6h cooldown. Weekends: same thresholds, digest only unless score>=7. On API failure retry x3 with backoff, then send a data-gap alert; never act on data older than 15 min.",
]

SPECIFIC = ["pyth", "jupiter", "helius", "lunarcrush", "github", "00:05", "$250k"]
TRUE = ["score", "dedupe", "cooldown", "retry", "data-gap", "15 min", "llm", "weekends"]
BAD = ["something important", "check solana prices"]


def score(text):
    # Buildable steps + named sources + thresholds beat a vague scan.
    low = text.lower()
    points = 0
    points += 4 * sum(w in low for w in SPECIFIC)
    points += 4 * sum(w in low for w in TRUE)
    points -= 12 * sum(w in low for w in BAD)
    if len(text) + 1 > LIMIT:  # +1 for the trailing newline in entry.txt
        points -= 1000
    points -= abs(len(text) - 480) // 25
    return points


def main():
    best = max(CANDIDATES, key=score)
    assert 1 <= len(best) + 1 <= LIMIT, f"gate: {len(best)} chars over {LIMIT}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    print(best)


if __name__ == "__main__":
    main()
