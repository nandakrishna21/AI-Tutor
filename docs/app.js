import React, { useEffect, useMemo, useRef, useState } from 'https://esm.sh/react@18.3.1'
import { createRoot } from 'https://esm.sh/react-dom@18.3.1/client'
import { configureStore, createSlice, createAsyncThunk } from 'https://esm.sh/@reduxjs/toolkit@2.2.3'
import { Provider, useDispatch, useSelector } from 'https://esm.sh/react-redux@9.1.2?deps=react@18.3.1,react-dom@18.3.1'

const h = React.createElement

// --- Theme slice (Redux) ---
const getInitialTheme = () => {
  const saved = localStorage.getItem('ai-tutor-theme')
  if (saved === 'dark' || saved === 'light') return saved
  return window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light'
}
const themeSlice = createSlice({
  name: 'theme',
  initialState: { mode: getInitialTheme() },
  reducers: {
    toggleTheme(state) {
      state.mode = state.mode === 'dark' ? 'light' : 'dark'
      localStorage.setItem('ai-tutor-theme', state.mode)
    },
  },
})
const { toggleTheme } = themeSlice.actions

// --- Settings / progress slice (Redux) ---
const loadJSON = (k, fallback) => { try { const v = JSON.parse(localStorage.getItem(k)); return v ?? fallback } catch { return fallback } }
const settingsSlice = createSlice({
  name: 'settings',
  initialState: {
    apiBase: localStorage.getItem('ai-tutor-api-base') || (location.hostname.endsWith('github.io') ? 'https://ai-tutor-s8gs.onrender.com' : ''),
    currentWeek: Number(localStorage.getItem('ai-tutor-current-week') || 1),
    currentDay: Number(localStorage.getItem('ai-tutor-current-day') || 1),
    completed: loadJSON('ai-tutor-completed', {}), // key: "week-day"
  },
  reducers: {
    setApiBase(s,a){ s.apiBase = a.payload; localStorage.setItem('ai-tutor-api-base', a.payload) },
    setCurrent(s,a){ if(a.payload.week) { s.currentWeek=a.payload.week; localStorage.setItem('ai-tutor-current-week', String(a.payload.week)); } if(a.payload.day){ s.currentDay=a.payload.day; localStorage.setItem('ai-tutor-current-day', String(a.payload.day)); } },
    toggleDayComplete(s,a){ const k=a.payload; s.completed[k]=!s.completed[k]; localStorage.setItem('ai-tutor-completed', JSON.stringify(s.completed)); }
  }
})
const { setApiBase, setCurrent, toggleDayComplete } = settingsSlice.actions

// --- App slice (Redux) ---
const appSlice = createSlice({
  name: 'app',
  initialState: { page: 'dashboard', weekId: Number(localStorage.getItem('ai-tutor-current-week') || 1) },
  reducers: {
    navigate(state, action) {
      state.page = action.payload.page
      if (action.payload.weekId) state.weekId = action.payload.weekId
    },
    setWeek(state, action) { state.weekId = action.payload; state.page = 'week' },
  },
})
const { navigate, setWeek } = appSlice.actions

// --- Data slice (Redux) ---
export const fetchBootstrap = createAsyncThunk('data/fetchBootstrap', async () => {
  // Prefer local backend when available; fallback to static curriculum (GitHub Pages)
  try {
    const r = await fetch('/api/bootstrap')
    if (r.ok) return r.json()
  } catch (e) {}
  const r2 = await fetch('./curriculum.json')
  if (!r2.ok) throw new Error('Failed to load data')
  const curriculum = await r2.json()
  const w1 = curriculum.weeks[0]
  return {
    curriculum,
    today: { date: new Date().toISOString().slice(0,10), week: w1.id, title: w1.title, dsa: 'Big-O + Arrays/Hashing. Implement dsa/week1_two_sum.py (your solution first).', build: 'Build MVP: projects/week1_cli_notes/notes.py (add/list/exit + JSON save/load).', review: 'Log evidence + weak spots in PROGRESS.md.' },
    summary: { completed: 0, pending: 0, lines: 0 },
    chat: { provider: 'gemini', configured: false, model: 'gemini-3.5-flash-lite' }
  }
})
const dataSlice = createSlice({
  name: 'data',
  initialState: { curriculum: null, today: null, summary: null, chatConfig: null, status: 'idle', error: null },
  reducers: {},
  extraReducers: (b) => {
    b.addCase(fetchBootstrap.pending, (s) => { s.status = 'loading' })
    b.addCase(fetchBootstrap.fulfilled, (s, a) => { s.status = 'ready'; s.curriculum = a.payload.curriculum; s.today = a.payload.today; s.summary = a.payload.summary; s.chatConfig = a.payload.chat || null })
    b.addCase(fetchBootstrap.rejected, (s, a) => { s.status = 'error'; s.error = a.error.message || 'Error' })
  },
})

