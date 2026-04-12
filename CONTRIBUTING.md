# Contributing to c402 Protocol

c402 Protocol is an open intelligence system. Contributions are welcome from anyone who wants to improve meta detection accuracy, expand category coverage, or sharpen the verdict engine.

## Contributors

- **sol_hayes** — trend and saturation analysis, core scoring
- **kira_volt** — meta agent, Claude AI integration, TypeScript CLI
- **hex_moss** — novelty analyzer, Vue dashboard, Docker setup
- **nujar00t** — engine orchestration, verdict logic, CI/CD

## How to Contribute

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-feature`
3. Write tests first. The project uses TDD — no code ships without a test.
4. Run the full suite: `pytest tests/ -v`
5. Submit a pull request against `main`

## Code Standards

- Python 3.10+, type hints everywhere
- No hardcoded API calls in tests — use monkeypatch or heuristic fallback
- All metrics must be normalized to 0–100
- Commit style: `feat(module):`, `fix(module):`, `test(module):`, `docs:`, `chore:`

## Meta Categories

New meta categories can be added in `c402/agents/meta_agent.py` (keyword banks) and `c402/agents/launch_agent.py` (name/ticker banks). Add corresponding tests in `tests/test_agents.py`.

## Running Tests

```bash
pip install -e ".[dev]"
pytest tests/ -v
```

All 67 tests pass without an API key. The heuristic fallback is always active.
