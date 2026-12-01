import { useEffect, useRef, useState } from 'react'
import { ArrowUp, BookOpen, Check, FileText, LoaderCircle, Plus, Sparkles, UploadCloud } from 'lucide-react'

const API = import.meta.env.VITE_API_URL || 'http://localhost:8000/api'

function App() {
  const [documents, setDocuments] = useState([])
  const [messages, setMessages] = useState([])
  const [question, setQuestion] = useState('')
  const [busy, setBusy] = useState(false)
  const [uploading, setUploading] = useState(false)
  const [error, setError] = useState('')
  const fileRef = useRef(null)
  const endRef = useRef(null)

  async function refreshDocuments() {
    try {
      const response = await fetch(`${API}/documents`)
      if (!response.ok) throw new Error('Could not load documents')
      setDocuments((await response.json()).documents)
    } catch (e) { setError(e.message) }
  }

  useEffect(() => { refreshDocuments() }, [])
  useEffect(() => { endRef.current?.scrollIntoView({ behavior: 'smooth' }) }, [messages])

  async function upload(file) {
    if (!file) return
    setError(''); setUploading(true)
    const body = new FormData(); body.append('file', file)
    try {
      const response = await fetch(`${API}/documents`, { method: 'POST', body })
      const data = await response.json()
      if (!response.ok) throw new Error(data.detail || 'Upload failed')
      await refreshDocuments()
    } catch (e) { setError(e.message) }
    finally { setUploading(false); if (fileRef.current) fileRef.current.value = '' }
  }

  async function ask(text = question) {
    const value = text.trim()
    if (!value || busy) return
    setError(''); setQuestion(''); setBusy(true)
    setMessages(items => [...items, { role: 'user', content: value }, { role: 'assistant', loading: true }])
    try {
      const response = await fetch(`${API}/query`, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ question: value }) })
      const data = await response.json()
      if (!response.ok) throw new Error(data.detail || 'Could not get an answer')
      setMessages(items => [...items.slice(0, -1), { role: 'assistant', content: data.answer, sources: data.sources || [] }])
    } catch (e) {
      setMessages(items => items.slice(0, -1)); setError(e.message)
    } finally { setBusy(false) }
  }

  return <div className="app-shell">
    <aside className="sidebar">
      <a className="brand" href="#"><span className="brand-mark"><BookOpen size={18} /></span><span>papertrail<span className="brand-dot">.</span></span></a>
      <button className="new-chat" onClick={() => { setMessages([]); setError('') }}><Plus size={17} /> New conversation</button>
      <div className="side-label">YOUR LIBRARY <span>{documents.length}</span></div>
      <div className="document-list">
        {documents.map(doc => <div className="document-item" key={doc.name}><span className="pdf-icon"><FileText size={16} /></span><span className="doc-name" title={doc.name}>{doc.name.replace(/^[a-f0-9]{32}_/, '')}</span><Check className="doc-check" size={14} /></div>)}
        {!documents.length && <p className="empty-docs">Your PDFs will appear here.</p>}
      </div>
      <button className="add-doc" onClick={() => fileRef.current?.click()} disabled={uploading}><span className="add-icon">{uploading ? <LoaderCircle className="spin" size={16} /> : <UploadCloud size={16} />}</span><span>{uploading ? 'Adding document…' : 'Add a document'}</span><Plus size={15} className="add-plus" /></button>
      <input ref={fileRef} type="file" accept="application/pdf,.pdf" hidden onChange={e => upload(e.target.files?.[0])} />
      <div className="sidebar-bottom"><div className="avatar">K</div><div><strong>Workspace</strong><small>Personal library</small></div><span className="online-dot" /></div>
    </aside>
    <main className="main-panel">
      <header className="topbar"><div className="breadcrumb">Workspace <span>/</span> <b>Ask your documents</b></div><div className="secure"><span /> Private workspace</div></header>
      <section className={`conversation ${messages.length ? 'has-messages' : ''}`}>
        {messages.length === 0 ? <div className="welcome">
          <div className="welcome-mark"><Sparkles size={20} /></div>
          <div className="eyebrow">YOUR DOCUMENTS, IN CONTEXT</div>
          <h1>Good questions<br />start with <em>your sources.</em></h1>
          <p>Ask anything across your documents. Papertrail finds the relevant passages and gives you a clear answer.</p>
          <div className="suggestions-label">TRY ASKING</div>
          <div className="suggestions">{['Summarize the key ideas', 'What are the main topics?', 'Compare the documents'].map(s => <button key={s} onClick={() => ask(s)}>{s}<span>↗</span></button>)}</div>
          {!documents.length && <div className="upload-hint"><UploadCloud size={16} /> Add a PDF from the left to get started</div>}
        </div> : <div className="messages">{messages.map((message, index) => <div className={`message ${message.role}`} key={index}>{message.role === 'assistant' && <div className="assistant-mark"><Sparkles size={15} /></div>}<div className="message-body">{message.role === 'user' && <div className="message-label">YOU</div>}{message.loading ? <div className="thinking"><span /><span /><span /> Thinking through your documents</div> : <><div className="message-content">{message.content}</div>{message.sources?.length > 0 && <div className="sources"><div className="sources-heading">SOURCES</div>{message.sources.map((source, i) => <div className="source" key={`${source.source}-${source.page}-${i}`}><FileText size={14} /><span>{source.source?.split(/[\\/]/).pop()?.replace(/^[a-f0-9]{32}_/, '') || 'Document'}{source.page != null ? ` · page ${Number(source.page) + 1}` : ''}</span></div>)}</div>}</>}</div></div>)}</div>}
        {error && <div className="error-banner">{error}</div>}
        <div ref={endRef} />
      </section>
      <footer className="composer-wrap"><form className="composer" onSubmit={e => { e.preventDefault(); ask() }}><textarea aria-label="Ask your documents" placeholder="Ask a question about your documents…" value={question} onChange={e => setQuestion(e.target.value)} onKeyDown={e => { if (e.key === 'Enter' && !e.shiftKey) { e.preventDefault(); ask() } }} rows="1" /><div className="composer-bottom"><span><span className="composer-dot" /> Answers grounded in your library</span><button type="submit" disabled={!question.trim() || busy} aria-label="Send question">{busy ? <LoaderCircle size={17} className="spin" /> : <ArrowUp size={18} />}</button></div></form><div className="footnote">Papertrail can make mistakes. Check important details against the source documents.</div></footer>
    </main>
  </div>
}

export default App
