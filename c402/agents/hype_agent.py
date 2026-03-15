from __future__ import annotations
import statistics


class HypeAgent:
    def score(self, social_mentions: list[float]) -> float:
        if len(social_mentions) < 2:
            return 50.0

        first = social_mentions[0] or 1.0
        latest = social_mentions[-1]
        growth_rate = (latest - first) / first * 100
        growth_score = min(growth_rate, 100.0)

        if len(social_mentions) >= 3:
            diffs = [abs(social_mentions[i] - social_mentions[i - 1]) for i in range(1, len(social_mentions))]
            mean_diff = statistics.mean(diffs) or 1.0
            peak = max(social_mentions)
            spike_ratio = (peak - statistics.mean(social_mentions)) / mean_diff
            decay_resistance = max(0.0, 100.0 - spike_ratio * 10)
        else:
            decay_resistance = 60.0

        return max(0.0, min(100.0, growth_score * 0.6 + decay_resistance * 0.4))
