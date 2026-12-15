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

// --- App slice (Redux) ---
const appSlice = createSlice({
  name: 'app',
  initialState: { page: 'dashboard', weekId: 1 },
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
      body: JSON.stringify({ message, model }),
    })
    const textBody = await res.text()
    let data
    try { data = JSON.parse(textBody) } catch {
      return rejectWithValue({ error: `Server returned non-JSON (HTTP ${res.status}).`, hint: `Backend URL is wrong or not deployed. Use your Render URL (e.g. https://ai-tutor-xxxx.onrender.com). Current: ${url}` })
    }
    if (!res.ok) return rejectWithValue(data)
    return data
  } catch (e) { return rejectWithValue({ error: e.message, hint: 'Check Backend URL / internet. On GitHub Pages you must set your Render backend URL.' }) }
})
const chatSlice = createSlice({
  name: 'chat',
  initialState: {
    messages: [{ role: 'assistant', text: "I'm your AI tutor. Tell me what you're stuck on (DSA, Python, RAG, agents, FDE). I'll guide you with questions first — no full solutions unless you ask." }],
    model: localStorage.getItem('ai-tutor-model') || 'gemini-3.5-flash-lite',
    apiBase: localStorage.getItem('ai-tutor-api-base') || 'https://ai-tutor-s8gs.onrender.com',
    sending: false,
  },
  reducers: {
    addUserMessage(s, a) { s.messages.push({ role: 'user', text: a.payload }) },
    setModel(s, a) { s.model = a.payload; localStorage.setItem('ai-tutor-model', a.payload) },
    setApiBase(s, a) { s.apiBase = a.payload; localStorage.setItem('ai-tutor-api-base', a.payload) },
    clearChat(s) { s.messages = [s.messages[0]] },
  },
  extraReducers: (b) => {
    b.addCase(sendChat.pending, (s) => { s.sending = true })
    b.addCase(sendChat.fulfilled, (s, a) => { s.sending = false; s.messages.push({ role: 'assistant', text: a.payload.reply || '(empty response)' }) })
    b.addCase(sendChat.rejected, (s, a) => { s.sending = false; const e = a.payload || {}; s.messages.push({ role: 'assistant', text: `Error: ${e.error || 'Request failed'}${e.hint ? '\n' + e.hint : ''}` }) })
  },
})
const { addUserMessage, setModel, setApiBase, clearChat } = chatSlice.actions

const store = configureStore({ reducer: { theme: themeSlice.reducer, app: appSlice.reducer, data: dataSlice.reducer, chat: chatSlice.reducer } })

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
        h('div', null, h('div', { className: 'brand-title' }, 'AI Tutor'), h('div', { className: 'brand-sub' }, 'DSA | AI Eng | Agentic | FDE'))
      ),
      h('nav', { className: 'nav' },
        h('button', { className: 'nav-item' + (is('dashboard') ? ' active' : ''), onClick: nav('dashboard') }, 'Dashboard'),
        h('button', { className: 'nav-item' + (is('week') ? ' active' : ''), onClick: () => dispatch(setWeek(app.weekId || 1)) }, '8-Week Plan'),
        h('button', { className: 'nav-item' + (is('resources') ? ' active' : ''), onClick: nav('resources') }, 'Resources'),
        h('button', { className: 'nav-item' + (is('chat') ? ' active' : ''), onClick: nav('chat') }, 'Chat Tutor'),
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
      h('button', { className: 'mnav' + (is('resources') ? ' active' : ''), onClick: nav('resources') }, 'Resources'),
      h('button', { className: 'mnav' + (is('chat') ? ' active' : ''), onClick: nav('chat') }, 'Chat'),
    )
  )
}

