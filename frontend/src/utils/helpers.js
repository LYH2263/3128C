export const SECTION_TITLES = {
  dashboard: '数据概览',
  exercises: 'Python练习',
  projects: '实践项目',
  questions: '测试题库',
  selenium: 'Selenium课程',
  ide: '云端编程',
  exams: '考试管理',
}

export const TYPE_LABELS = {
  single_choice: '单选题',
  multiple_choice: '多选题',
  true_false: '判断题',
  matching: '匹配题',
  short_answer: '简答题',
  fill_table: '填表题',
}

export const TYPE_COLORS = {
  single_choice: 'linear-gradient(135deg,#6c5ce7,#a29bfe)',
  multiple_choice: 'linear-gradient(135deg,#00cec9,#55efc4)',
  true_false: 'linear-gradient(135deg,#fdcb6e,#ffeaa7)',
  matching: 'linear-gradient(135deg,#e17055,#fab1a0)',
  short_answer: 'linear-gradient(135deg,#fd79a8,#fdcbdf)',
  fill_table: 'linear-gradient(135deg,#0984e3,#74b9ff)',
}

export function typeLabel(t) {
  return TYPE_LABELS[t] || t
}

export function typeColor(t) {
  return TYPE_COLORS[t] || 'linear-gradient(135deg,#6c5ce7,#a29bfe)'
}

export function diffTagClass(difficulty) {
  if (difficulty === '简单') return 'tag-success'
  if (difficulty === '中等') return 'tag-warning'
  return 'tag-danger'
}

export function fmtTime(seconds) {
  const m = Math.floor(seconds / 60)
  const sec = Math.floor(seconds % 60)
  return `${String(m).padStart(2, '0')}:${String(sec).padStart(2, '0')}`
}
