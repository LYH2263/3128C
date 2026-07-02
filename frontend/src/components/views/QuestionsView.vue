<script setup>
import { ref, onMounted } from 'vue'
import { api } from '../../api'
import { useToast } from '../../composables/useApp'
import { typeLabel, typeColor } from '../../utils/helpers'
import Pagination from '../common/Pagination.vue'
import ModalDialog from '../common/ModalDialog.vue'

const toast = useToast()
const listData = ref(null)
const page = ref(1)
const filters = ref({ category: '', type: '', keyword: '' })
const modal = ref({ show: false, question: null })
const showExplain = ref(false)
const mcChecked = ref([])

async function load(p = page.value) {
  page.value = p
  const { category, type, keyword } = filters.value
  listData.value = await api(
    `/api/questions?page=${p}&size=20&category=${category}&type=${type}&keyword=${keyword}`,
  )
}

async function openQuestion(id) {
  modal.value.question = await api(`/api/questions/${id}`)
  showExplain.value = false
  mcChecked.value = []
  modal.value.show = true
}

function checkOption(el, correct, selected) {
  el.parentElement.querySelectorAll('.option-item').forEach(o => o.classList.remove('selected', 'correct', 'wrong'))
  if (selected === correct) {
    el.classList.add('correct')
    toast('回答正确！', 'success')
  } else {
    el.classList.add('wrong')
    el.parentElement.querySelectorAll('.option-item')[correct.charCodeAt(0) - 65]?.classList.add('correct')
    toast('回答错误', 'error')
  }
}

function checkMC(correct) {
  const sorted = [...mcChecked.value].sort()
  const expected = [...correct].sort()
  if (JSON.stringify(sorted) === JSON.stringify(expected)) toast('回答正确！', 'success')
  else toast(`回答错误，正确答案: ${correct.join(', ')}`, 'error')
}

onMounted(() => load())
</script>

<template>
  <div v-if="listData" class="section active">
    <div class="stat-cards">
      <div class="stat-card"><div class="num">{{ listData.stats.total }}</div><div class="label">总题数</div></div>
      <div class="stat-card">
        <div class="num">{{ listData.stats.subjective }}</div>
        <div class="label">主观题 ({{ Math.round(listData.stats.subjective / listData.stats.total * 100) }}%)</div>
      </div>
      <div class="stat-card"><div class="num">{{ listData.stats.objective }}</div><div class="label">客观题</div></div>
    </div>
    <div class="search-bar">
      <select v-model="filters.category" class="select" @change="load(1)">
        <option value="">全部分类</option>
        <option v-for="c in listData.categories" :key="c" :value="c">{{ c }}</option>
      </select>
      <select v-model="filters.type" class="select" @change="load(1)">
        <option value="">全部题型</option>
        <option v-for="[v, l] in listData.types" :key="v" :value="v">{{ l }}</option>
      </select>
      <input v-model="filters.keyword" class="input" placeholder="搜索题目..." style="min-width:200px" @keydown.enter="load(1)">
      <button class="btn btn-primary" @click="load(1)"><i class="ri-search-line" /> 搜索</button>
    </div>
    <div class="exercises-list">
      <div v-for="q in listData.data" :key="q.id" class="exercise-card" @click="openQuestion(q.id)">
        <div class="ex-id" :style="{ background: typeColor(q.type) }">{{ q.id }}</div>
        <div class="ex-info">
          <div class="ex-title">{{ q.question.slice(0, 50) }}{{ q.question.length > 50 ? '...' : '' }}</div>
          <div class="ex-meta">
            <span class="tag tag-info">{{ q.category }}</span>
            <span class="tag tag-primary">{{ typeLabel(q.type) }}</span>
          </div>
        </div>
      </div>
    </div>
    <Pagination :total="listData.total" :current="page" @change="load" />

    <ModalDialog
      v-if="modal.question"
      :show="modal.show"
      :title="`题目 #${modal.question.id}`"
      modal-class="modal-lg"
      @close="modal.show = false"
    >
      <span class="tag tag-info">{{ modal.question.category }}</span>
      <span class="tag tag-primary">{{ typeLabel(modal.question.type) }}</span>
      <h3 style="margin:12px 0">{{ modal.question.question }}</h3>

      <div v-if="modal.question.type === 'single_choice'" class="question-options">
        <div
          v-for="(opt, i) in modal.question.options"
          :key="i"
          class="option-item"
          @click="checkOption($event.currentTarget, modal.question.answer, String.fromCharCode(65 + i))"
        >
          {{ opt }}
        </div>
      </div>

      <div v-else-if="modal.question.type === 'multiple_choice'" id="mcOpts">
        <label v-for="(opt, i) in modal.question.options" :key="i" class="option-item" style="display:flex;align-items:center;gap:8px">
          <input v-model="mcChecked" type="checkbox" :value="String.fromCharCode(65 + i)">{{ opt }}
        </label>
        <button class="btn btn-primary btn-sm" style="margin-top:8px" @click="checkMC(modal.question.answer)">提交答案</button>
      </div>

      <div v-else-if="modal.question.type === 'true_false'" class="question-options">
        <div class="option-item" @click="checkOption($event.currentTarget, modal.question.answer === '正确' ? 'A' : 'B', 'A')">A. 正确</div>
        <div class="option-item" @click="checkOption($event.currentTarget, modal.question.answer === '正确' ? 'A' : 'B', 'B')">B. 错误</div>
      </div>

      <div v-else-if="modal.question.type === 'matching'">
        <table class="matching-table table-wrap">
          <tr><th>左项</th><th>匹配</th></tr>
          <tr v-for="(l, i) in modal.question.left_items" :key="i">
            <td>{{ l }}</td>
            <td>
              <select class="select">
                <option v-for="r in modal.question.right_items" :key="r" :value="r">{{ r }}</option>
              </select>
            </td>
          </tr>
        </table>
        <button class="btn btn-primary btn-sm" style="margin-top:8px" @click="toast('匹配已提交', 'success')">提交</button>
      </div>

      <div v-else-if="modal.question.type === 'short_answer'">
        <textarea class="textarea" placeholder="请输入你的答案..." rows="5" />
        <button class="btn btn-primary btn-sm" style="margin-top:8px" @click="toast('答案已提交', 'success')">提交答案</button>
      </div>

      <div v-else-if="modal.question.type === 'fill_table'">
        <div class="table-wrap">
          <table>
            <tr><th v-for="h in modal.question.table_headers" :key="h">{{ h }}</th></tr>
            <tr v-for="(row, ri) in modal.question.table_rows" :key="ri">
              <td v-for="(c, ci) in row" :key="ci"><input class="input" value="" :placeholder="c" style="min-width:80px"></td>
            </tr>
          </table>
        </div>
        <button class="btn btn-primary btn-sm" style="margin-top:8px" @click="toast('表格已提交', 'success')">提交</button>
      </div>

      <div style="margin-top:16px">
        <button class="btn btn-success btn-sm" @click="showExplain = true"><i class="ri-eye-line" /> 查看解析</button>
        <div v-show="showExplain" style="margin-top:12px">
          <h4>参考答案</h4>
          <div class="solution-block">{{ modal.question.answer?.toString() || '' }}</div>
          <h4 style="margin-top:12px">解析</h4>
          <p style="color:var(--text2);line-height:1.8">{{ modal.question.explanation || '' }}</p>
        </div>
      </div>
    </ModalDialog>
  </div>
</template>
