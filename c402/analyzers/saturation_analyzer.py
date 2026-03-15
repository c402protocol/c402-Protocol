from __future__ import annotations

SATURATION_THRESHOLDS = {
    "low": 5,
    "medium": 15,
    "high": 30,
    "extreme": 50,
}


class SaturationAnalyzer:
    def analyze(self, recent_launches: int, market_dominance: float = 0.0) -> float:
        if recent_launches <= SATURATION_THRESHOLDS["low"]:
            base = 90.0
        elif recent_launches <= SATURATION_THRESHOLDS["medium"]:
            base = 70.0 - (recent_launches - SATURATION_THRESHOLDS["low"]) * 2.0
        elif recent_launches <= SATURATION_THRESHOLDS["high"]:
            base = 50.0 - (recent_launches - SATURATION_THRESHOLDS["medium"]) * 1.5
        elif recent_launches <= SATURATION_THRESHOLDS["extreme"]:
            base = 25.0 - (recent_launches - SATURATION_THRESHOLDS["high"]) * 0.5
        else:
            base = 10.0

        dominance_penalty = min(market_dominance * 30, 20.0)
        return max(0.0, min(100.0, base - dominance_penalty))
