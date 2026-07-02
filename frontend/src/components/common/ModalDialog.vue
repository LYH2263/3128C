<script setup>
defineProps({
  show: Boolean,
  title: String,
  modalClass: { type: String, default: '' },
})
defineEmits(['close'])
</script>

<template>
  <div v-if="show" class="modal-overlay show" @click.self="$emit('close')">
    <div :class="['modal', modalClass]">
      <div class="modal-header">
        <h3>{{ title }}</h3>
        <button class="modal-close" @click="$emit('close')">&times;</button>
      </div>
      <div class="modal-body">
        <slot />
      </div>
      <div v-if="$slots.footer" class="modal-footer">
        <slot name="footer" />
      </div>
    </div>
  </div>
</template>
