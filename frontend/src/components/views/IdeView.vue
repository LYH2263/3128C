<script setup>
import { ref } from 'vue'
import { api } from '../../api'
import { useToast } from '../../composables/useApp'

const toast = useToast()
const tab = ref('python')
const pythonCode = ref('print("Hello, World!")')
const linuxCode = ref('echo "Hello Linux"\nls -la\npython3 --version')
const pythonStdin = ref('')
const pythonOutput = ref('等待运行...')
const linuxOutput = ref('等待执行...')

async function runCode(lang) {
  const code = lang === 'python' ? pythonCode.value : linuxCode.value
  const stdin = lang === 'python' ? pythonStdin.value : ''
  const outRef = lang === 'python' ? pythonOutput : linuxOutput
  outRef.value = '<span style="color:var(--warning)">⏳ 运行中...</span>'
  const r = await api('/api/code/run', { method: 'POST', body: { code, lang, stdin } })
  if (!r) return
  outRef.value =
    (r.stdout ? `<span class="stdout">${r.stdout.replace(/</g, '&lt;')}</span>` : '') +
    (r.stderr ? `<span class="stderr">${r.stderr.replace(/</g, '&lt;')}</span>` : '') ||
    '<span style="color:var(--text3)">(无输出)</span>'
  toast(r.returncode === 0 ? '运行成功' : '运行出错', r.returncode === 0 ? 'success' : 'error')
}

function clearPython() {
  pythonCode.value = ''
  pythonOutput.value = '等待运行...'
}
</script>

<template>
  <div class="section active">
    <div class="tabs">
      <button :class="['tab-btn', { active: tab === 'python' }]" @click="tab = 'python'">Python</button>
      <button :class="['tab-btn', { active: tab === 'linux' }]" @click="tab = 'linux'">Linux终端</button>
    </div>

    <div v-show="tab === 'python'" class="tab-content active">
      <div class="code-editor">
        <div class="code-toolbar">
          <span class="lang-label">Python 3</span>
          <div style="display:flex;gap:8px">
            <button class="btn btn-sm btn-outline" @click="clearPython"><i class="ri-delete-bin-line" /> 清空</button>
            <button class="btn btn-sm btn-primary" @click="runCode('python')"><i class="ri-play-fill" /> 运行</button>
          </div>
        </div>
        <textarea v-model="pythonCode" class="code-textarea" placeholder="# 在此编写Python代码..." spellcheck="false" />
        <div class="form-group" style="padding:0 16px 8px">
          <label>标准输入 (可选)</label>
          <input v-model="pythonStdin" class="input" placeholder="程序的标准输入...">
        </div>
        <div class="code-output" v-html="pythonOutput" />
      </div>
    </div>

    <div v-show="tab === 'linux'" class="tab-content active">
      <div class="code-editor">
        <div class="code-toolbar">
          <span class="lang-label">Bash</span>
          <div style="display:flex;gap:8px">
            <button class="btn btn-sm btn-outline" @click="linuxCode = ''; linuxOutput = '等待执行...'"><i class="ri-delete-bin-line" /> 清空</button>
            <button class="btn btn-sm btn-success" @click="runCode('bash')"><i class="ri-play-fill" /> 执行</button>
          </div>
        </div>
        <textarea v-model="linuxCode" class="code-textarea" placeholder="# 在此输入Linux命令..." spellcheck="false" />
        <div class="code-output" v-html="linuxOutput" />
      </div>
    </div>
  </div>
</template>
