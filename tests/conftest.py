import pytest
from c402.models import MetaInput


@pytest.fixture
def basic_meta():
    return MetaInput(meta_category="animals")


@pytest.fixture
def hot_meta():
    return MetaInput(
        meta_category="animals",
        narratives=["community locked roadmap doxxed building partnership organic growing"],
        launch_name="MoonDog",
        recent_launches=3,
        social_mentions=[100.0, 150.0, 200.0, 280.0, 350.0],
        sentiment_samples=["great community", "real utility", "based team"],
    )


@pytest.fixture
def saturated_meta():
    return MetaInput(
        meta_category="animals",
        narratives=["ape moon 100x wagmi pump fomo ngmi rug scam exit dump"],
        launch_name="SafeMoonDogeBaby",
        recent_launches=60,
        social_mentions=[500.0, 400.0, 300.0, 200.0, 100.0],
        sentiment_samples=["rug", "scam", "dump"],
    )


@pytest.fixture
def unknown_meta():
    return MetaInput(
        meta_category="unknown",
        narratives=[],
        recent_launches=0,
        social_mentions=[],
    )
