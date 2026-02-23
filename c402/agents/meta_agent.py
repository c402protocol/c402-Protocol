from __future__ import annotations
import os

HYPE_KEYWORDS = {
    "moon", "ape", "wagmi", "gm", "based", "fud", "pump", "rip", "ser",
    "ngmi", "wen", "fomo", "chad", "alpha", "degen", "100x", "1000x",
    "gem", "banger", "cooked", "rugged", "send", "bullish", "bearish",
}

POSITIVE_KEYWORDS = {
    "community", "utility", "audit", "locked", "doxxed", "building",
    "roadmap", "partnership", "listed", "growing", "organic", "legit",
}

NEGATIVE_KEYWORDS = {
    "rug", "scam", "honeypot", "dump", "exit", "fake", "bot", "shill",
}

CATEGORY_KEYWORDS: dict[str, set[str]] = {
    "animals": {"dog", "cat", "pepe", "frog", "bird", "bear", "bull", "ape", "wolf", "fish"},
    "politics": {"trump", "biden", "maga", "vote", "president", "government", "party"},
    "gaming": {"game", "play", "nft", "pixel", "quest", "loot", "guild", "raid"},
    "anime": {"naruto", "goku", "waifu", "anime", "manga", "otaku", "shonen"},
    "tech": {"ai", "robot", "cyber", "neural", "quantum", "matrix", "node"},
    "crypto": {"satoshi", "nakamoto", "defi", "dao", "web3", "chain", "block"},
    "sports": {"ball", "score", "goal", "league", "team", "champion", "mvp"},
    "food": {"pizza", "burger", "taco", "degen", "cook", "baked", "toast"},
    "memes": {"wojak", "chad", "pepe", "doge", "boomer", "zoomer", "based"},
}


def _heuristic_score(narratives: list[str], meta_category: str) -> float:
    if not narratives:
        return 50.0
    tokens = " ".join(narratives).lower().split()
    total = len(tokens) or 1

    hype_count = sum(1 for t in tokens if t in HYPE_KEYWORDS)
    positive_count = sum(1 for t in tokens if t in POSITIVE_KEYWORDS)
    negative_count = sum(1 for t in tokens if t in NEGATIVE_KEYWORDS)
    category_words = CATEGORY_KEYWORDS.get(meta_category, set())
    category_count = sum(1 for t in tokens if t in category_words)

    noise_ratio = hype_count / total
    signal_boost = min(positive_count * 5, 25)
    neg_penalty = negative_count * 10
    category_boost = min(category_count * 8, 20)

    score = 60.0 - noise_ratio * 150 + signal_boost - neg_penalty + category_boost
    return max(0.0, min(100.0, score))


def _classify_category(narratives: list[str]) -> str:
    tokens = " ".join(narratives).lower().split()
    scores: dict[str, int] = {}
    for cat, keywords in CATEGORY_KEYWORDS.items():
        scores[cat] = sum(1 for t in tokens if t in keywords)
    return max(scores, key=lambda k: scores[k]) if any(scores.values()) else "unknown"


class MetaAgent:
    def __init__(self) -> None:
        self._api_key = os.environ.get("ANTHROPIC_API_KEY", "")

    def score(self, narratives: list[str], meta_category: str) -> float:
        if self._api_key:
            try:
                return self._claude_score(narratives, meta_category)
            except Exception:
                pass
        return _heuristic_score(narratives, meta_category)

    def classify(self, narratives: list[str]) -> str:
        if self._api_key:
            try:
                return self._claude_classify(narratives)
            except Exception:
                pass
        return _classify_category(narratives)

    def _claude_score(self, narratives: list[str], meta_category: str) -> float:
        import anthropic
        client = anthropic.Anthropic(api_key=self._api_key)
        text = "\n".join(narratives[:5])
        msg = client.messages.create(
            model="claude-haiku-4-5-20251001",
            max_tokens=64,
            messages=[{
                "role": "user",
                "content": (
                    f"Rate the sentiment and community quality of this Solana meme coin "
                    f"narrative for the '{meta_category}' meta category. "
                    f"Reply with only a number from 0 to 100.\n\nNarrative:\n{text}"
                ),
            }],
        )
        raw = msg.content[0].text.strip()
        return max(0.0, min(100.0, float("".join(c for c in raw if c.isdigit() or c == "."))))

    def _claude_classify(self, narratives: list[str]) -> str:
        import anthropic
        client = anthropic.Anthropic(api_key=self._api_key)
        text = "\n".join(narratives[:3])
        cats = ", ".join(CATEGORY_KEYWORDS.keys())
        msg = client.messages.create(
            model="claude-haiku-4-5-20251001",
            max_tokens=16,
            messages=[{
                "role": "user",
                "content": (
                    f"Classify this Solana meme coin narrative into one of: {cats}. "
                    f"Reply with only the category name.\n\n{text}"
                ),
            }],
        )
        result = msg.content[0].text.strip().lower()
        return result if result in CATEGORY_KEYWORDS else "unknown"
