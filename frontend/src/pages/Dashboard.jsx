import React, { useEffect, useState } from 'react'
import axios from 'axios'
export default function Dashboard(){
  const [convos, setConvos] = useState([])
  useEffect(()=> {
    axios.get('/api/conversations/').then(r=> setConvos(r.data)).catch(()=>{})
  }, [])
  return (
    <div style={{padding:20}}>
      <h1>Conversations</h1>
      {convos.length===0 && <div>No conversations yet</div>}
      {convos.map(c=>(
        <div key={c.id} style={{background:'#fff', padding:12, marginTop:8, borderRadius:6}}>
          <div><strong>{c.title || `Conversation ${c.id}`}</strong></div>
          <div style={{fontSize:12, color:'#666'}}>{c.start_time}</div>
          <div style={{marginTop:6}}>{c.summary ? c.summary.slice(0,200) + '...' : 'No summary yet'}</div>
        </div>
      ))}
    </div>
  )
}
