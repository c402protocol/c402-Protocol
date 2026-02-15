from __future__ import annotations

STALE_PATTERNS = {
    "dog", "inu", "elon", "shib", "doge", "moon", "safe", "baby",
    "mini", "micro", "super", "hyper", "ultra", "mega", "giga",
}

FRESH_SIGNALS = {
    "ai", "agent", "protocol", "sync", "oracle", "network", "matrix",
    "neural", "quantum", "dimension", "genesis", "prime", "catalyst",
}


class NoveltyAnalyzer:
    def analyze(self, category: str, narratives: list[str]) -> float:
        if not narratives:
            return 50.0

        tokens = " ".join(narratives).lower().split()
        total = len(tokens) or 1

        stale_count = sum(1 for t in tokens if t in STALE_PATTERNS)
        fresh_count = sum(1 for t in tokens if t in FRESH_SIGNALS)

        stale_penalty = min(stale_count / total * 200, 40.0)
        fresh_boost = min(fresh_count * 6, 25.0)

        category_penalty = 0.0
        overused = {"animals", "politics"}
        if category in overused:
            category_penalty = 10.0

        score = 65.0 - stale_penalty + fresh_boost - category_penalty
        return max(0.0, min(100.0, score))
