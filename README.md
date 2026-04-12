# c402 Protocol

Every week, a new meta surfaces on Solana. Animals. Politics. Gaming. AI agents. Food. The cycle never stops — it just moves faster. By the time you see the meta trending on CT, three hundred tokens have already launched. Most of them are dead. The window closed twelve hours ago.

c402 Protocol exists to solve that problem.

---

## What c402 Does

c402 is an AI-powered meta detection engine built for Solana meme coin developers. You tell it a meta category — or paste raw community text — and the engine reads five signals: how fast the meta is growing, how saturated the space already is, what community sentiment looks like, whether the narrative is fresh or recycled, and whether the launch window is still open. Five numbers. One verdict.

The engine runs on Anthropic's Claude AI when an API key is present. Without one, the heuristic fallback takes over — trained on the same signal logic, running purely from keyword analysis and pattern matching. No dependencies. No rate limits. Always available.

---

## The Five Signals

**Trend Velocity** measures the rate and shape of the meta's growth curve. Not just whether it is growing, but whether the growth is organic and sustained or a spike about to collapse. Fast-rising metas with consistent trajectory score high. Explosions that flatten immediately score low.

**Saturation Score** is an inverted measure of how crowded the meta is. Five launches? Wide open. Sixty launches? Everyone who is going to win has already won. The score rewards space, not popularity. A fresh meta with one token is more valuable than a proven meta with fifty.

**Sentiment Score** reads the quality of the community narrative. Genuine building language, locked liquidity, doxxed teams, and roadmap references push the score up. Emoji spam, pure hype vocabulary, and rug signals push it down. Claude reads the text directly when available; the heuristic parser handles everything else.

**Novelty Score** measures how fresh and original the meta framing is. Tokens named "SafeMoon" anything, "Baby" anything, or any iteration of dog-plus-inu have been done. The score rewards originality — especially narratives that pull from underexplored categories or cross-category combinations.

**Launch Window** synthesizes saturation and trend velocity into a timing score. The window is open when the meta is growing but not yet crowded. It closes when either condition breaks. Miss the window and even a well-built token enters a losing fight.

---

## Verdicts

| Verdict | Score | What It Means |
|---------|-------|---------------|
| LAUNCH | 85–100 | Perfect window. Meta is hot and uncrowded. Move now. |
| PRIME | 70–84 | Strong signal. Early movers are winning. Act fast. |
| BUILDING | 55–69 | Meta is forming. Early mover advantage still available. |
| WAIT | 40–54 | Meta exists but timing is off. Check again in 24–48h. |
| SATURATED | 20–39 | Too many launches. Most will fail. Find a new angle. |
| DEAD | 0–19 | Meta is dying or dead. Do not launch here. |

---

## Architecture

```
MetaInput (category + narratives + launch data + social signals)
    │
    ├── MetaAgent         → Claude AI / heuristic → sentiment_score
    ├── HypeAgent         → mention series        → hype velocity
    ├── TrendAnalyzer     → growth curve          → trend_velocity
    ├── SaturationAnalyzer→ recent launches       → saturation_score
    └── NoveltyAnalyzer   → keyword freshness     → novelty_score
         │
         └── C402Engine → MetaScores → LaunchVerdict → LaunchReport
                                             │
                                    suggested_names + tickers
```

---

## Install

```bash
pip install c402-protocol
```

Or from source:

```bash
git clone https://github.com/c402protocol/c402-Protocol
cd c402-Protocol
pip install -e .
```

---

## Usage

```python
from c402 import C402Engine, MetaInput

engine = C402Engine()

report = engine.analyze(MetaInput(
    meta_category="gaming",
    narratives=["first shooter game on solana community building loot system roadmap locked"],
    recent_launches=4,
    social_mentions=[120.0, 180.0, 260.0, 340.0],
))

print(report.verdict)          # LAUNCH / PRIME / BUILDING / WAIT / SATURATED / DEAD
print(report.explanation)      # human-readable verdict explanation
print(report.suggested_names)  # ["LootMoon", "QuestApe", "RaidToken"]
print(report.suggested_tickers)# ["LOOT", "QEST", "RAID"]
```

CLI:

```bash
c402 gaming --launches 4 "community building locked roadmap"
```

---

## Stack

- Python 3.10+ — core analysis engine, 67 tests
- TypeScript — CLI interface with ANSI verdict display
- Vue 3 — web dashboard for real-time meta scanning
- Docker — containerized deployment
- GitHub Actions — CI matrix Python 3.10 / 3.11 / 3.12

---

## Contract Address

`CA: coming soon`

---

## License

MIT — see [LICENSE](LICENSE)
