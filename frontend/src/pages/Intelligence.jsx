import React, {useState} from 'react'
import axios from 'axios'
export default function Intelligence(){
  const [query, setQuery] = useState('')
  const [answer, setAnswer] = useState(null)
  const [results, setResults] = useState([])

  async function askQuery(){
    try {
      const sr = await axios.get('/api/conversations/search_semantic/', { params: { q: query }})
      setResults(sr.data.results || [])
      const composeResp = await axios.post('/api/ai_query/', { query, context: sr.data.results })
      setAnswer(composeResp.data.answer)
    } catch(e){
      alert('Query failed. Is backend running?')
    }
  }

  return (
    <div style={{padding:20}}>
      <h2>Ask about past conversations</h2>
      <div>
        <input value={query} onChange={e=>setQuery(e.target.value)} />
        <button onClick={askQuery}>Ask</button>
      </div>
      {answer && <div style={{marginTop:12, padding:12, background:'#fff', borderRadius:6}}><strong>Answer</strong><div>{answer}</div></div>}
      <div style={{marginTop:12}}>
        <h4>Relevant excerpts</h4>
        {results.map((r,i)=>(
          <div key={i} style={{padding:8, background:'#fff', marginTop:8}}>{r.text}<div style={{fontSize:12,color:'#666'}}>Conv: {r.get('conversation_id')}</div></div>
        ))}
      </div>
    </div>
  )
}
