from __future__ import annotations
from c402.models import MetaInput, MetaScores, LaunchVerdict, LaunchReport
from c402.agents.meta_agent import MetaAgent
from c402.agents.hype_agent import HypeAgent
from c402.agents.launch_agent import LaunchAgent
from c402.analyzers.trend_analyzer import TrendAnalyzer
from c402.analyzers.saturation_analyzer import SaturationAnalyzer
from c402.analyzers.novelty_analyzer import NoveltyAnalyzer


def _classify(score: float) -> LaunchVerdict:
    if score >= 85:
        return LaunchVerdict.LAUNCH
    if score >= 70:
        return LaunchVerdict.PRIME
    if score >= 55:
        return LaunchVerdict.BUILDING
    if score >= 40:
        return LaunchVerdict.WAIT
    if score >= 20:
        return LaunchVerdict.SATURATED
    return LaunchVerdict.DEAD


class C402Engine:
    def __init__(self) -> None:
        self.meta_agent = MetaAgent()
        self.hype_agent = HypeAgent()
        self.launch_agent = LaunchAgent()
        self.trend_analyzer = TrendAnalyzer()
        self.saturation_analyzer = SaturationAnalyzer()
        self.novelty_analyzer = NoveltyAnalyzer()

    def analyze(self, meta_input: MetaInput) -> LaunchReport:
        sentiment = self.meta_agent.score(meta_input.narratives, meta_input.meta_category)
        trend_vel = self.trend_analyzer.analyze(meta_input.social_mentions)
        hype_vel = self.hype_agent.score(meta_input.social_mentions)
        saturation = self.saturation_analyzer.analyze(meta_input.recent_launches)
        novelty = self.novelty_analyzer.analyze(
            meta_input.meta_category, meta_input.narratives
        )

        trend_velocity = (trend_vel * 0.6 + hype_vel * 0.4)
        launch_window = max(0.0, min(100.0, saturation * 0.7 + trend_velocity * 0.3))

        scores = MetaScores(
            trend_velocity=round(trend_velocity, 2),
            saturation_score=round(saturation, 2),
            sentiment_score=round(sentiment, 2),
            novelty_score=round(novelty, 2),
            launch_window=round(launch_window, 2),
        )

        verdict = _classify(scores.final_score())
        explanation = self.launch_agent.explain(scores, verdict)
        names, tickers = self.launch_agent.suggest(meta_input, scores)

        return LaunchReport(
            meta_category=meta_input.meta_category,
            scores=scores,
            verdict=verdict,
            explanation=explanation,
            suggested_names=names,
            suggested_tickers=tickers,
        )
