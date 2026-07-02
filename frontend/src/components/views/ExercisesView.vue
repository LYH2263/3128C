<script setup>
import { ref, onMounted } from 'vue'
import { api } from '../../api'
import { useToast } from '../../composables/useApp'
import { diffTagClass } from '../../utils/helpers'
import Pagination from '../common/Pagination.vue'

const toast = useToast()
const listData = ref(null)
const detail = ref(null)
const page = ref(1)
const filters = ref({ category: '', type: '', difficulty: '', keyword: '' })

const showSolution = ref(false)
const exCode = ref('')
const exStdin = ref('')
const exOutput = ref('等待运行...')

async function load(p = page.value) {
  page.value = p
  const { category, type, difficulty, keyword } = filters.value
  listData.value = await api(
    `/api/exercises?page=${p}&size=20&category=${category}&type=${type}&difficulty=${difficulty}&keyword=${keyword}`,
  )
}

async function openDetail(id) {
  detail.value = await api(`/api/exercises/${id}`)
  showSolution.value = false
  if (detail.value?.type === 'programming') {
    const lines = detail.value.solution.split('\n')
    exCode.value = `${lines[0] || ''}\n# 请完成代码...`
    exStdin.value = ''
    exOutput.value = '等待运行...'
  }
}

function backToList() {
  detail.value = null
  load(page.value)
}

function checkOption(selected, correct, el) {
  const parent = el.parentElement
  parent.querySelectorAll('.option-item').forEach(o => o.classList.remove('selected', 'correct', 'wrong'))
  if (selected === correct) {
    el.classList.add('correct')
    toast('回答正确！', 'success')
  } else {
    el.classList.add('wrong')
    const idx = correct.charCodeAt(0) - 65
    parent.querySelectorAll('.option-item')[idx]?.classList.add('correct')
    toast(`回答错误，正确答案是${correct}`, 'error')
  }
}

async function runCode() {
  exOutput.value = '<span style="color:var(--warning)">运行中...</span>'
  const r = await api('/api/code/run', { method: 'POST', body: { code: exCode.value, lang: 'python', stdin: exStdin.value } })
  if (!r) return
  exOutput.value =
    (r.stdout ? `<span class="stdout">${r.stdout.replace(/</g, '&lt;')}</span>` : '') +
    (r.stderr ? `<span class="stderr">${r.stderr.replace(/</g, '&lt;')}</span>` : '') ||
    '<span style="color:var(--text3)">(无输出)</span>'
}

onMounted(() => load())
</script>

<template>
  <div class="section active">
    <template v-if="detail">
      <div class="detail-back" @click="backToList"><i class="ri-arrow-left-line" /> 返回列表</div>
      <div class="card">
        <h2 style="margin-bottom:12px">{{ detail.title }}</h2>
        <div style="display:flex;gap:8px;margin-bottom:16px">
          <span class="tag tag-info">{{ detail.category }}</span>
          <span class="tag tag-primary">{{ detail.type === 'programming' ? '编程题' : '选择题' }}</span>
          <span :class="['tag', diffTagClass(detail.difficulty)]">{{ detail.difficulty }}</span>
        </div>
        <div style="white-space:pre-wrap;line-height:1.8;font-size:14px;color:var(--text2)">{{ detail.description }}</div>

        <div v-if="detail.type === 'choice' && detail.options" class="question-options">
          <div
            v-for="(opt, i) in detail.options"
            :key="i"
            class="option-item"
            @click="checkOption(String.fromCharCode(65 + i), detail.answer, $event.currentTarget)"
          >
            {{ opt }}
          </div>
        </div>

        <div v-if="detail.type === 'programming'" style="margin-top:20px">
          <h3 style="margin-bottom:8px">在线编程</h3>
          <div class="code-editor">
            <div class="code-toolbar">
              <span class="lang-label">Python 3</span>
              <button class="btn btn-sm btn-primary" @click="runCode"><i class="ri-play-fill" /> 运行</button>
            </div>
            <textarea v-model="exCode" class="code-textarea" spellcheck="false" />
            <div class="form-group" style="padding:0 16px 8px">
              <label>标准输入 (如果程序需要 input()，请在此输入数据，每行一个)</label>
              <textarea v-model="exStdin" class="input" rows="2" placeholder="例如：5&#10;hello" style="resize:vertical;font-family:monospace" />
            </div>
            <div class="code-output" v-html="exOutput" />
          </div>
        </div>

        <div style="margin-top:20px">
          <button class="btn btn-success" @click="showSolution = !showSolution"><i class="ri-eye-line" /> 查看解答</button>
          <div v-show="showSolution">
            <h3 style="margin:12px 0 8px">详细解答</h3>
            <div class="solution-block">{{ detail.solution }}</div>
          </div>
        </div>
      </div>
    </template>

    <template v-else-if="listData">
      <div class="stat-cards">
        <div class="stat-card"><div class="num">{{ listData.stats.total }}</div><div class="label">总题数</div></div>
        <div class="stat-card">
          <div class="num">{{ listData.stats.programming }}</div>
          <div class="label">编程题 ({{ Math.round(listData.stats.programming / listData.stats.total * 100) }}%)</div>
        </div>
        <div class="stat-card"><div class="num">{{ listData.stats.choice }}</div><div class="label">选择题</div></div>
      </div>
      <div class="search-bar">
        <select v-model="filters.category" class="select" @change="load(1)">
          <option value="">全部分类</option>
          <option v-for="c in listData.categories" :key="c" :value="c">{{ c }}</option>
        </select>
        <select v-model="filters.type" class="select" @change="load(1)">
          <option value="">全部类型</option>
          <option value="programming">编程题</option>
          <option value="choice">选择题</option>
        </select>
        <select v-model="filters.difficulty" class="select" @change="load(1)">
          <option value="">全部难度</option>
          <option value="简单">简单</option>
          <option value="中等">中等</option>
          <option value="困难">困难</option>
        </select>
        <input v-model="filters.keyword" class="input" placeholder="搜索题目..." style="min-width:200px" @keydown.enter="load(1)">
        <button class="btn btn-primary" @click="load(1)"><i class="ri-search-line" /> 搜索</button>
      </div>
      <div class="exercises-list">
        <div v-for="e in listData.data" :key="e.id" class="exercise-card" @click="openDetail(e.id)">
          <div class="ex-id">{{ e.id }}</div>
          <div class="ex-info">
            <div class="ex-title">{{ e.title }}</div>
            <div class="ex-meta">
              <span class="tag tag-info">{{ e.category }}</span>
              <span :class="['tag', e.type === 'programming' ? 'tag-primary' : 'tag-info']">{{ e.type === 'programming' ? '编程题' : '选择题' }}</span>
              <span :class="['tag', diffTagClass(e.difficulty)]">{{ e.difficulty }}</span>
            </div>
          </div>
        </div>
      </div>
      <Pagination :total="listData.total" :current="page" @change="load" />
    </template>
  </div>
</template>