// --- Chat slice (Redux) ---
export const sendChat = createAsyncThunk('chat/send', async ({ message, model, apiBase }, { rejectWithValue }) => {
  try {
    const base = (apiBase || '').replace(/\/$/, '')
    const url = base + '/api/chat'
    const res = await fetch(url, {
      method: 'POST', headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ message, model: model || 'gemini-3.5-flash-lite' }),
    })
    const textBody = await res.text()
    let data
    try { data = JSON.parse(textBody) } catch {
      return rejectWithValue({ error: `Server returned non-JSON (HTTP ${res.status}).`, hint: 'Chat server unavailable or waking up. Try again in a moment.' })
    }
    if (!res.ok) return rejectWithValue(data)
    return data
  } catch (e) { return rejectWithValue({ error: e.message, hint: 'Chat server unavailable. Try again in a moment.' }) }
})
const chatSlice = createSlice({
  name: 'chat',
  initialState: {
    messages: [{ role: 'assistant', text: "Hi! I'm your AI assistant. Ask me anything — coding, DSA, AI/agents, career, or any other topic." }],
    model: 'gemini-3.5-flash-lite',
    apiBase: localStorage.getItem('ai-tutor-api-base') || (location.hostname.endsWith('github.io') ? 'https://ai-tutor-s8gs.onrender.com' : ''),
    sending: false,
  },
  reducers: {
    addUserMessage(s, a) { s.messages.push({ role: 'user', text: a.payload }) },
    setModel(s, a) { s.model = a.payload || 'gemini-3.5-flash-lite' },
    setApiBase(s, a) { s.apiBase = a.payload; localStorage.setItem('ai-tutor-api-base', a.payload) },
    clearChat(s) { s.messages = [s.messages[0]] },
  },
  extraReducers: (b) => {
    b.addCase(sendChat.pending, (s) => { s.sending = true })
    b.addCase(sendChat.fulfilled, (s, a) => { s.sending = false; s.messages.push({ role: 'assistant', text: a.payload.reply || '(empty response)' }) })
    b.addCase(sendChat.rejected, (s, a) => { s.sending = false; const e = a.payload || {}; s.messages.push({ role: 'assistant', text: `Error: ${e.error || 'Request failed'}${e.hint ? '\n' + e.hint : ''}` }) })
  },
})
const { addUserMessage, setModel, clearChat } = chatSlice.actions

const store = configureStore({ reducer: { theme: themeSlice.reducer, settings: settingsSlice.reducer, app: appSlice.reducer, data: dataSlice.reducer, chat: chatSlice.reducer } })

// --- Components ---
function useApp() { return useSelector((s) => s) }

