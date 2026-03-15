import pytest
from c402.engine import C402Engine, _classify
from c402.models import MetaInput, LaunchVerdict


def test_classify_launch():
    assert _classify(90.0) == LaunchVerdict.LAUNCH


def test_classify_prime():
    assert _classify(75.0) == LaunchVerdict.PRIME


def test_classify_building():
    assert _classify(60.0) == LaunchVerdict.BUILDING


def test_classify_wait():
    assert _classify(45.0) == LaunchVerdict.WAIT


def test_classify_saturated():
    assert _classify(25.0) == LaunchVerdict.SATURATED


def test_classify_dead():
    assert _classify(10.0) == LaunchVerdict.DEAD


def test_classify_boundary_85():
    assert _classify(85.0) == LaunchVerdict.LAUNCH


def test_classify_boundary_70():
    assert _classify(70.0) == LaunchVerdict.PRIME


def test_engine_analyze_basic(basic_meta):
    engine = C402Engine()
    report = engine.analyze(basic_meta)
    assert report.verdict in LaunchVerdict.__members__.values()
    assert 0.0 <= report.scores.final_score() <= 100.0


def test_engine_analyze_hot_meta(hot_meta):
    engine = C402Engine()
    report = engine.analyze(hot_meta)
    assert report.verdict in {LaunchVerdict.LAUNCH, LaunchVerdict.PRIME, LaunchVerdict.BUILDING}


def test_engine_analyze_saturated(saturated_meta):
    engine = C402Engine()
    report = engine.analyze(saturated_meta)
    assert report.verdict in {LaunchVerdict.WAIT, LaunchVerdict.SATURATED, LaunchVerdict.DEAD}


def test_engine_returns_launch_report_fields(hot_meta):
    engine = C402Engine()
    report = engine.analyze(hot_meta)
    assert report.meta_category == "animals"
    assert len(report.explanation) > 0
    assert isinstance(report.suggested_names, list)
    assert isinstance(report.suggested_tickers, list)
