<script setup>
import { ref, onMounted } from 'vue'
import { api } from '../../api'
import { useNavigate } from '../../composables/useApp'
import { typeLabel } from '../../utils/helpers'

const navigate = useNavigate()
const stats = ref(null)
const exChart = ref([])
const qChart = ref([])

async function load() {
  const s = await api('/api/stats')
  stats.value = s

  const exData = await api('/api/exercises?size=999')
  if (exData?.data) {
    const cats = {}
    exData.data.forEach(e => { cats[e.category] = (cats[e.category] || 0) + 1 })
    const max = Math.max(...Object.values(cats), 1)
    exChart.value = Object.entries(cats).map(([k, v]) => ({
      label: k.slice(0, 3),
      title: `${k}: ${v}题`,
      height: (v / max) * 140,
    }))
  }

  const qData = await api('/api/questions?size=999')
  if (qData?.data) {
    const types = {}
    qData.data.forEach(q => { types[typeLabel(q.type)] = (types[typeLabel(q.type)] || 0) + 1 })
    const max = Math.max(...Object.values(types), 1)
    qChart.value = Object.entries(types).map(([k, v]) => ({
      label: k,
      title: `${k}: ${v}题`,
      height: (v / max) * 140,
    }))
  }
}

onMounted(load)
</script>

<template>
  <div v-if="stats" class="section active">
    <div class="stat-cards">
      <div class="stat-card">
        <div class="num">{{ stats.exercises.total }}</div>
        <div class="label">Python练习题</div>
        <div style="font-size:12px;color:var(--text3);margin-top:4px">
          编程题 {{ stats.exercises.programming }} | 选择题 {{ stats.exercises.choice }}
        </div>
      </div>
      <div class="stat-card">
        <div class="num">{{ stats.questions.total }}</div>
        <div class="label">测试题库题目</div>
        <div style="font-size:12px;color:var(--text3);margin-top:4px">
          主观题 {{ stats.questions.subjective }} | 客观题 {{ stats.questions.objective }}
        </div>
      </div>
      <div class="stat-card">
        <div class="num">{{ stats.projects.practice + stats.projects.course_design }}</div>
        <div class="label">实践项目</div>
        <div style="font-size:12px;color:var(--text3);margin-top:4px">
          实践 {{ stats.projects.practice }} | 课设 {{ stats.projects.course_design }}
        </div>
      </div>
      <div class="stat-card">
        <div class="num">{{ stats.selenium.videos }}</div>
        <div class="label">教学视频</div>
        <div style="font-size:12px;color:var(--text3);margin-top:4px">{{ stats.selenium.chapters }} 个章节</div>
      </div>
      <div class="stat-card">
        <div class="num">{{ stats.exams }}</div>
        <div class="label">考试数量</div>
      </div>
    </div>

    <div style="display:grid;grid-template-columns:1fr 1fr;gap:16px">
      <div class="card">
        <h3 class="section-title"><i class="ri-pie-chart-line" />Python练习分布</h3>
        <div class="bar-chart">
          <div v-for="bar in exChart" :key="bar.label" class="bar" :style="{ height: `${bar.height}px` }" :title="bar.title">
            <span class="bar-label">{{ bar.label }}</span>
          </div>
        </div>
      </div>
      <div class="card">
        <h3 class="section-title"><i class="ri-bar-chart-2-line" />测试题库分布</h3>
        <div class="bar-chart">
          <div v-for="bar in qChart" :key="bar.label" class="bar" :style="{ height: `${bar.height}px` }" :title="bar.title">
            <span class="bar-label">{{ bar.label }}</span>
          </div>
        </div>
      </div>
    </div>

    <div class="card" style="margin-top:16px">
      <h3 class="section-title"><i class="ri-rocket-2-line" />快速入口</h3>
      <div style="display:flex;gap:12px;flex-wrap:wrap;margin-top:8px">
        <button class="btn btn-primary btn-lg" @click="navigate('exercises')"><i class="ri-code-s-slash-line" /> Python练习</button>
        <button class="btn btn-success btn-lg" @click="navigate('projects')"><i class="ri-folder-chart-line" /> 实践项目</button>
        <button class="btn btn-outline btn-lg" @click="navigate('questions')"><i class="ri-questionnaire-line" /> 测试题库</button>
        <button class="btn btn-outline btn-lg" @click="navigate('selenium')"><i class="ri-robot-2-line" /> Selenium课程</button>
        <button class="btn btn-outline btn-lg" @click="navigate('ide')"><i class="ri-terminal-box-line" /> 云端编程</button>
        <button class="btn btn-outline btn-lg" @click="navigate('exams')"><i class="ri-file-list-3-line" /> 考试管理</button>
      </div>
    </div>
  </div>
</template>
