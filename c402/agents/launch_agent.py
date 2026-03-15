from __future__ import annotations
from c402.models import MetaInput, MetaScores, LaunchVerdict

NAME_BANKS: dict[str, list[str]] = {
    "animals": ["MoonDog", "ChadCat", "BasedFrog", "AlphaWolf", "DegenfishAI"],
    "politics": ["CapitolApe", "VoteCoin", "MagaMoon", "FreedomToken", "DegenDemocrat"],
    "gaming": ["LootMoon", "QuestApe", "RaidToken", "GuildCoin", "PixelDegen"],
    "anime": ["WaifuMoon", "NarutoInu", "GokuPepe", "OtakuCoin", "ShonenApe"],
    "tech": ["AIApe", "CyberMoon", "NeuralCoin", "QuantumDegen", "NodeFi"],
    "crypto": ["SatoshiApe", "DefiMoon", "Web3Pepe", "DaoToken", "ChainDegen"],
    "sports": ["GoalMoon", "ChampApe", "MVPCoin", "LeagueDegen", "ScoreFi"],
    "food": ["PizzaMoon", "BurgerApe", "TacoToken", "BasedBaker", "DegenChef"],
    "memes": ["WojakMoon", "ChadApe", "PepeCoin", "BasedBoomer", "ZoomerFi"],
    "unknown": ["MetaMoon", "C402Ape", "LaunchToken", "SyncDegen", "PumpFi"],
}

TICKER_BANKS: dict[str, list[str]] = {
    "animals": ["MDOG", "CCAT", "BFROG", "AWOLF", "DFISH"],
    "politics": ["CAPE", "VOTE", "MAGA", "FREE", "DDMCRT"],
    "gaming": ["LOOT", "QEST", "RAID", "GUILD", "PIXEL"],
    "anime": ["WAIF", "NRTO", "GOKU", "OTKU", "SHNN"],
    "tech": ["AIAPE", "CYBR", "NRAL", "QNTM", "NODE"],
    "crypto": ["SAPE", "DEFI", "W3PE", "DAOT", "CHAIN"],
    "sports": ["GOAL", "CHMP", "MVP", "LGE", "SCRE"],
    "food": ["PIZZA", "BRGR", "TACO", "BKRD", "CHEF"],
    "memes": ["WOJK", "CHAD", "PEPE", "BOOMR", "ZMFI"],
    "unknown": ["META", "C402", "LNCH", "SYNC", "PUMP"],
}


class LaunchAgent:
    def suggest(self, meta_input: MetaInput, scores: MetaScores) -> tuple[list[str], list[str]]:
        cat = meta_input.meta_category
        names = NAME_BANKS.get(cat, NAME_BANKS["unknown"])
        tickers = TICKER_BANKS.get(cat, TICKER_BANKS["unknown"])

        final = scores.final_score()
        if final >= 70:
            return names[:3], tickers[:3]
        elif final >= 40:
            return names[:2], tickers[:2]
        else:
            return names[:1], tickers[:1]

    def explain(self, scores: MetaScores, verdict: LaunchVerdict) -> str:
        messages = {
            LaunchVerdict.LAUNCH: "Meta is hot and uncrowded. Perfect launch window. Move now.",
            LaunchVerdict.PRIME: "Strong meta signal. Early movers are winning. Act fast.",
            LaunchVerdict.BUILDING: "Meta is forming. You have early mover advantage if you launch now.",
            LaunchVerdict.WAIT: "Meta exists but timing is off. Monitor and re-check in 24-48h.",
            LaunchVerdict.SATURATED: "Too many launches in this meta. Most will fail. Find a new angle.",
            LaunchVerdict.DEAD: "Meta is dying or dead. Do not launch here.",
        }
        base = messages[verdict]
        weakest = scores.weakest()
        if scores.final_score() < 70:
            labels = {
                "trend_velocity": "trend growth",
                "saturation_score": "market space",
                "sentiment_score": "community sentiment",
                "novelty_score": "meta freshness",
                "launch_window": "launch timing",
            }
            base += f" Weakest signal: {labels.get(weakest, weakest)}."
        return base
