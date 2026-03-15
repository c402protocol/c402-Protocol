from __future__ import annotations
import statistics


class TrendAnalyzer:
    def analyze(self, mentions: list[float]) -> float:
        if len(mentions) < 2:
            return 50.0

        first = mentions[0] or 1.0
        latest = mentions[-1]
        growth_rate = (latest - first) / first * 100
        growth_score = min(max(growth_rate, 0.0), 100.0)

        if len(mentions) >= 3:
            mean_val = statistics.mean(mentions)
            stdev = statistics.stdev(mentions) if len(mentions) > 1 else 0.0
            cv = stdev / (mean_val or 1.0)
            consistency = max(0.0, 100.0 - cv * 100)
        else:
            consistency = 60.0

        return max(0.0, min(100.0, growth_score * 0.65 + consistency * 0.35))
