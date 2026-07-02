<script setup>
import { computed } from 'vue'

const props = defineProps({
  total: { type: Number, required: true },
  size: { type: Number, default: 20 },
  current: { type: Number, required: true },
})
defineEmits(['change'])

const pages = computed(() => Math.ceil(props.total / props.size))
const pageNumbers = computed(() => {
  const start = Math.max(1, props.current - 3)
  const end = Math.min(pages.value, props.current + 3)
  return Array.from({ length: end - start + 1 }, (_, i) => start + i)
})
</script>

<template>
  <div v-if="pages > 1" class="pagination">
    <button v-if="current > 1" class="page-btn" @click="$emit('change', current - 1)">‹</button>
    <button
      v-for="p in pageNumbers"
      :key="p"
      :class="['page-btn', { active: p === current }]"
      @click="$emit('change', p)"
    >
      {{ p }}
    </button>
    <button v-if="current < pages" class="page-btn" @click="$emit('change', current + 1)">›</button>
    <span style="padding:6px 12px;font-size:12px;color:var(--text3)">共{{ total }}条</span>
  </div>
</template>
