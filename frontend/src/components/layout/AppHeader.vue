<script setup>
import { ref, onMounted, onUnmounted } from 'vue'

defineProps({
  title: { type: String, required: true },
})

const currentTime = ref('')
let timer

function updateTime() {
  currentTime.value = new Date().toLocaleString('zh-CN')
}

onMounted(() => {
  updateTime()
  timer = setInterval(updateTime, 1000)
})

onUnmounted(() => clearInterval(timer))
</script>

<template>
  <header class="header">
    <h2>{{ title }}</h2>
    <div class="header-actions">
      <span style="font-size:13px;color:var(--text3)">{{ currentTime }}</span>
    </div>
  </header>
</template>
