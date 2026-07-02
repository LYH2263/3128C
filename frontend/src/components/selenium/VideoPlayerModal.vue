<script setup>
import { ref, computed, onUnmounted } from 'vue'
import { useToast } from '../../composables/useApp'
import { fmtTime } from '../../utils/helpers'
import { getVideoOutline, parseVideoDuration } from '../../utils/videoOutlines'
import ModalDialog from '../common/ModalDialog.vue'

const props = defineProps({
  video: { type: Object, required: true },
})
const emit = defineEmits(['close'])

const toast = useToast()
const playing = ref(false)
const progress = ref(0)
const speed = ref(1)
const volume = ref(80)
let timer = null

const duration = computed(() => parseVideoDuration(props.video.duration))
const outline = computed(() => getVideoOutline(props.video.title))
const currentSection = computed(() => {
  if (!outline.value.length) return 0
  const secLen = duration.value / outline.value.length
  return Math.min(Math.floor(progress.value / secLen), outline.value.length - 1)
})

function updateUI() {
  /* reactive bindings handle UI */
}

function togglePlay() {
  playing.value = !playing.value
  if (playing.value) {
    timer = setInterval(() => {
      progress.value += speed.value
      if (progress.value >= duration.value) {
        progress.value = duration.value
        stopTimer()
        playing.value = false
        toast('视频播放完毕', 'success')
      }
    }, 1000)
  } else {
    stopTimer()
  }
}

function stopTimer() {
  if (timer) {
    clearInterval(timer)
    timer = null
  }
}

function seek(v) {
  progress.value = parseInt(v)
}

function skip(s) {
  progress.value = Math.max(0, Math.min(duration.value, progress.value + s))
}

function jumpToSection(i) {
  progress.value = Math.floor((duration.value / outline.value.length) * i)
  if (!playing.value) togglePlay()
}

function close() {
  playing.value = false
  stopTimer()
  emit('close')
}

onUnmounted(stopTimer)
</script>

<template>
  <ModalDialog :show="true" :title="video.title" modal-class="modal-lg" @close="close">
    <div style="display:flex;gap:16px;flex-wrap:wrap">
      <div style="flex:1;min-width:400px">
        <div
          style="background:#000;border-radius:10px;overflow:hidden;position:relative;aspect-ratio:16/9;display:flex;align-items:center;justify-content:center;cursor:pointer"
          @click="togglePlay"
        >
          <div style="width:100%;height:100%;display:flex;flex-direction:column;align-items:center;justify-content:center;background:linear-gradient(135deg,#1a1a2e,#16213e)">
            <i class="ri-video-line" style="font-size:48px;color:var(--primary-light);opacity:0.5" />
            <p style="color:var(--text2);margin-top:8px;font-size:14px">{{ video.title }}</p>
            <p style="color:var(--text3);font-size:12px;margin-top:4px">第{{ video.id }}讲</p>
          </div>
          <div :style="{ position:'absolute', inset:0, display:'flex', alignItems:'center', justifyContent:'center', background:'rgba(0,0,0,0.3)', opacity: playing ? 0 : 1, pointerEvents: playing ? 'none' : 'auto' }">
            <div style="width:64px;height:64px;border-radius:50%;background:rgba(108,92,231,0.9);display:flex;align-items:center;justify-content:center;box-shadow:0 4px 20px rgba(0,0,0,0.4)">
              <i :class="playing ? 'ri-pause-fill' : 'ri-play-fill'" style="font-size:28px;color:#fff;margin-left:3px" />
            </div>
          </div>
        </div>
        <div style="background:var(--bg);border-radius:0 0 10px 10px;padding:8px 12px">
          <input v-model="progress" type="range" min="0" :max="duration" style="width:100%;accent-color:var(--primary);height:4px;cursor:pointer" @input="seek($event.target.value)">
          <div style="display:flex;align-items:center;justify-content:space-between;margin-top:6px">
            <div style="display:flex;align-items:center;gap:8px">
              <button class="btn btn-sm btn-outline" style="width:32px;height:32px;padding:0" @click="togglePlay">
                <i :class="playing ? 'ri-pause-fill' : 'ri-play-fill'" />
              </button>
              <button class="btn btn-sm btn-outline" style="width:32px;height:32px;padding:0" @click="skip(-10)"><i class="ri-replay-10-line" /></button>
              <button class="btn btn-sm btn-outline" style="width:32px;height:32px;padding:0" @click="skip(10)"><i class="ri-forward-10-line" /></button>
              <span style="font-size:12px;color:var(--text3);font-family:monospace">{{ fmtTime(progress) }} / {{ fmtTime(duration) }}</span>
            </div>
            <div style="display:flex;align-items:center;gap:8px">
              <i class="ri-volume-up-line" style="color:var(--text3);font-size:16px" />
              <input v-model="volume" type="range" min="0" max="100" style="width:60px;accent-color:var(--primary);height:3px">
              <select v-model="speed" class="select" style="width:auto;padding:4px 8px;font-size:11px;min-width:auto;background-image:none">
                <option :value="0.5">0.5x</option>
                <option :value="0.75">0.75x</option>
                <option :value="1">1.0x</option>
                <option :value="1.25">1.25x</option>
                <option :value="1.5">1.5x</option>
                <option :value="2">2.0x</option>
              </select>
            </div>
          </div>
        </div>
      </div>
      <div style="width:240px;flex-shrink:0">
        <h4 style="margin-bottom:8px;font-size:14px;color:var(--text2)"><i class="ri-list-ordered" /> 课程目录</h4>
        <div style="max-height:340px;overflow-y:auto;display:flex;flex-direction:column;gap:4px">
          <div
            v-for="(s, i) in outline"
            :key="i"
            class="video-outline-item"
            :style="{ padding:'8px 10px', background: i === currentSection ? 'rgba(108,92,231,0.15)' : 'var(--bg)', borderRadius:'6px', fontSize:'12px', color: i === currentSection ? 'var(--primary-light)' : 'var(--text2)', cursor:'pointer', display:'flex', alignItems:'center', gap:'6px' }"
            @click="jumpToSection(i)"
          >
            <span style="color:var(--primary-light);font-weight:600;min-width:18px">{{ i + 1 }}.</span>{{ s }}
          </div>
        </div>
      </div>
    </div>
    <template #footer>
      <button class="btn btn-primary" @click="close">关闭</button>
    </template>
  </ModalDialog>
</template>
