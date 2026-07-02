<script setup>
import { ref, computed, provide, onMounted } from 'vue'
import { api } from './api'
import { SECTION_TITLES } from './utils/helpers'
import AppSidebar from './components/layout/AppSidebar.vue'
import AppHeader from './components/layout/AppHeader.vue'
import ToastContainer from './components/common/ToastContainer.vue'
import DashboardView from './components/views/DashboardView.vue'
import ExercisesView from './components/views/ExercisesView.vue'
import ProjectsView from './components/views/ProjectsView.vue'
import QuestionsView from './components/views/QuestionsView.vue'
import SeleniumView from './components/views/SeleniumView.vue'
import IdeView from './components/views/IdeView.vue'
import ExamsView from './components/views/ExamsView.vue'

const currentSection = ref('dashboard')
const sidebarStats = ref(null)
const toasts = ref([])

const pageTitle = computed(() => SECTION_TITLES[currentSection.value] || currentSection.value)

const views = {
  dashboard: DashboardView,
  exercises: ExercisesView,
  projects: ProjectsView,
  questions: QuestionsView,
  selenium: SeleniumView,
  ide: IdeView,
  exams: ExamsView,
}

function toast(msg, type = 'info', dur = 3000) {
  const item = {
    id: Date.now() + Math.random(),
    msg,
    type,
    remove() {
      toasts.value = toasts.value.filter(t => t.id !== item.id)
    },
  }
  toasts.value.push(item)
  setTimeout(() => item.remove(), dur)
}

function navigate(section) {
  currentSection.value = section
}

provide('toast', toast)
provide('navigate', navigate)

async function loadSidebarStats() {
  try {
    const s = await api('/api/stats')
    sidebarStats.value = {
      exercises: s.exercises.total,
      questions: s.questions.total,
      projects: s.projects.practice + s.projects.course_design,
    }
  } catch {
    /* ignore */
  }
}

onMounted(loadSidebarStats)
provide('refreshSidebarStats', loadSidebarStats)
</script>

<template>
  <ToastContainer :toasts="toasts" />
  <AppSidebar :current="currentSection" :stats="sidebarStats" @navigate="navigate" />
  <div class="main">
    <AppHeader :title="pageTitle" />
    <div class="content">
      <component :is="views[currentSection]" />
    </div>
  </div>
</template>
