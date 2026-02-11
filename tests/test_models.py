import pytest
from c402.models import (
    MetaInput, MetaScores, LaunchVerdict, LaunchReport, META_CATEGORIES
)


def test_launch_verdict_values():
    assert LaunchVerdict.LAUNCH == "LAUNCH"
    assert LaunchVerdict.DEAD == "DEAD"
    assert len(LaunchVerdict) == 6


def test_meta_categories_list():
    assert "animals" in META_CATEGORIES
    assert "unknown" in META_CATEGORIES
    assert len(META_CATEGORIES) == 10


def test_meta_input_valid_category():
    m = MetaInput(meta_category="gaming")
    assert m.meta_category == "gaming"


def test_meta_input_invalid_category_normalized():
    m = MetaInput(meta_category="pizza_category_xyz")
    assert m.meta_category == "unknown"


def test_meta_input_defaults():
    m = MetaInput(meta_category="tech")
    assert m.narratives == []
    assert m.recent_launches == 0
    assert m.social_mentions == []
    assert m.sentiment_samples == []
    assert m.launch_name == ""


def test_meta_scores_final_score_weights():
    s = MetaScores(
        trend_velocity=100.0,
        saturation_score=0.0,
        sentiment_score=0.0,
        novelty_score=0.0,
        launch_window=0.0,
    )
    assert s.final_score() == pytest.approx(30.0)


def test_meta_scores_full_house():
    s = MetaScores(100.0, 100.0, 100.0, 100.0, 100.0)
    assert s.final_score() == pytest.approx(100.0)


def test_meta_scores_weakest():
    s = MetaScores(80.0, 80.0, 20.0, 80.0, 80.0)
    assert s.weakest() == "sentiment_score"


def test_launch_report_fields():
    s = MetaScores(70.0, 70.0, 70.0, 70.0, 70.0)
    r = LaunchReport(
        meta_category="gaming",
        scores=s,
        verdict=LaunchVerdict.PRIME,
        explanation="Strong meta.",
        suggested_names=["GameMoon"],
        suggested_tickers=["GAME"],
    )
    assert r.meta_category == "gaming"
    assert r.verdict == LaunchVerdict.PRIME
    assert "GameMoon" in r.suggested_names


def test_launch_report_defaults():
    s = MetaScores(50.0, 50.0, 50.0, 50.0, 50.0)
    r = LaunchReport(meta_category="unknown", scores=s, verdict=LaunchVerdict.WAIT, explanation="")
    assert r.suggested_names == []
    assert r.suggested_tickers == []
