<template>
  <div class="launch-card">
    <div class="verdict-row">
      <span class="label">Verdict</span>
      <span class="verdict" :class="report.verdict.toLowerCase()">{{ report.verdict }}</span>
      <span class="score">{{ finalScore.toFixed(1) }}<span class="denom">/100</span></span>
    </div>
    <p class="explanation">{{ report.explanation }}</p>
    <div class="metrics">
      <div v-for="(val, key) in report.scores" :key="key" class="metric">
        <span class="mname">{{ labels[key] }}</span>
        <div class="bar-track"><div class="bar-fill" :style="{ width: val + '%' }" /></div>
        <span class="mval">{{ val.toFixed(1) }}</span>
      </div>
    </div>
    <div v-if="report.suggested_names.length" class="suggestions">
      <div><span class="slabel">Names</span> {{ report.suggested_names.join(" · ") }}</div>
      <div><span class="slabel">Tickers</span> {{ report.suggested_tickers.join(" · ") }}</div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed } from "vue";
import type { LaunchReport } from "./types";

const props = defineProps<{ report: LaunchReport }>();
const finalScore = computed(() => {
  const s = props.report.scores;
  return s.trend_velocity*0.30 + s.saturation_score*0.25 + s.sentiment_score*0.20 + s.novelty_score*0.15 + s.launch_window*0.10;
});
const labels: Record<string, string> = {
  trend_velocity: "Trend Velocity",
  saturation_score: "Saturation",
  sentiment_score: "Sentiment",
  novelty_score: "Novelty",
  launch_window: "Launch Window",
};
</script>

<style scoped>
.launch-card { background: #111; border: 1px solid #222; border-radius: 12px; padding: 24px; }
.verdict-row { display: flex; align-items: center; gap: 12px; margin-bottom: 12px; }
.label { color: #555; font-size: .8rem; text-transform: uppercase; letter-spacing: .08em; }
.verdict { font-weight: 800; font-size: 1.4rem; letter-spacing: .06em; }
.verdict.launch { color: #22c55e; }
.verdict.prime { color: #4ade80; }
.verdict.building { color: #facc15; }
.verdict.wait { color: #fb923c; }
.verdict.saturated { color: #f87171; }
.verdict.dead { color: #555; }
.score { margin-left: auto; font-size: 1.6rem; font-weight: 700; color: #fff; }
.denom { font-size: .9rem; color: #555; }
.explanation { color: #999; font-size: .9rem; margin-bottom: 20px; line-height: 1.5; }
.metrics { display: flex; flex-direction: column; gap: 8px; margin-bottom: 20px; }
.metric { display: grid; grid-template-columns: 140px 1fr 40px; align-items: center; gap: 12px; }
.mname { font-size: .8rem; color: #666; }
.bar-track { height: 4px; background: #1e1e1e; border-radius: 4px; overflow: hidden; }
.bar-fill { height: 100%; background: #22c55e; border-radius: 4px; transition: width .4s; }
.mval { font-size: .8rem; color: #aaa; text-align: right; }
.suggestions { border-top: 1px solid #1e1e1e; padding-top: 16px; display: flex; flex-direction: column; gap: 6px; }
.slabel { color: #555; font-size: .75rem; text-transform: uppercase; letter-spacing: .08em; margin-right: 8px; }
</style>