function Layout({ children }) {
  const dispatch = useDispatch()
  const { theme, app, data } = useApp()
  const nav = (page, weekId) => () => dispatch(navigate({ page, weekId }))
  const is = (p) => app.page === p
  return h('div', { className: 'app' },
    h('aside', { className: 'sidebar' },
      h('div', { className: 'brand' },
        h('div', { className: 'brand-mark' }, 'AI'),
        h('div', null, h('div', { className: 'brand-title' }, 'AI Tutor'), h('div', { className: 'brand-sub' }, 'DSA | AI Eng | Agentic AI | FDE | Full Stack'))
      ),
      h('nav', { className: 'nav' },
        h('button', { className: 'nav-item' + (is('dashboard') ? ' active' : ''), onClick: nav('dashboard') }, 'Dashboard'),
        h('button', { className: 'nav-item' + (is('week') ? ' active' : ''), onClick: () => dispatch(setWeek(app.weekId || 1)) }, '8-Week Plan'),
        h('button', { className: 'nav-item' + (is('resources') ? ' active' : ''), onClick: nav('resources') }, 'Resources'),
        h('button', { className: 'nav-item' + (is('chat') ? ' active' : ''), onClick: nav('chat') }, 'Chat Tutor'),
        h('button', { className: 'nav-item' + (is('settings') ? ' active' : ''), onClick: nav('settings') }, 'Settings'),
      ),
      h('div', { className: 'sidebar-foot' },
        h('div', { className: 'mini-stat' }, h('span', null, 'Done'), h('strong', null, String(data.summary?.completed ?? 0))),
        h('div', { className: 'mini-stat' }, h('span', null, 'Pending'), h('strong', null, String(data.summary?.pending ?? 0))),
      )
    ),
    h('div', { className: 'main-wrap' },
      h('header', { className: 'topbar' },
        h('div', null, h('div', { className: 'page-kicker' }, '8-week mastery plan'), h('div', { className: 'page-title' }, 'Learn by building')),
        h('div', { className: 'topbar-actions' },
          h('button', { className: 'btn secondary', onClick: () => dispatch(toggleTheme()) }, theme.mode === 'dark' ? '☀ Light' : '☾ Dark')
        )
      ),
      h('main', { className: 'content' }, children)
    ),
    h('nav', { className: 'mobile-nav' },
      h('button', { className: 'mnav' + (is('dashboard') ? ' active' : ''), onClick: nav('dashboard') }, 'Home'),
      h('button', { className: 'mnav' + (is('week') ? ' active' : ''), onClick: () => dispatch(setWeek(app.weekId || 1)) }, 'Plan'),
      h('button', { className: 'mnav' + (is('chat') ? ' active' : ''), onClick: nav('chat') }, 'Chat'),
      h('button', { className: 'mnav' + (is('settings') ? ' active' : ''), onClick: nav('settings') }, 'Settings'),
    )
  )
}

