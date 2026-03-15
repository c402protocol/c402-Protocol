import pytest
from c402.analyzers.trend_analyzer import TrendAnalyzer
from c402.analyzers.saturation_analyzer import SaturationAnalyzer
from c402.analyzers.novelty_analyzer import NoveltyAnalyzer


# --- TrendAnalyzer ---

def test_trend_single_point_returns_default():
    assert TrendAnalyzer().analyze([100.0]) == 50.0


def test_trend_empty_returns_default():
    assert TrendAnalyzer().analyze([]) == 50.0


def test_trend_growth_upward():
    score = TrendAnalyzer().analyze([100.0, 150.0, 200.0, 300.0])
    assert score > 50.0


def test_trend_growth_downward():
    score = TrendAnalyzer().analyze([300.0, 200.0, 100.0, 50.0])
    assert score < 50.0


def test_trend_flat_series():
    score = TrendAnalyzer().analyze([100.0, 100.0, 100.0, 100.0])
    assert 0.0 <= score <= 100.0


def test_trend_capped_at_100():
    score = TrendAnalyzer().analyze([1.0, 10.0, 100.0, 1000.0])
    assert score <= 100.0


def test_trend_non_negative():
    score = TrendAnalyzer().analyze([1000.0, 1.0])
    assert score >= 0.0


# --- SaturationAnalyzer ---

def test_saturation_low_launches_high_score():
    score = SaturationAnalyzer().analyze(2)
    assert score >= 80.0


def test_saturation_medium_launches_mid_score():
    score = SaturationAnalyzer().analyze(10)
    assert 40.0 <= score <= 80.0


def test_saturation_many_launches_low_score():
    score = SaturationAnalyzer().analyze(60)
    assert score <= 20.0


def test_saturation_dominance_penalty():
    low = SaturationAnalyzer().analyze(5, market_dominance=0.0)
    high = SaturationAnalyzer().analyze(5, market_dominance=0.5)
    assert low > high


def test_saturation_zero_launches():
    score = SaturationAnalyzer().analyze(0)
    assert score >= 85.0


def test_saturation_non_negative():
    assert SaturationAnalyzer().analyze(999) >= 0.0


# --- NoveltyAnalyzer ---

def test_novelty_empty_narratives():
    assert NoveltyAnalyzer().analyze("animals", []) == 50.0


def test_novelty_stale_keywords_lower_score():
    score = NoveltyAnalyzer().analyze("animals", ["baby safe doge shib moon inu mini micro"])
    assert score < 60.0


def test_novelty_fresh_keywords_boost_score():
    score = NoveltyAnalyzer().analyze("tech", ["ai agent protocol neural quantum network"])
    assert score > 60.0


def test_novelty_overused_category_penalty():
    animals_score = NoveltyAnalyzer().analyze("animals", ["community building locked"])
    tech_score = NoveltyAnalyzer().analyze("tech", ["community building locked"])
    assert tech_score >= animals_score


def test_novelty_capped():
    score = NoveltyAnalyzer().analyze("tech", ["ai agent protocol neural quantum matrix genesis prime"])
    assert score <= 100.0


def test_novelty_non_negative():
    score = NoveltyAnalyzer().analyze("animals", ["baby safe inu doge moon shib mini super hyper"])
    assert score >= 0.0
