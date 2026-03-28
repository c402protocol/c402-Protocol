<template>
  <div class="meta-input">
    <h2>Scan a Meta</h2>
    <div class="fields">
      <select v-model="category">
        <option v-for="c in categories" :key="c" :value="c">{{ c }}</option>
      </select>
      <input type="number" v-model.number="launches" placeholder="Recent launches in meta" min="0" />
      <textarea v-model="narrative" placeholder="Paste narrative / community text here..." rows="3" />
      <button :disabled="loading" @click="emit('scan', { category, launches, narrative })">
        {{ loading ? "Scanning..." : "Run Meta Scan" }}
      </button>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref } from "vue";

defineProps<{ loading: boolean }>();
const emit = defineEmits<{ scan: [payload: { category: string; launches: number; narrative: string }] }>();

const categories = ["animals","politics","gaming","anime","tech","crypto","sports","food","memes","unknown"];
const category = ref("animals");
const launches = ref(0);
const narrative = ref("");
</script>

<style scoped>
.meta-input { background: #111; border: 1px solid #222; border-radius: 12px; padding: 24px; margin-bottom: 24px; }
h2 { font-size: 1rem; font-weight: 600; margin-bottom: 16px; color: #aaa; text-transform: uppercase; letter-spacing: .08em; }
.fields { display: flex; flex-direction: column; gap: 12px; }
select, input, textarea { background: #0a0a0b; border: 1px solid #2a2a2a; border-radius: 8px; padding: 10px 14px; color: #e8e8e8; font-size: 0.9rem; outline: none; }
textarea { resize: vertical; }
button { background: #22c55e; color: #000; font-weight: 700; border: none; border-radius: 8px; padding: 12px; cursor: pointer; font-size: 0.9rem; transition: opacity .2s; }
button:disabled { opacity: .5; cursor: not-allowed; }
</style>
