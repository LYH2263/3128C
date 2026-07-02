<script setup>
defineProps({
  toasts: { type: Array, required: true },
})
const icons = {
  success: 'ri-check-line',
  error: 'ri-error-warning-line',
  warning: 'ri-alert-line',
  info: 'ri-information-line',
}
</script>

<template>
  <div class="toast-container">
    <div
      v-for="t in toasts"
      :key="t.id"
      :class="['toast', `toast-${t.type}`]"
    >
      <i :class="icons[t.type] || icons.info" />
      <span>{{ t.msg }}</span>
      <span class="toast-close" @click="t.remove()">&times;</span>
    </div>
  </div>
</template>
