<script setup>
import { ref, onMounted } from 'vue'
import { api } from '../../api'
import VideoPlayerModal from '../selenium/VideoPlayerModal.vue'

const data = ref(null)
const tab = ref('syllabus')
const openChapters = ref({})
const activeVideo = ref(null)

async function load() {
  data.value = await api('/api/selenium')
}

function toggleChapter(ch) {
  openChapters.value[ch] = !openChapters.value[ch]
}

onMounted(load)
</script>

<template>
  <div v-if="data" class="section active">
    <div class="tabs">
      <button :class="['tab-btn', { active: tab === 'syllabus' }]" @click="tab = 'syllabus'">课程大纲</button>
      <button :class="['tab-btn', { active: tab === 'videos' }]" @click="tab = 'videos'">教学视频 ({{ data.videos.length }})</button>
    </div>

    <div v-show="tab === 'syllabus'">
      <div
        v-for="ch in data.syllabus"
        :key="ch.chapter"
        :class="['syllabus-item', { open: openChapters[ch.chapter] }]"
        @click="toggleChapter(ch.chapter)"
      >
        <div class="syllabus-header">
          <span class="ch-num">第{{ ch.chapter }}章</span>
          <span class="ch-title">{{ ch.title }}</span>
          <i class="ri-arrow-down-s-line ch-arrow" />
        </div>
        <ul class="syllabus-sections">
          <li v-for="s in ch.sections" :key="s">{{ s }}</li>
        </ul>
      </div>
    </div>

    <div v-show="tab === 'videos'">
      <div class="cards-grid">
        <div v-for="v in data.videos" :key="v.id" class="video-card" @click="activeVideo = v">
          <div class="play-icon"><i class="ri-play-fill" /></div>
          <div>
            <div class="v-title">{{ v.title }}</div>
            <div class="v-meta">第{{ v.chapter }}章 | {{ v.duration }}</div>
          </div>
        </div>
      </div>
    </div>

    <VideoPlayerModal v-if="activeVideo" :video="activeVideo" @close="activeVideo = null" />
  </div>
</template>
