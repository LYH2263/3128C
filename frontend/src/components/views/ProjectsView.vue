<script setup>
import { ref, onMounted } from 'vue'
import { api } from '../../api'
import ModalDialog from '../common/ModalDialog.vue'

const data = ref(null)
const modal = ref({ show: false, project: null })

async function load() {
  data.value = await api('/api/projects')
}

async function openProject(id) {
  modal.value.project = await api(`/api/projects/${id}`)
  modal.value.show = true
}

onMounted(load)
</script>

<template>
  <div v-if="data" class="section active">
    <h3 class="section-title"><i class="ri-flask-line" />实践项目 ({{ data.practice.length }}个)</h3>
    <div class="cards-grid">
      <div v-for="p in data.practice" :key="p.id" class="project-card" @click="openProject(p.id)">
        <div class="p-domain">{{ p.domain }}{{ p.is_pygame ? ' 🎮' : '' }}</div>
        <div class="p-title">{{ p.title }}</div>
        <div class="p-desc">{{ p.description }}</div>
        <div class="p-tech"><span v-for="t in p.tech" :key="t" class="tag tag-primary">{{ t }}</span></div>
      </div>
    </div>

    <h3 class="section-title" style="margin-top:32px"><i class="ri-lightbulb-flash-line" />课程设计项目 ({{ data.course_design.length }}个)</h3>
    <div class="cards-grid">
      <div v-for="p in data.course_design" :key="p.id" class="project-card" @click="openProject(p.id)">
        <div class="p-domain">{{ p.domain }}{{ p.is_pygame ? ' 🎮' : '' }}</div>
        <div class="p-title">{{ p.title }}</div>
        <div class="p-desc">{{ p.description }}</div>
        <div class="p-tech"><span v-for="t in p.tech" :key="t" class="tag tag-primary">{{ t }}</span></div>
      </div>
    </div>

    <ModalDialog
      v-if="modal.project"
      :show="modal.show"
      :title="modal.project.title"
      modal-class="modal-lg"
      @close="modal.show = false"
    >
      <div class="p-domain" style="margin-bottom:12px">
        {{ modal.project.domain }}{{ modal.project.is_pygame ? ' | Pygame项目' : '' }}
      </div>
      <p style="line-height:1.8;color:var(--text2);margin-bottom:16px">{{ modal.project.description }}</p>
      <h4 style="margin-bottom:8px">技术栈</h4>
      <div style="display:flex;gap:6px;flex-wrap:wrap;margin-bottom:16px">
        <span v-for="t in modal.project.tech" :key="t" class="tag tag-primary">{{ t }}</span>
      </div>
      <h4 style="margin-bottom:8px">功能需求</h4>
      <ul style="padding-left:20px;color:var(--text2);line-height:2">
        <li v-for="r in modal.project.requirements" :key="r">{{ r }}</li>
      </ul>
      <template #footer>
        <button class="btn btn-primary" @click="modal.show = false">关闭</button>
      </template>
    </ModalDialog>
  </div>
</template>
