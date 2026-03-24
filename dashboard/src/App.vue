<template>
  <div class="app">
    <header>
      <h1>c402 Protocol</h1>
      <p class="sub">AI Meta Detector &amp; PumpFun Launchpad Advisor</p>
    </header>
    <main>
      <MetaInput @scan="onScan" :loading="loading" />
      <LaunchCard v-if="report" :report="report" />
    </main>
  </div>
</template>

<script setup lang="ts">
import { ref } from "vue";
import MetaInput from "./MetaInput.vue";
import LaunchCard from "./LaunchCard.vue";
import type { LaunchReport } from "./types";

const loading = ref(false);
const report = ref<LaunchReport | null>(null);

async function onScan(payload: { category: string; launches: number; narrative: string }) {
  loading.value = true;
  try {
    const res = await fetch("/api/analyze", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });
    report.value = await res.json();
  } finally {
    loading.value = false;
  }
}
</script>

<style>
* { box-sizing: border-box; margin: 0; padding: 0; }
body { background: #0a0a0b; color: #e8e8e8; font-family: 'Inter', sans-serif; }
.app { max-width: 860px; margin: 0 auto; padding: 40px 20px; }
header { text-align: center; margin-bottom: 40px; }
h1 { font-size: 2rem; font-weight: 700; letter-spacing: -0.02em; color: #fff; }
.sub { color: #666; margin-top: 6px; font-size: 0.95rem; }
</style>
