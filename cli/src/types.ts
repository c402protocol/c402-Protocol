export type LaunchVerdict = "LAUNCH" | "PRIME" | "BUILDING" | "WAIT" | "SATURATED" | "DEAD";

export interface MetaScores {
  trend_velocity: number;
  saturation_score: number;
  sentiment_score: number;
  novelty_score: number;
  launch_window: number;
}

export interface LaunchReport {
  meta_category: string;
  scores: MetaScores;
  verdict: LaunchVerdict;
  explanation: string;
  suggested_names: string[];
  suggested_tickers: string[];
  final_score: number;
}