function Dashboard() {
  const dispatch = useDispatch()
  const { curriculum, summary, status, error } = useSelector((s) => s.data)
  const { currentWeek, currentDay, completed } = useSelector((s) => s.settings)
  if (status === 'loading' || status === 'idle') return h('div', { className: 'card' }, 'Loading curriculum...')
  if (status === 'error') return h('div', { className: 'card', style: { color: 'var(--danger)' } }, 'Failed to load: ' + error)
  if (!curriculum) return null
  const week = curriculum.weeks.find(w=>w.id===currentWeek) || curriculum.weeks[0]
  const day = (week.days||[]).find(d=>d.day===currentDay) || (week.days||[])[0]
  const totalDays = curriculum.weeks.reduce((a,w)=>a+(w.days?.length||0),0)
  const doneDays = Object.values(completed).filter(Boolean).length
  return h('div', { className: 'stack' },
    h('section', { className: 'hero card' },
      h('div', null,
        h('div', { className: 'eyebrow' }, `Today • Week ${week.id} • Day ${day?.day || 1}`),
        h('h2', null, day?.title || week.title),
        h('p', { className: 'muted' }, 'Follow the daily plan. Use Chat for help on any topic.'),
        h('div', { className: 'today-list' },
          [['DSA', day?.dsa], ['Build', day?.build], ['English', day?.english], ['Review', day?.review]].map(([label, text]) =>
            h('div', { className: 'today-item', key: label }, h('span', { className: 'label' }, label), h('p', null, text || '-'))
          )
        ),
        (week.full_stack && week.full_stack[(day?.day||1)-1]) ? h('div', { className:'callout', style:{marginTop:'10px'} }, h('strong', null, 'Full Stack today: '), week.full_stack[(day?.day||1)-1]) : null,
        h('div', { style:{display:'flex', gap:'8px', marginTop:'14px', flexWrap:'wrap'} },
          h('button', { className:'btn primary', onClick:()=>{ dispatch(setWeek(week.id)); dispatch(setCurrent({week:week.id, day:day?.day||1})); } }, 'Open Today Plan'),
          h('button', { className:'btn secondary', onClick:()=>dispatch(navigate({page:'chat'})) }, 'Ask AI Tutor')
        )
      ),
      h('div', { className: 'hero-side' },
        h('div', { className: 'stat-grid' },
          [[String(curriculum.weeks.length), 'Weeks'], [String((curriculum.tracks||[]).length), 'Tracks'], [String(totalDays), 'Day Plans'], [String(doneDays), 'Days Done']].map(([n, l]) =>
            h('div', { className: 'stat', key: l }, h('div', { className: 'stat-num' }, n), h('div', { className: 'stat-label' }, l))
          )
        ),
        h('div', { className:'card', style:{padding:'14px', boxShadow:'none'} },
          h('div', { className:'small muted', style:{marginBottom:'8px'} }, 'Current focus'),
          h('div', { style:{fontWeight:700, marginBottom:'6px'} }, `Week ${week.id}: ${week.title}`),
          h('div', { className:'small muted' }, `Day ${day?.day||1}: ${day?.title||''}`)
        )
      )
    ),
    h('section', { className:'card' },
      h('div', { className:'section-head' }, h('h3', null, 'Tracks Covered (Clear Roadmap)'), h('p', { className:'muted' }, 'This program includes all core tracks with day-by-day tasks and free resources.')),
      h('div', { style:{display:'flex', gap:'8px', flexWrap:'wrap'} },
        (curriculum.tracks||[]).map((t,i)=>h('span', { key:i, className:'pill' }, t))
      )
    ),
    h('section', null,
      h('div', { className: 'section-head' }, h('h3', null, '8-Week Roadmap (Day-by-Day)'), h('p', { className: 'muted' }, 'Each week has daily DSA, Build, Full Stack, English/Interview tasks and resources.')),
      h('div', { className: 'week-grid' },
        curriculum.weeks.map((w) => h('button', { key: w.id, className: 'week-card', onClick: () => dispatch(setWeek(w.id)) },
          h('div', { className: 'week-card-top' }, h('span', { className: 'pill' }, `Week ${w.id}`), h('span', { className: 'muted small' }, `${(w.days||[]).length} days`)),
          h('h4', null, w.title),
          h('p', { className: 'muted small' }, w.goal),
          h('div', { className: 'week-card-foot' }, h('span', { className: 'tag' }, w.milestone), h('span', { className: 'arrow' }, '→'))
        ))
      )
    )
  )
}

