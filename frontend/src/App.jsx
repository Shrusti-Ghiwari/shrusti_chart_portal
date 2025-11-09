import React from 'react'
import { BrowserRouter, Routes, Route, Link } from 'react-router-dom'
import Dashboard from './pages/Dashboard'
import ChatPage from './pages/ChatPage'
import Intelligence from './pages/Intelligence'

export default function App(){
  return (
    <BrowserRouter>
      <div className="min-h-screen bg-gray-100">
        <nav className="p-4 bg-white shadow flex gap-4">
          <Link to="/">Dashboard</Link>
          <Link to="/chat">Chat</Link>
          <Link to="/intelligence">Conversation Intelligence</Link>
        </nav>
        <Routes>
          <Route path="/" element={<Dashboard/>}/>
          <Route path="/chat" element={<ChatPage/>}/>
          <Route path="/intelligence" element={<Intelligence/>}/>
        </Routes>
      </div>
    </BrowserRouter>
  )
}