function Dashboard() {
  const dispatch = useDispatch()
  const { curriculum, today, summary, status, error } = useSelector((s) => s.data)
  if (status === 'loading' || status === 'idle') return h('div', { className: 'card' }, 'Loading curriculum...')
  if (status === 'error') return h('div', { className: 'card', style: { color: 'var(--danger)' } }, 'Failed to load: ' + error)
  if (!curriculum) return null
  return h('div', { className: 'stack' },
    h('section', { className: 'hero card' },
      h('div', null,
        h('div', { className: 'eyebrow' }, `Today • Week ${today.week}`),
        h('h2', null, today.title),
        h('p', { className: 'muted' }, 'Follow the plan: 1 DSA + 1 build block every day. Use Chat for hints (Socratic).'),
        h('div', { className: 'today-list' },
          [['DSA', today.dsa], ['Build', today.build], ['Review', today.review]].map(([label, text]) =>
            h('div', { className: 'today-item', key: label }, h('span', { className: 'label' }, label), h('p', null, text))
          )
        )
      ),
      h('div', { className: 'hero-side' },
        h('div', { className: 'stat-grid' },
          [['8', 'Weeks'], ['4', 'Tracks'], [String(summary.completed), 'Done'], [String(summary.pending), 'Pending']].map(([n, l]) =>
            h('div', { className: 'stat', key: l }, h('div', { className: 'stat-num' }, n), h('div', { className: 'stat-label' }, l))
          )
        ),
        h('button', { className: 'btn primary full', onClick: () => dispatch(setWeek(1)) }, 'Start Week 1')
      )
    ),
    h('section', null,
      h('div', { className: 'section-head' }, h('h3', null, '8-Week Roadmap'), h('p', { className: 'muted' }, 'Every week ships a portfolio artifact.')),
      h('div', { className: 'week-grid' },
        curriculum.weeks.map((w) => h('button', { key: w.id, className: 'week-card', onClick: () => dispatch(setWeek(w.id)) },
          h('div', { className: 'week-card-top' }, h('span', { className: 'pill' }, `Week ${w.id}`), h('span', { className: 'muted small' }, w.dsa.target)),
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
  const week = useMemo(() => curriculum?.weeks.find((w) => w.id === weekId) || curriculum?.weeks[0], [curriculum, weekId])
  if (status !== 'ready' || !week) return h('div', { className: 'card' }, 'Loading...')
  const list = (items) => h('ul', { className: 'list' }, items.map((it, i) => h('li', { key: i }, it)))
  return h('div', { className: 'stack' },
    h('div', { className: 'week-pills' }, curriculum.weeks.map((w) =>
      h('button', { key: w.id, className: 'week-pill' + (w.id === week.id ? ' active' : ''), onClick: () => dispatch(setWeek(w.id)) }, `W${w.id}`)
    )),
    h('section', { className: 'card' },
      h('div', { className: 'eyebrow' }, `Week ${week.id} / 8`),
      h('h2', null, week.title),
      h('p', { className: 'muted' }, week.goal),
      h('div', { className: 'milestone-banner' }, h('span', { className: 'label' }, 'Milestone'), h('strong', null, week.milestone))
    ),
    h('div', { className: 'two-col' },
      h('section', { className: 'card' },
        h('h3', null, 'DSA (daily)'), h('p', { className: 'muted small' }, 'Target: ' + week.dsa.target),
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
        h('h4', { className: 'sub' }, 'FDE'), list(week.fde)
      ),
      h('section', { className: 'card' },
        h('h3', null, 'Done gate'), list(week.gate),
        h('div', { className: 'callout' }, 'When done: log evidence + weak spots in ', h('code', null, 'PROGRESS.md'), '.')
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
  const [text, setText] = useState('')
  const endRef = useRef(null)
  useEffect(() => { endRef.current?.scrollIntoView({ behavior: 'smooth' }) }, [messages, sending])
  const onSend = (e) => {
    e.preventDefault()
    const msg = text.trim()
    if (!msg || sending) return
    dispatch(addUserMessage(msg))
    setText('')
    dispatch(sendChat({ message: msg, model, apiBase }))
  }
  return h('div', { className: 'stack' },
    h('section', { className: 'card chat-shell' },
      h('div', { className: 'chat-head' },
        h('div', null,
          h('div', { className: 'eyebrow' }, 'Socratic tutor • Gemini'),
          h('h2', null, 'Chat Tutor'),
          h('p', { className: 'muted small' }, 'Ask for hints, code reviews, or concept explanations. I guide first — no full solutions unless you ask.')
        ),
        h('div', { className: 'chat-controls' },
          h('label', { className: 'field' }, h('span', null, 'Model'),
            h('input', { value: model, onChange: (e) => dispatch(setModel(e.target.value)), placeholder: 'gemini-3.5-flash-lite' })
          ),
          h('label', { className: 'field' }, h('span', null, 'Backend URL (Render)'),
            h('input', { value: apiBase, onChange: (e) => dispatch(setApiBase(e.target.value)), placeholder: 'https://your-app.onrender.com' })
          ),
          h('button', { className: 'btn secondary', type: 'button', onClick: () => dispatch(clearChat()) }, 'Clear')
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
  return h(Layout, null, pageEl)
}

createRoot(document.getElementById('root')).render(h(React.StrictMode, null, h(Provider, { store }, h(App))))
