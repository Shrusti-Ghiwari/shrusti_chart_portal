import React, {useState, useEffect} from 'react'
import axios from 'axios'
export default function ChatPage(){
  const [conversationId, setConversationId] = useState(null)
  const [messages, setMessages] = useState([])
  const [input, setInput] = useState('')
  const [title, setTitle] = useState('')

  async function startConversation(){
    try {
      const res = await axios.post('/api/conversations/', { title: title || 'Untitled' })
      setConversationId(res.data.id)
      setMessages([])
    } catch(e){
      alert('Start failed. Is backend running?')
    }
  }

  async function sendMessage(){
    if(!conversationId){ alert('Start a conversation first'); return; }
    await axios.post('/api/messages/', { conversation: conversationId, sender:'user', content: input })
    const r = await axios.get(`/api/conversations/${conversationId}/`)
    setMessages(r.data.messages)
    setInput('')
  }

  async function endConversation(){
    if(!conversationId) return;
    await axios.post(`/api/conversations/${conversationId}/end/`)
    const r = await axios.get(`/api/conversations/${conversationId}/`)
    setMessages(r.data.messages)
    alert('Conversation ended and summarized.')
  }

  useEffect(()=>{
    let t;
    if(conversationId){
      t = setInterval(async ()=> {
        try {
          const r = await axios.get(`/api/conversations/${conversationId}/`)
          setMessages(r.data.messages)
        } catch(e){}
      }, 3000)
    }
    return ()=> clearInterval(t)
  }, [conversationId])

  return (
    <div style={{display:'flex', flexDirection:'column', height:'80vh', padding:20}}>
      <div style={{marginBottom:12}}>
        <input placeholder="Conversation title (optional)" value={title} onChange={e=>setTitle(e.target.value)} />
        <button onClick={startConversation}>Start</button>
        <button onClick={endConversation}>End</button>
      </div>
      <div style={{flex:1, overflowY:'auto', background:'#f7f7f7', padding:12, borderRadius:6}}>
        {messages.map(m => (
          <div key={m.id} style={{textAlign: m.sender==='user' ? 'right' : 'left', margin:'8px 0'}}>
            <div style={{display:'inline-block', padding:8, borderRadius:6, background: m.sender==='user' ? '#dbeafe' : '#fff'}}>
              {m.content}
            </div>
          </div>
        ))}
      </div>
      <div style={{marginTop:8}}>
        <input placeholder="Type message..." value={input} onChange={e=>setInput(e.target.value)} />
        <button onClick={sendMessage}>Send</button>
      </div>
    </div>
  )
}
