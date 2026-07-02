<script setup>
import { ref, reactive, onMounted } from 'vue'
import { api } from '../../api'
import { useToast } from '../../composables/useApp'
import ModalDialog from '../common/ModalDialog.vue'

const toast = useToast()
const exams = ref([])
const modal = reactive({ show: false, title: '', cls: '', mode: '', data: null, eid: '' })
const confirm = reactive({ show: false, msg: '', eid: '' })

const createForm = reactive({
  name: '',
  duration: 120,
  paper_source: '题库抽题',
  mode: '在线考试',
  type: '正式考试',
  start_time: '',
  end_time: '',
  questions: '',
})

const settingsForm = reactive({})
const gradeForm = reactive({ student: '', question_id: '', score: 0, comment: '' })
const studentForm = reactive({ name: '', id: '' })
const adminForm = reactive({ name: '', id: '' })

async function load() {
  exams.value = await api('/api/exams') || []
}

function openModal(title, mode, eid = '', data = null, cls = '') {
  modal.title = title
  modal.mode = mode
  modal.eid = eid
  modal.data = data
  modal.cls = cls
  modal.show = true
}

function closeModal() {
  modal.show = false
}

function statusLabel(s) {
  return s === 'draft' ? '草稿' : s === 'active' ? '进行中' : '已结束'
}

function statusTag(s) {
  return s === 'draft' ? 'tag-warning' : s === 'active' ? 'tag-success' : 'tag-info'
}

function showCreateExam() {
  Object.assign(createForm, { name: '', duration: 120, paper_source: '题库抽题', mode: '在线考试', type: '正式考试', start_time: '', end_time: '', questions: '' })
  openModal('创建考试', 'create', '', null, 'modal-lg')
}

async function createExam() {
  if (!createForm.name) {
    toast('请输入考试名称', 'warning')
    return
  }
  const qs = createForm.questions.trim().split('\n').filter(l => l.trim()).map(l => {
    const [t, s] = l.split(',')
    return { title: t.trim(), score: parseInt(s) || 10 }
  })
  const r = await api('/api/exams', {
    method: 'POST',
    body: {
      name: createForm.name,
      duration: createForm.duration,
      paper_source: createForm.paper_source,
      mode: createForm.mode,
      type: createForm.type,
      start_time: createForm.start_time,
      end_time: createForm.end_time,
      questions: qs,
      students: [
        { name: '张三', id: 'S001' }, { name: '李四', id: 'S002' }, { name: '王五', id: 'S003' },
        { name: '赵六', id: 'S004' }, { name: '钱七', id: 'S005' },
      ],
      admins: [{ name: '管理员', id: 'A001' }],
    },
  })
  if (r) {
    closeModal()
    toast('考试创建成功', 'success')
    load()
  }
}

async function showExamDetail(eid) {
  const e = await api(`/api/exams/${eid}`)
  if (e) openModal(e.name, 'detail', eid, e, 'modal-lg')
}

async function validatePaper(eid) {
  const r = await api(`/api/exams/${eid}/validate`, { method: 'POST' })
  if (!r) return
  if (r.valid) toast(`试卷校验通过！共${r.question_count}题，总分${r.total_score}分`, 'success')
  else openModal('试卷校验结果', 'validate', eid, r)
}

async function showSamplePaper(eid) {
  const r = await api(`/api/exams/${eid}/sample`)
  if (r) openModal('样卷预览', 'sample', eid, r, 'modal-lg')
}

async function showAntiCheat(eid) {
  const e = await api(`/api/exams/${eid}`)
  if (e) {
    Object.assign(settingsForm, { ...e.anti_cheat, _type: 'anti_cheat' })
    openModal('防作弊设置', 'anti_cheat', eid)
  }
}

async function showAnswerSettings(eid) {
  const e = await api(`/api/exams/${eid}`)
  if (e) {
    Object.assign(settingsForm, { ...e.answer_settings, _type: 'answer' })
    openModal('作答与调试设置', 'answer', eid)
  }
}

