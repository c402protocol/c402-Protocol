# CLAUDE.md — c402 Protocol

## What This Is

AI-powered meta detector and PumpFun launchpad advisor for Solana meme coins. Feed it a meta category and community narrative text. Get back a verdict: whether this meta is worth launching in right now, how saturated it is, and what to name the token.

## Running

```bash
pip install -e ".[dev]"
pytest tests/ -v
python -c "from c402 import C402Engine, MetaInput; e = C402Engine(); r = e.analyze(MetaInput(meta_category='animals', recent_launches=3)); print(r.verdict)"
```

## Key Files

- `c402/engine.py` — C402Engine, main entry point
- `c402/models.py` — MetaInput, MetaScores, LaunchVerdict, LaunchReport
- `c402/agents/meta_agent.py` — Claude AI + heuristic meta classifier
- `c402/agents/launch_agent.py` — verdict explainer + name/ticker suggestions
- `c402/analyzers/` — trend, saturation, novelty

## Tests

67 tests, all pass without API key. Heuristic fallback always active.

## Metric Weights

trend_velocity×0.30 + saturation_score×0.25 + sentiment_score×0.20 + novelty_score×0.15 + launch_window×0.10

## LaunchVerdict Thresholds

LAUNCH ≥ 85 | PRIME ≥ 70 | BUILDING ≥ 55 | WAIT ≥ 40 | SATURATED ≥ 20 | DEAD < 20
