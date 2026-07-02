<script setup>
defineProps({
  current: { type: String, required: true },
  stats: { type: Object, default: null },
})
defineEmits(['navigate'])

const items = [
  { id: 'dashboard', icon: 'ri-dashboard-3-line', label: '数据概览' },
  { id: 'exercises', icon: 'ri-code-s-slash-line', label: 'Python练习' },
  { id: 'projects', icon: 'ri-folder-chart-line', label: '实践项目' },
  { id: 'questions', icon: 'ri-questionnaire-line', label: '测试题库' },
  { id: 'selenium', icon: 'ri-robot-2-line', label: 'Selenium课程' },
  { id: 'ide', icon: 'ri-terminal-box-line', label: '云端编程' },
  { id: 'exams', icon: 'ri-file-list-3-line', label: '考试管理' },
]
</script>

<template>
  <aside class="sidebar">
    <div class="sidebar-logo">
      <h1><i class="ri-graduation-cap-fill" /> 智慧教学平台</h1>
      <p>Smart Teaching Platform</p>
    </div>
    <nav class="sidebar-nav">
      <div
        v-for="item in items"
        :key="item.id"
        :class="['nav-item', { active: current === item.id }]"
        @click="$emit('navigate', item.id)"
      >
        <i :class="item.icon" /><span>{{ item.label }}</span>
      </div>
    </nav>
    <div v-if="stats" class="sidebar-stats">
      <div class="stat-row"><span>练习题</span><span class="stat-val">{{ stats.exercises }}道</span></div>
      <div class="stat-row"><span>测试题</span><span class="stat-val">{{ stats.questions }}道</span></div>
      <div class="stat-row"><span>项目</span><span class="stat-val">{{ stats.projects }}个</span></div>
    </div>
  </aside>
</template>