async function showGradingSettings(eid) {
  const e = await api(`/api/exams/${eid}`)
  if (e) {
    Object.assign(settingsForm, { ...e.grading_settings, _type: 'grading' })
    openModal('判题设置', 'grading', eid)
  }
}

async function saveSettings() {
  const { _type, ...payload } = settingsForm
  const key = _type === 'anti_cheat' ? 'anti_cheat' : _type === 'answer' ? 'answer_settings' : 'grading_settings'
  await api(`/api/exams/${modal.eid}`, { method: 'PUT', body: { [key]: payload } })
  closeModal()
  toast('设置已保存', 'success')
}

async function showStudentMgmt(eid) {
  const e = await api(`/api/exams/${eid}`)
  if (e) openModal('人员管理', 'students', eid, e, 'modal-lg')
}

async function addStudent() {
  if (!studentForm.name) { toast('请输入姓名', 'warning'); return }
  await api(`/api/exams/${modal.eid}/students`, { method: 'POST', body: { students: [{ name: studentForm.name, id: studentForm.id || `S${Date.now()}` }] } })
  toast('学生已添加', 'success')
  studentForm.name = ''
  studentForm.id = ''
  showStudentMgmt(modal.eid)
}

async function addAdmin() {
  if (!adminForm.name) { toast('请输入姓名', 'warning'); return }
  await api(`/api/exams/${modal.eid}/students`, { method: 'POST', body: { admins: [{ name: adminForm.name, id: adminForm.id || `A${Date.now()}` }] } })
  toast('管理员已添加', 'success')
  adminForm.name = ''
  adminForm.id = ''
  showStudentMgmt(modal.eid)
}

async function showMonitor(eid) {
  const r = await api(`/api/exams/${eid}/monitor`)
  if (r) openModal('考场监控 - ' + r.exam_name, 'monitor', eid, r, 'modal-lg')
}

async function showResults(eid) {
  const r = await api(`/api/exams/${eid}/results`)
  if (r) openModal('考试成绩', 'results', eid, r, 'modal-lg')
}

async function showManualGrade(eid) {
  const e = await api(`/api/exams/${eid}`)
  if (e) {
    gradeForm.student = e.students[0]?.name || ''
    gradeForm.question_id = '1'
    gradeForm.score = 0
    gradeForm.comment = ''
    openModal('人工判卷', 'grade', eid, e, 'modal-lg')
  }
}

async function submitManualGrade() {
  const r = await api(`/api/exams/${modal.eid}/grade`, { method: 'POST', body: { ...gradeForm } })
  if (r?.success) { closeModal(); toast('评分已提交', 'success') }
}

async function showAnalysis(eid) {
  const r = await api(`/api/exams/${eid}/analysis`)
  if (r) openModal('单题分析 - ' + r.exam_name, 'analysis', eid, r, 'modal-lg')
}

async function exportResults(eid) {
  const r = await api(`/api/exams/${eid}/export`)
  if (!r) return
  const blob = new Blob([r.csv], { type: 'text/csv;charset=utf-8;' })
  const url = URL.createObjectURL(blob)
  const a = document.createElement('a')
  a.href = url
  a.download = r.filename
  a.click()
  URL.revokeObjectURL(url)
  toast('成绩已导出', 'success')
}

async function deleteExam() {
  await api(`/api/exams/${confirm.eid}`, { method: 'DELETE' })
  confirm.show = false
  toast('考试已删除', 'success')
  load()
}

onMounted(load)
</script>