function WeekView() {
  const dispatch = useDispatch()
  const { curriculum, status } = useSelector((s) => s.data)
  const weekId = useSelector((s) => s.app.weekId)
  const { currentDay, completed } = useSelector((s) => s.settings)
  const week = useMemo(() => curriculum?.weeks.find((w) => w.id === weekId) || curriculum?.weeks[0], [curriculum, weekId])
  const [dayId, setDayId] = useState(currentDay || 1)
  useEffect(() => { setDayId(1) }, [weekId])
  if (status !== 'ready' || !week) return h('div', { className: 'card' }, 'Loading...')
  const list = (items=[]) => h('ul', { className: 'list' }, items.map((it, i) => h('li', { key: i }, it)))
  const day = (week.days||[]).find(d=>d.day===dayId) || (week.days||[])[0]
  const doneKey = `${week.id}-${day?.day}`
  const isDone = !!completed[doneKey]
  const completedCount = (week.days||[]).filter(d=>completed[`${week.id}-${d.day}`]).length
  return h('div', { className: 'stack' },
    h('div', { className: 'week-pills' }, curriculum.weeks.map((w) =>
      h('button', { key: w.id, className: 'week-pill' + (w.id === week.id ? ' active' : ''), onClick: () => dispatch(setWeek(w.id)) }, `W${w.id}`)
    )),
    h('section', { className: 'card' },
      h('div', { className: 'eyebrow' }, `Week ${week.id} / 8`),
      h('h2', null, week.title),
      h('p', { className: 'muted' }, week.goal),
      h('div', { className: 'milestone-banner' }, h('span', { className: 'label' }, 'Milestone'), h('strong', null, week.milestone), h('span', { className:'muted small', style:{marginLeft:'auto'} }, `${completedCount}/${(week.days||[]).length} days done`))
    ),
    h('section', { className: 'card' },
      h('div', { className:'section-head', style:{marginBottom:'10px'} }, h('h3', null, 'Day-by-Day Plan'), h('p', { className:'muted small' }, 'Select a day and complete tasks. Progress is saved on this device.')),
      h('div', { style:{display:'flex', gap:'8px', flexWrap:'wrap', marginBottom:'14px'} },
        (week.days||[]).map(d => {
          const dk = `${week.id}-${d.day}`
          const done = !!completed[dk]
          return h('button', { key:d.day, className:'week-pill' + (d.day===day?.day?' active':''), onClick:()=>setDayId(d.day), title:d.title }, `${done ? '✓ ' : ''}Day ${d.day}`)
        })
      ),
      day && h('div', { className:'card', style:{boxShadow:'none', background:'var(--bg2)'} },
        h('div', { style:{display:'flex', justifyContent:'space-between', gap:'10px', alignItems:'flex-start', flexWrap:'wrap'} },
          h('div', null, h('div', { className:'eyebrow' }, `Day ${day.day} • ${day.est_hours || 10} hrs`), h('h3', { style:{marginBottom:'4px'} }, day.title)),
          h('button', { className:'btn ' + (isDone ? 'secondary' : 'primary'), onClick:()=>{ dispatch(toggleDayComplete(doneKey)); dispatch(setCurrent({week:week.id, day:day.day})) } }, isDone ? 'Completed ✓' : 'Mark day complete')
        ),
        h('div', { className:'today-list', style:{marginTop:'10px'} },
          [['DSA', day.dsa], ['Build', day.build], ['English', day.english], ['Review', day.review]].map(([label,text]) =>
            h('div', { className:'today-item', key:label }, h('span', { className:'label' }, label), h('p', null, text))
          )
        ),
        (week.full_stack && week.full_stack[day.day-1]) ? h('div', { className:'callout', style:{marginTop:'10px'} }, h('strong', null, 'Full Stack (today): '), week.full_stack[day.day-1]) : null
      )
    ),
    h('div', { className: 'two-col' },
      h('section', { className: 'card' },
        h('h3', null, 'DSA Focus'), h('p', { className: 'muted small' }, 'Target: ' + week.dsa.target),
        h('h4', { className: 'sub' }, 'Topics'), list(week.dsa.topics),
        h('h4', { className: 'sub' }, 'Practice'), list(week.dsa.problems)
      ),
      h('section', { className: 'card' },
        h('h3', null, 'Build (portfolio)'), h('p', null, h('strong', null, week.build.name)),
        h('p', { className: 'muted small code' }, week.build.path), list(week.build.tasks)
      )
    ),
    h('div', { className: 'two-col' },
      h('section', { className: 'card' },
        h('h3', null, 'Track focus'),
        h('h4', { className: 'sub' }, 'AI Engineering'), list(week.ai_engineering),
        h('h4', { className: 'sub' }, 'Agentic AI'), list(week.agentic_ai),
        h('h4', { className: 'sub' }, 'FDE (Forward Deployed Engineering)'), list(week.fde),
        h('h4', { className: 'sub' }, 'Full Stack Engineering'), list(week.full_stack || []),
        h('h4', { className: 'sub' }, 'English & Communication'), list(week.english_communication || [])
      ),
      h('section', { className: 'card' },
        h('h3', null, 'Done gate'), list(week.gate),
        h('div', { className: 'callout' }, 'When done: log evidence + weak spots in ', h('code', null, 'PROGRESS.md'), '. Use Chat for mock interview practice and explanations.')
      )
    ),
    h('section', { className: 'card' },
      h('h3', null, `Free resources (Week ${week.id})`),
      h('div', { className: 'resource-grid' }, week.resources.map((r, i) =>
        h('a', { key: i, className: 'resource', href: r.url, target: '_blank', rel: 'noreferrer noopener' }, r.label)
      ))
    )
  )
}

