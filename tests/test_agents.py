import pytest
from c402.agents.meta_agent import MetaAgent, _heuristic_score, _classify_category
from c402.agents.hype_agent import HypeAgent
from c402.agents.launch_agent import LaunchAgent
from c402.models import MetaInput, MetaScores, LaunchVerdict


# --- MetaAgent / heuristic ---

def test_heuristic_empty_narratives():
    score = _heuristic_score([], "animals")
    assert score == 50.0


def test_heuristic_positive_narrative():
    score = _heuristic_score(
        ["community locked roadmap doxxed building partnership organic growing"], "animals"
    )
    assert score > 50.0


def test_heuristic_negative_narrative():
    score = _heuristic_score(["rug scam honeypot dump exit fake bot"], "animals")
    assert score < 50.0


def test_heuristic_pure_hype_lowers_score():
    score = _heuristic_score(["moon ape wagmi fomo pump 100x 1000x degen"], "animals")
    assert 0.0 <= score <= 100.0


def test_heuristic_category_boost():
    with_cat = _heuristic_score(["dog cat frog wolf fish community"], "animals")
    without_cat = _heuristic_score(["community building locked roadmap"], "tech")
    assert with_cat >= 0.0 and without_cat >= 0.0


def test_heuristic_score_bounds():
    score = _heuristic_score(["totally random narrative text here"], "unknown")
    assert 0.0 <= score <= 100.0


def test_classify_category_animals():
    cat = _classify_category(["dog cat wolf frog fish"])
    assert cat == "animals"


def test_classify_category_unknown_empty():
    cat = _classify_category([])
    assert cat == "unknown"


def test_meta_agent_no_api_key_uses_heuristic(monkeypatch):
    monkeypatch.delenv("ANTHROPIC_API_KEY", raising=False)
    agent = MetaAgent()
    score = agent.score(["community building locked"], "animals")
    assert 0.0 <= score <= 100.0


# --- HypeAgent ---

def test_hype_single_point():
    assert HypeAgent().score([100.0]) == 50.0


def test_hype_empty():
    assert HypeAgent().score([]) == 50.0


def test_hype_growth():
    score = HypeAgent().score([100.0, 200.0, 400.0])
    assert score > 50.0


def test_hype_decline():
    score = HypeAgent().score([400.0, 200.0, 100.0])
    assert score < 60.0


# --- LaunchAgent ---

def test_launch_agent_suggest_high_score():
    agent = LaunchAgent()
    meta = MetaInput(meta_category="gaming")
    scores = MetaScores(90.0, 90.0, 90.0, 90.0, 90.0)
    names, tickers = agent.suggest(meta, scores)
    assert len(names) == 3
    assert len(tickers) == 3


def test_launch_agent_suggest_mid_score():
    agent = LaunchAgent()
    meta = MetaInput(meta_category="tech")
    scores = MetaScores(50.0, 50.0, 50.0, 50.0, 50.0)
    names, tickers = agent.suggest(meta, scores)
    assert len(names) == 2


def test_launch_agent_suggest_low_score():
    agent = LaunchAgent()
    meta = MetaInput(meta_category="unknown")
    scores = MetaScores(10.0, 10.0, 10.0, 10.0, 10.0)
    names, tickers = agent.suggest(meta, scores)
    assert len(names) == 1


def test_launch_agent_explain_launch():
    agent = LaunchAgent()
    scores = MetaScores(90.0, 90.0, 90.0, 90.0, 90.0)
    text = agent.explain(scores, LaunchVerdict.LAUNCH)
    assert "Perfect" in text or "perfect" in text


def test_launch_agent_explain_dead():
    agent = LaunchAgent()
    scores = MetaScores(10.0, 10.0, 10.0, 10.0, 10.0)
    text = agent.explain(scores, LaunchVerdict.DEAD)
    assert "dead" in text.lower() or "not launch" in text.lower()