<template>
  <div class="section active">
    <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:20px">
      <h3 class="section-title" style="margin:0"><i class="ri-file-list-3-line" />考试管理</h3>
      <button class="btn btn-primary" @click="showCreateExam"><i class="ri-add-line" /> 创建考试</button>
    </div>

    <div v-if="exams.length" class="table-wrap">
      <table>
        <thead>
          <tr><th>ID</th><th>考试名称</th><th>时长</th><th>模式</th><th>类型</th><th>状态</th><th>创建时间</th><th>操作</th></tr>
        </thead>
        <tbody>
          <tr v-for="e in exams" :key="e.id">
            <td>{{ e.id }}</td>
            <td>{{ e.name }}</td>
            <td>{{ e.duration }}分钟</td>
            <td>{{ e.mode }}</td>
            <td>{{ e.type }}</td>
            <td><span :class="['tag', statusTag(e.status)]">{{ statusLabel(e.status) }}</span></td>
            <td>{{ e.created_at }}</td>
            <td>
              <div style="display:flex;gap:4px;flex-wrap:wrap">
                <button class="btn btn-sm btn-outline" @click="showExamDetail(e.id)"><i class="ri-eye-line" /></button>
                <button class="btn btn-sm btn-outline" @click="showSamplePaper(e.id)">样卷</button>
                <button class="btn btn-sm btn-outline" @click="validatePaper(e.id)">校验</button>
                <button class="btn btn-sm btn-outline" @click="showAntiCheat(e.id)">防作弊</button>
                <button class="btn btn-sm btn-outline" @click="showAnswerSettings(e.id)">作答设置</button>
                <button class="btn btn-sm btn-outline" @click="showGradingSettings(e.id)">判题设置</button>
                <button class="btn btn-sm btn-outline" @click="showStudentMgmt(e.id)">人员</button>
                <button class="btn btn-sm btn-outline" @click="showMonitor(e.id)"><i class="ri-eye-2-line" />监控</button>
                <button class="btn btn-sm btn-outline" @click="showResults(e.id)">成绩</button>
                <button class="btn btn-sm btn-outline" @click="showManualGrade(e.id)">判卷</button>
                <button class="btn btn-sm btn-outline" @click="showAnalysis(e.id)">分析</button>
                <button class="btn btn-sm btn-outline" @click="exportResults(e.id)"><i class="ri-download-line" /></button>
                <button class="btn btn-sm btn-danger" @click="confirm.show = true; confirm.eid = e.id"><i class="ri-delete-bin-line" /></button>
              </div>
            </td>
          </tr>
        </tbody>
      </table>
    </div>
    <div v-else class="empty-state"><i class="ri-file-list-3-line" /><p>暂无考试，点击上方按钮创建</p></div>

    <!-- 确认删除 -->
    <ModalDialog :show="confirm.show" title="删除考试" @close="confirm.show = false">
      <p style="font-size:14px;color:var(--text2)">确定要删除这场考试吗？此操作不可恢复。</p>
      <template #footer>
        <button class="btn btn-outline" @click="confirm.show = false">取消</button>
        <button class="btn btn-primary" @click="deleteExam">确认</button>
      </template>
    </ModalDialog>

    <!-- 通用业务弹窗 -->
    <ModalDialog :show="modal.show" :title="modal.title" :modal-class="modal.cls" @close="closeModal">
      <!-- 创建考试 -->
      <div v-if="modal.mode === 'create'" class="exam-form">
        <div class="form-group"><label>考试名称</label><input v-model="createForm.name" class="input" placeholder="请输入考试名称"></div>
        <div class="form-group"><label>考试时长(分钟)</label><input v-model.number="createForm.duration" type="number" class="input"></div>
        <div class="form-group"><label>试卷来源</label><select v-model="createForm.paper_source" class="select"><option>题库抽题</option><option>手动组卷</option><option>随机组卷</option></select></div>
        <div class="form-group"><label>考试模式</label><select v-model="createForm.mode" class="select"><option>在线考试</option><option>离线考试</option><option>混合模式</option></select></div>
        <div class="form-group"><label>考试类型</label><select v-model="createForm.type" class="select"><option>正式考试</option><option>模拟考试</option><option>练习测试</option></select></div>
        <div class="form-group"><label>开始时间</label><input v-model="createForm.start_time" type="datetime-local" class="input"></div>
        <div class="form-group"><label>结束时间</label><input v-model="createForm.end_time" type="datetime-local" class="input"></div>
        <div class="form-group full-width"><label>题目设置（每行: 题目名称,分值）</label><textarea v-model="createForm.questions" class="textarea" placeholder="Python基础概念,10" /></div>
      </div>

      <!-- 考试详情 -->
      <div v-else-if="modal.mode === 'detail' && modal.data" style="display:grid;grid-template-columns:1fr 1fr;gap:12px">
        <div><strong>ID:</strong> {{ modal.data.id }}</div>
        <div><strong>时长:</strong> {{ modal.data.duration }}分钟</div>
        <div><strong>模式:</strong> {{ modal.data.mode }}</div>
        <div><strong>类型:</strong> {{ modal.data.type }}</div>
        <div><strong>试卷来源:</strong> {{ modal.data.paper_source }}</div>
        <div><strong>状态:</strong> {{ modal.data.status }}</div>
        <div><strong>开始时间:</strong> {{ modal.data.start_time || '未设置' }}</div>
        <div><strong>结束时间:</strong> {{ modal.data.end_time || '未设置' }}</div>
        <div><strong>学生数:</strong> {{ modal.data.students.length }}</div>
        <div><strong>管理员数:</strong> {{ modal.data.admins.length }}</div>
        <div><strong>题目数:</strong> {{ modal.data.questions.length }}</div>
        <div><strong>总分:</strong> {{ modal.data.questions.reduce((s, q) => s + (q.score || 0), 0) }}</div>
      </div>

      <!-- 校验失败 -->
      <div v-else-if="modal.mode === 'validate' && modal.data && !modal.data.valid" style="color:var(--danger)">
        <h4>校验未通过</h4>
        <ul style="margin-top:8px;padding-left:20px"><li v-for="i in modal.data.issues" :key="i">{{ i }}</li></ul>
      </div>

      <!-- 样卷 -->
      <template v-else-if="modal.mode === 'sample' && modal.data">
        <h3>{{ modal.data.exam_name }}</h3>
        <p style="color:var(--text2);margin:8px 0">时长: {{ modal.data.duration }}分钟 | 总分: {{ modal.data.total_score }}分</p>
        <hr style="border-color:var(--border);margin:12px 0">
        <div v-for="(q, i) in modal.data.questions" :key="i" style="margin-bottom:12px;padding:10px;background:var(--bg);border-radius:8px">
          <strong>{{ i + 1 }}. {{ q.title }}</strong> <span class="tag tag-primary">{{ q.score }}分</span>
        </div>
      </template>

      <!-- 防作弊 / 作答 / 判题 -->
      <div v-else-if="modal.mode === 'anti_cheat'" class="exam-form">
        <div class="form-group"><label>切屏次数限制</label><input v-model.number="settingsForm.switch_limit" type="number" class="input"></div>
        <div class="form-group"><label>全屏模式</label><label class="checkbox-label"><input v-model="settingsForm.fullscreen" type="checkbox"> 启用</label></div>
        <div class="form-group"><label>禁止复制粘贴</label><label class="checkbox-label"><input v-model="settingsForm.copy_disabled" type="checkbox"> 启用</label></div>
        <div class="form-group"><label>摄像头监控</label><label class="checkbox-label"><input v-model="settingsForm.camera" type="checkbox"> 启用</label></div>
      </div>
      <div v-else-if="modal.mode === 'answer'" class="exam-form">
        <div class="form-group"><label>显示答题结果</label><label class="checkbox-label"><input v-model="settingsForm.show_result" type="checkbox"> 交卷后显示成绩</label></div>
        <div class="form-group"><label>允许调试</label><label class="checkbox-label"><input v-model="settingsForm.allow_debug" type="checkbox"> 允许代码调试</label></div>
        <div class="form-group"><label>自动保存</label><label class="checkbox-label"><input v-model="settingsForm.auto_save" type="checkbox"> 自动保存答案</label></div>
      </div>
      <div v-else-if="modal.mode === 'grading'" class="exam-form">
        <div class="form-group"><label>自动判题</label><label class="checkbox-label"><input v-model="settingsForm.auto_grade" type="checkbox"> 客观题自动判分</label></div>
        <div class="form-group"><label>及格分数</label><input v-model.number="settingsForm.pass_score" type="number" class="input"></div>
      </div>

      <!-- 人员管理 -->
      <template v-else-if="modal.mode === 'students' && modal.data">
        <h4>学生列表 ({{ modal.data.students.length }}人)</h4>
        <div class="table-wrap" style="margin:8px 0">
          <table><tr><th>ID</th><th>姓名</th></tr><tr v-for="s in modal.data.students" :key="s.id"><td>{{ s.id }}</td><td>{{ s.name }}</td></tr></table>
        </div>
        <div class="inline-form" style="margin:12px 0">
          <input v-model="studentForm.name" class="input" placeholder="学生名">
          <input v-model="studentForm.id" class="input" placeholder="学生ID">
          <button class="btn btn-sm btn-primary" @click="addStudent">添加学生</button>
        </div>
        <h4 style="margin-top:16px">管理人员 ({{ modal.data.admins.length }}人)</h4>
        <div class="table-wrap" style="margin:8px 0">
          <table><tr><th>ID</th><th>姓名</th></tr><tr v-for="a in modal.data.admins" :key="a.id"><td>{{ a.id }}</td><td>{{ a.name }}</td></tr></table>
        </div>
        <div class="inline-form">
          <input v-model="adminForm.name" class="input" placeholder="管理员姓名">
          <input v-model="adminForm.id" class="input" placeholder="管理员ID">
          <button class="btn btn-sm btn-success" @click="addAdmin">添加管理员</button>
        </div>
      </template>

      <!-- 监控 -->
      <template v-else-if="modal.mode === 'monitor' && modal.data">
        <div class="stat-cards" style="margin-bottom:16px">
          <div class="stat-card"><div class="num">{{ modal.data.total_students }}</div><div class="label">总人数</div></div>
          <div class="stat-card"><div class="num" style="color:var(--success)">{{ modal.data.online }}</div><div class="label">在线人数</div></div>
        </div>
        <div class="monitor-grid">
          <div v-for="s in modal.data.students" :key="s.name" class="monitor-card">
            <div class="m-name">{{ s.name }}</div>
            <div class="m-status"><span :class="['dot', s.status === '答题中' ? 'dot-online' : s.status === '已交卷' ? 'dot-submitted' : 'dot-offline']" />{{ s.status }} | IP: {{ s.ip }}</div>
            <div style="font-size:12px;color:var(--text3);margin-top:4px">切屏: {{ s.switch_count }}次</div>
            <div class="progress-bar"><div class="fill" :style="{ width: `${s.progress}%` }" /></div>
            <div style="font-size:11px;color:var(--text3);margin-top:4px">进度: {{ s.progress }}%</div>
          </div>
        </div>
      </template>

      <!-- 成绩 -->
      <template v-else-if="modal.mode === 'results' && modal.data">
        <div class="stat-cards" style="margin-bottom:16px">
          <div class="stat-card"><div class="num">{{ modal.data.stats.avg }}</div><div class="label">平均分</div></div>
          <div class="stat-card"><div class="num">{{ modal.data.stats.max }}</div><div class="label">最高分</div></div>
          <div class="stat-card"><div class="num">{{ modal.data.stats.min }}</div><div class="label">最低分</div></div>
          <div class="stat-card"><div class="num">{{ modal.data.stats.pass_rate }}%</div><div class="label">及格率</div></div>
        </div>
        <div class="table-wrap">
          <table>
            <tr><th>排名</th><th>姓名</th><th>分数</th><th>状态</th><th>交卷时间</th></tr>
            <tr v-for="s in modal.data.results" :key="s.name">
              <td>{{ s.rank }}</td>
              <td>{{ s.name }}</td>
              <td><strong :style="{ color: s.score >= 60 ? 'var(--success)' : 'var(--danger)' }">{{ s.score }}</strong></td>
              <td><span :class="['tag', s.status === '已批阅' ? 'tag-success' : 'tag-warning']">{{ s.status }}</span></td>
              <td>{{ s.submit_time }}</td>
            </tr>
          </table>
        </div>
      </template>

      <!-- 人工判卷 -->
      <div v-else-if="modal.mode === 'grade' && modal.data" class="exam-form">
        <h4>选择学生和题目进行人工判卷</h4>
        <div class="form-group"><label>学生</label><select v-model="gradeForm.student" class="select"><option v-for="s in modal.data.students" :key="s.id" :value="s.name">{{ s.name }}</option></select></div>
        <div class="form-group"><label>题目</label><select v-model="gradeForm.question_id" class="select"><option v-for="(q, i) in modal.data.questions" :key="i" :value="String(i + 1)">{{ q.title }} ({{ q.score }}分)</option></select></div>
        <div class="form-group"><label>评分</label><input v-model.number="gradeForm.score" type="number" class="input"></div>
        <div class="form-group"><label>评语</label><textarea v-model="gradeForm.comment" class="textarea" placeholder="请输入评语..." /></div>
      </div>

      <!-- 单题分析 -->
      <div v-else-if="modal.mode === 'analysis' && modal.data" class="table-wrap">
        <table>
          <tr><th>题号</th><th>题目</th><th>正确率</th><th>平均分</th><th>满分</th><th>区分度</th><th>难度</th></tr>
          <tr v-for="a in modal.data.analysis" :key="a.question_id">
            <td>{{ a.question_id }}</td>
            <td>{{ a.title }}</td>
            <td><span :style="{ color: a.correct_rate > 0.6 ? 'var(--success)' : 'var(--danger)' }">{{ (a.correct_rate * 100).toFixed(0) }}%</span></td>
            <td>{{ a.avg_score }}</td>
            <td>{{ a.max_score }}</td>
            <td>{{ a.discrimination }}</td>
            <td>{{ a.difficulty }}</td>
          </tr>
        </table>
      </div>

      <template #footer>
        <template v-if="modal.mode === 'create'">
          <button class="btn btn-outline" @click="closeModal">取消</button>
          <button class="btn btn-primary" @click="createExam">创建</button>
        </template>
        <template v-else-if="['anti_cheat', 'answer', 'grading'].includes(modal.mode)">
          <button class="btn btn-outline" @click="closeModal">取消</button>
          <button class="btn btn-primary" @click="saveSettings">保存</button>
        </template>
        <template v-else-if="modal.mode === 'grade'">
          <button class="btn btn-outline" @click="closeModal">取消</button>
          <button class="btn btn-primary" @click="submitManualGrade">提交评分</button>
        </template>
        <template v-else-if="modal.mode === 'monitor'">
          <button class="btn btn-outline" @click="showMonitor(modal.eid)"><i class="ri-refresh-line" /> 刷新</button>
          <button class="btn btn-primary" @click="closeModal">关闭</button>
        </template>
        <template v-else-if="modal.mode === 'results'">
          <button class="btn btn-outline" @click="exportResults(modal.eid); closeModal()"><i class="ri-download-line" /> 导出</button>
          <button class="btn btn-primary" @click="closeModal">关闭</button>
        </template>
        <template v-else>
          <button class="btn btn-primary" @click="closeModal">关闭</button>
        </template>
      </template>
    </ModalDialog>
  </div>
</template>
