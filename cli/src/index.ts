import { execSync } from "child_process";
import type { LaunchReport, LaunchVerdict } from "./types";

const VERDICT_COLORS: Record<LaunchVerdict, string> = {
  LAUNCH: "\x1b[92m",
  PRIME: "\x1b[32m",
  BUILDING: "\x1b[33m",
  WAIT: "\x1b[93m",
  SATURATED: "\x1b[91m",
  DEAD: "\x1b[90m",
};
const RESET = "\x1b[0m";

function bar(value: number, width = 20): string {
  const filled = Math.round((value / 100) * width);
  return "█".repeat(filled) + "░".repeat(width - filled);
}

function runPython(category: string, launches: number, narratives: string[]): LaunchReport {
  const narArgs = narratives.map((n) => `"${n.replace(/"/g, '\\"')}"`).join(" ");
  const cmd = `python3 -c "
import json, sys
from c402.engine import C402Engine
from c402.models import MetaInput
engine = C402Engine()
meta = MetaInput(
    meta_category='${category}',
    narratives=${JSON.stringify(narratives)},
    recent_launches=${launches},
)
r = engine.analyze(meta)
print(json.dumps({
    'meta_category': r.meta_category,
    'verdict': r.verdict.value,
    'explanation': r.explanation,
    'suggested_names': r.suggested_names,
    'suggested_tickers': r.suggested_tickers,
    'final_score': round(r.scores.final_score(), 2),
    'scores': {
        'trend_velocity': r.scores.trend_velocity,
        'saturation_score': r.scores.saturation_score,
        'sentiment_score': r.scores.sentiment_score,
        'novelty_score': r.scores.novelty_score,
        'launch_window': r.scores.launch_window,
    }
}))
"`;
  const out = execSync(cmd, { encoding: "utf-8" });
  return JSON.parse(out.trim());
}

function render(report: LaunchReport): void {
  const color = VERDICT_COLORS[report.verdict] ?? "";
  const s = report.scores;
  console.log(`\n${"─".repeat(52)}`);
  console.log(`  c402 Protocol — Meta Scan: ${report.meta_category.toUpperCase()}`);
  console.log(`${"─".repeat(52)}`);
  console.log(`  Verdict : ${color}${report.verdict}${RESET}`);
  console.log(`  Score   : ${report.final_score.toFixed(1)}/100`);
  console.log();
  console.log(`  ${"Trend Velocity".padEnd(22)} ${bar(s.trend_velocity)} ${s.trend_velocity.toFixed(1)}`);
  console.log(`  ${"Saturation Score".padEnd(22)} ${bar(s.saturation_score)} ${s.saturation_score.toFixed(1)}`);
  console.log(`  ${"Sentiment Score".padEnd(22)} ${bar(s.sentiment_score)} ${s.sentiment_score.toFixed(1)}`);
  console.log(`  ${"Novelty Score".padEnd(22)} ${bar(s.novelty_score)} ${s.novelty_score.toFixed(1)}`);
  console.log(`  ${"Launch Window".padEnd(22)} ${bar(s.launch_window)} ${s.launch_window.toFixed(1)}`);
  console.log();
  console.log(`  ${report.explanation}`);
  if (report.suggested_names.length) {
    console.log(`\n  Suggested Names  : ${report.suggested_names.join(", ")}`);
    console.log(`  Suggested Tickers: ${report.suggested_tickers.join(", ")}`);
  }
  console.log(`${"─".repeat(52)}\n`);
}

const args = process.argv.slice(2);
const category = args[0] ?? "unknown";
const launches = parseInt(args.find((a) => a.startsWith("--launches="))?.split("=")[1] ?? "0");
const narratives = args.filter((a) => !a.startsWith("--") && a !== category);

const report = runPython(category, launches, narratives);
render(report);