function ResourcesPage() {
  const { curriculum, status } = useSelector((s) => s.data)
  if (status !== 'ready' || !curriculum) return h('div', { className: 'card' }, 'Loading...')
  return h('div', { className: 'stack' },
    h('section', { className: 'card' }, h('div', { className: 'eyebrow' }, 'Open-access only'), h('h2', null, 'Resources'), h('p', { className: 'muted' }, 'Free docs, courses, papers, and tools used across the 8-week plan.')),
    h('section', { className: 'card' },
      h('h3', null, 'Core stack'),
      h('div', { className: 'resource-grid' }, curriculum.global_resources.map((r, i) => h('a', { key: i, className: 'resource', href: r.url, target: '_blank', rel: 'noreferrer noopener' }, r.label)))
    ),
    h('section', { className: 'card' },
      h('h3', null, 'Full Stack Engineering'),
      h('p', { className:'muted small', style:{marginBottom:'10px'} }, 'Frontend + backend + DB + deployment skills to build complete AI products.'),
      h('div', { className: 'resource-grid' }, (curriculum.full_stack_resources||[]).map((r, i) => h('a', { key: i, className: 'resource', href: r.url, target: '_blank', rel: 'noreferrer noopener' }, r.label)))
    ),
    h('section', { className: 'card' },
      h('h3', null, 'English Communication & Interview'),
      h('p', { className:'muted small', style:{marginBottom:'10px'} }, 'Daily practice: speaking, listening, vocabulary, interview stories, and mock interviews.'),
      h('div', { className: 'resource-grid' }, (curriculum.english_resources||[]).map((r, i) => h('a', { key: i, className: 'resource', href: r.url, target: '_blank', rel: 'noreferrer noopener' }, r.label)))
    ),
    h('section', { className: 'card' },
      h('h3', null, 'By week'),
      h('div', { className: 'stack' }, curriculum.weeks.map((w) =>
        h('div', { key: w.id, className: 'week-resource-block' },
          h('div', { className: 'week-resource-head' }, h('span', { className: 'pill' }, `Week ${w.id}`), h('strong', null, w.title)),
          h('div', { className: 'resource-grid' }, w.resources.map((r, i) => h('a', { key: i, className: 'resource', href: r.url, target: '_blank', rel: 'noreferrer noopener' }, r.label)))
        )
      ))
    )
  )
}

function ChatPage() {
  const dispatch = useDispatch()
  const { messages, sending, model, apiBase } = useSelector((s) => s.chat)
  const settingsApiBase = useSelector((s) => s.settings.apiBase)
  const effectiveApiBase = apiBase || settingsApiBase
  const [text, setText] = useState('')
  const endRef = useRef(null)
  useEffect(() => { endRef.current?.scrollIntoView({ behavior: 'smooth' }) }, [messages, sending])
  const onSend = (e) => {
    e.preventDefault()
    const msg = text.trim()
    if (!msg || sending) return
    dispatch(addUserMessage(msg))
    setText('')
    dispatch(sendChat({ message: msg, model, apiBase: effectiveApiBase }))
  }
  return h('div', { className: 'stack' },
    h('section', { className: 'card chat-shell' },
      h('div', { className: 'chat-head' },
        h('div', null,
          h('div', { className: 'eyebrow' }, 'AI assistant'),
          h('h2', null, 'Chat Tutor'),
          h('p', { className: 'muted small' }, 'Ask anything — coding, DSA, AI engineering, agents, FDE, or general questions.')
        ),
        h('div', { className: 'chat-controls' },
          h('button', { className: 'btn secondary', type: 'button', onClick: () => dispatch(clearChat()) }, 'Clear chat')
        )
      ),
      h('div', { className: 'messages', role: 'log', 'aria-live': 'polite' },
        messages.map((m, i) => h('div', { key: i, className: `msg ${m.role}` }, h('div', { className: 'bubble' }, m.text))),
        sending ? h('div', { className: 'msg assistant' }, h('div', { className: 'bubble muted' }, 'Thinking...')) : null,
        h('div', { ref: endRef })
      ),
      h('form', { className: 'chat-form', onSubmit: onSend },
        h('textarea', { value: text, onChange: (e) => setText(e.target.value), placeholder: "e.g. I'm stuck on Two Sum. My idea is...", rows: 3 }),
        h('button', { className: 'btn primary', type: 'submit', disabled: sending || !text.trim() }, sending ? 'Sending...' : 'Send')
      ),
      h('div', { className: 'status-line' }, 'Tip: ask "review my code" or "give me a hint" — I will not dump full solutions unless you ask.')
    )
  )
}


