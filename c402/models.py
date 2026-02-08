from __future__ import annotations
from dataclasses import dataclass, field
from enum import Enum


class LaunchVerdict(str, Enum):
    LAUNCH = "LAUNCH"
    PRIME = "PRIME"
    BUILDING = "BUILDING"
    WAIT = "WAIT"
    SATURATED = "SATURATED"
    DEAD = "DEAD"


META_CATEGORIES = [
    "animals", "politics", "gaming", "anime",
    "tech", "crypto", "sports", "food", "memes", "unknown",
]


@dataclass
class MetaInput:
    meta_category: str
    narratives: list[str] = field(default_factory=list)
    launch_name: str = ""
    recent_launches: int = 0
    social_mentions: list[float] = field(default_factory=list)
    sentiment_samples: list[str] = field(default_factory=list)

    def __post_init__(self) -> None:
        if self.meta_category not in META_CATEGORIES:
            self.meta_category = "unknown"


@dataclass
class MetaScores:
    trend_velocity: float
    saturation_score: float
    sentiment_score: float
    novelty_score: float
    launch_window: float

    def final_score(self) -> float:
        return (
            self.trend_velocity * 0.30
            + self.saturation_score * 0.25
            + self.sentiment_score * 0.20
            + self.novelty_score * 0.15
            + self.launch_window * 0.10
        )

    def weakest(self) -> str:
        axes = {
            "trend_velocity": self.trend_velocity,
            "saturation_score": self.saturation_score,
            "sentiment_score": self.sentiment_score,
            "novelty_score": self.novelty_score,
            "launch_window": self.launch_window,
        }
        return min(axes, key=lambda k: axes[k])


@dataclass
class LaunchReport:
    meta_category: str
    scores: MetaScores
    verdict: LaunchVerdict
    explanation: str
    suggested_names: list[str] = field(default_factory=list)
    suggested_tickers: list[str] = field(default_factory=list)
