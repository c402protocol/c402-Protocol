from __future__ import annotations
import sys
from c402.engine import C402Engine
from c402.models import MetaInput, LaunchVerdict

_COLORS = {
    LaunchVerdict.LAUNCH: "\033[92m",
    LaunchVerdict.PRIME: "\033[32m",
    LaunchVerdict.BUILDING: "\033[33m",
    LaunchVerdict.WAIT: "\033[93m",
    LaunchVerdict.SATURATED: "\033[91m",
    LaunchVerdict.DEAD: "\033[90m",
}
_RESET = "\033[0m"


def _bar(value: float, width: int = 20) -> str:
    filled = int(value / 100 * width)
    return "█" * filled + "░" * (width - filled)


def main() -> None:
    import argparse
    parser = argparse.ArgumentParser(description="c402 Protocol — AI Meta Launchpad Advisor")
    parser.add_argument("category", help="Meta category (animals/gaming/tech/etc)")
    parser.add_argument("--launches", type=int, default=0, help="Recent launches in this meta")
    parser.add_argument("--narrative", nargs="*", default=[], help="Narrative text samples")
    args = parser.parse_args()

    engine = C402Engine()
    meta = MetaInput(
        meta_category=args.category,
        narratives=args.narrative,
        recent_launches=args.launches,
    )
    report = engine.analyze(meta)
    color = _COLORS.get(report.verdict, "")
    score = report.scores.final_score()

    print(f"\n{'─'*50}")
    print(f"  c402 Protocol — Meta Scan: {report.meta_category.upper()}")
    print(f"{'─'*50}")
    print(f"  Verdict: {color}{report.verdict.value}{_RESET}")
    print(f"  Score  : {score:.1f}/100")
    print(f"\n  {'Trend Velocity':<22} {_bar(report.scores.trend_velocity)} {report.scores.trend_velocity:.1f}")
    print(f"  {'Saturation Score':<22} {_bar(report.scores.saturation_score)} {report.scores.saturation_score:.1f}")
    print(f"  {'Sentiment Score':<22} {_bar(report.scores.sentiment_score)} {report.scores.sentiment_score:.1f}")
    print(f"  {'Novelty Score':<22} {_bar(report.scores.novelty_score)} {report.scores.novelty_score:.1f}")
    print(f"  {'Launch Window':<22} {_bar(report.scores.launch_window)} {report.scores.launch_window:.1f}")
    print(f"\n  {report.explanation}")
    if report.suggested_names:
        print(f"\n  Suggested Names  : {', '.join(report.suggested_names)}")
        print(f"  Suggested Tickers: {', '.join(report.suggested_tickers)}")
    print(f"{'─'*50}\n")