function SettingsPage() {
  const dispatch = useDispatch()
  const apiBase = useSelector((s) => s.settings.apiBase)
  const { completed, currentWeek, currentDay } = useSelector((s) => s.settings)
  const [status, setStatus] = useState('')
  const [testing, setTesting] = useState(false)
  const totalDone = Object.values(completed).filter(Boolean).length
  const test = async () => {
    setTesting(true); setStatus('Testing...')
    try {
      const base = (apiBase || '').replace(/\/$/, '')
      const r = await fetch(base + '/api/status')
      const d = await r.json()
      if (!r.ok) throw new Error(d.error || 'Failed')
      setStatus(`Connected ✅ gemini_configured=${d.gemini_configured} model=${d.model}`)
    } catch (e) { setStatus('Connection failed: ' + e.message) }
    finally { setTesting(false) }
  }
  return h('div', { className:'stack' },
    h('section', { className:'card' },
      h('div', { className:'eyebrow' }, 'Setup'),
      h('h2', null, 'Settings & Backend Connection'),
      h('p', { className:'muted' }, 'Connect the frontend to your backend for chat. The roadmap works without backend.')
    ),
    h('section', { className:'card' },
      h('h3', null, 'Backend connection'),
      h('p', { className:'muted small', style:{marginBottom:'10px'} }, 'GitHub Pages is frontend-only. For chat, use your Render backend URL. Local app can leave this empty (same server).'),
      h('label', { className:'field', style:{maxWidth:'560px'} },
        h('span', null, 'Backend URL'),
        h('input', { value: apiBase, onChange:(e)=>dispatch(setApiBase(e.target.value)), placeholder:'https://ai-tutor-s8gs.onrender.com' })
      ),
      h('div', { style:{display:'flex', gap:'8px', marginTop:'12px', flexWrap:'wrap'} },
        h('button', { className:'btn primary', onClick:test, disabled:testing }, testing ? 'Testing...' : 'Test connection'),
        h('button', { className:'btn secondary', onClick:()=>{ localStorage.removeItem('ai-tutor-completed'); location.reload() } }, 'Reset progress')
      ),
      status ? h('div', { className:'callout', style:{marginTop:'12px'} }, status) : null
    ),
    h('section', { className:'card' },
      h('h3', null, 'How to connect (Render)'),
      h('ol', { className:'list' },
        h('li', null, 'Open Render dashboard → your AI-Tutor service → Environment.'),
        h('li', null, 'Add ', h('code', null, 'GEMINI_API_KEY'), ' = your Gemini key. (Optional ', h('code', null, 'GEMINI_MODEL'), '=gemini-3.5-flash-lite)'),
        h('li', null, 'Save and deploy latest commit.'),
        h('li', null, 'Copy backend URL (example: https://ai-tutor-s8gs.onrender.com) and paste above.'),
        h('li', null, 'Click Test connection. You should see gemini_configured=true.'),
      ),
      h('div', { className:'callout' }, 'Mobile: open this app URL, set backend URL once, then Add to Home Screen.')
    ),
    h('section', { className:'card' },
      h('h3', null, 'Progress'),
      h('p', { className:'muted' }, `Current: Week ${currentWeek}, Day ${currentDay}. Completed days: ${totalDone}. Progress is saved in this browser.`)
    )
  )
}
function App() {
  const dispatch = useDispatch()
  const mode = useSelector((s) => s.theme.mode)
  const status = useSelector((s) => s.data.status)
  const page = useSelector((s) => s.app.page)
  useEffect(() => { document.documentElement.dataset.theme = mode }, [mode])
  useEffect(() => { if (status === 'idle') dispatch(fetchBootstrap()) }, [status, dispatch])
  let pageEl = h(Dashboard)
  if (page === 'week') pageEl = h(WeekView)
  if (page === 'resources') pageEl = h(ResourcesPage)
  if (page === 'chat') pageEl = h(ChatPage)
  if (page === 'settings') pageEl = h(SettingsPage)
  return h(Layout, null, pageEl)
}

createRoot(document.getElementById('root')).render(h(React.StrictMode, null, h(Provider, { store }, h(App))))
