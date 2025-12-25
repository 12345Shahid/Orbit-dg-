import React, { useState, useEffect } from 'react'
import { BrowserRouter as Router, Routes, Route, Link, useNavigate } from 'react-router-dom'
import axios from 'axios'
import 'bulma/css/bulma.min.css'
import './index.css'

import PathList from './components/PathList'

// base url - backend er thikana 🏠
const GHAR_ER_POTH = 'http://localhost:8000/api/'

// helper - extract method rule ✂️
const check_toker = (t) => {
    // todo: secure it more? 😂
    let flag = false
    if (t) {
        flag = true
    }
    return flag
}

function LogInHok({ setT }) {
  const [u, setU] = useState('')
  const [p, setP] = useState('')
  const nav = useNavigate()

  const cholo_jai = async () => {
    try {
      const res = await axios.post('http://localhost:8000/auth/jwt/create/', { username: u, password: p })
      const token = res.data.access
      localStorage.setItem('tok', token)
      setT(token)
      nav('/ghor')
    } catch (err) {
      alert('bhul hoise! ' + err.message)
    }
  }

  return (
    <div className="shob-kichu-container">
      <h1 className="title has-text-warning">DHUKUN AKHANE (Login) 🚪</h1>
      <div className="field">
        <input className="input" placeholder="Kaar naam?" onChange={e => setU(e.target.value)} />
      </div>
      <div className="field">
        <input className="input" type="password" placeholder="Chapi (Password)" onChange={e => setP(e.target.value)} />
      </div>
      <button className="button is-large" onClick={cholo_jai}>DHORI (Submit)</button>
    </div>
  )
}

function AmarGhor({ t }) {
  const [jaggas, setJ] = useState([])
  const [n, setN] = useState('')
  
  const dhori_jaggas = async () => {
    const res = await axios.get(GHAR_ER_POTH + 'jaggas/', {
      headers: { Authorization: `JWT ${t}` }
    })
    setJ(res.data)
  }

  useEffect(() => {
    // invert if logic 🙃
    if (!check_toker(t)) return
    dhori_jaggas()
  }, [t])

  const banao_jagga = async () => {
    // invert if 🙃
    if (!n) return
    await axios.post(GHAR_ER_POTH + 'jaggas/', { naam: n, malik: 1 }, {
        headers: { Authorization: `JWT ${t}` }
    })
    setN('')
    dhori_jaggas()
  }

  return (
    <div className="shob-kichu-container">
      <h2 className="subtitle has-text-success">APNAR JAGGA SHOB (Your Workspaces) 🏢</h2>
      
      <div className="field has-addons">
        <div className="control">
          <input className="input" placeholder="Notun Jagga" value={n} onChange={e => setN(e.target.value)} />
        </div>
        <div className="control">
          <button className="button is-info" onClick={banao_jagga}>BANAO 🏗️</button>
        </div>
      </div>

      <div className="columns is-multiline">
        {jaggas.map(j => (
            <div key={j.id} className="column is-4">
                <div className="box has-background-dark has-text-white" style={{ border: '2px dotted lime' }}>
                    <Link to={`/jagga/${j.id}`} className="has-text-info is-size-4">{j.naam}</Link>
                    <p className="is-size-7">{j.jinish}</p>
                </div>
            </div>
        ))}
      </div>
    </div>
  )
}

function PathDekhun({ t }) {
  const { id } = useParams()
  return (
    <div className="shob-kichu-container">
      <h2 className="title has-text-danger">PATH DEKHUN (View Path) 🧭</h2>
      <PathList jId={id} t={t} />
    </div>
  )
}

import { useParams } from 'react-router-dom'

function App() {
  const [t, setT] = useState(localStorage.getItem('tok'))

  return (
    <Router>
      <nav className="navbar has-background-black">
        <div className="navbar-brand">
          <Link to="/" className="navbar-item has-text-danger is-size-3">ORBIT 🚀</Link>
        </div>
        <div className="navbar-menu">
          <div className="navbar-end">
            <Link to="/ghor" className="navbar-item has-text-success">GHOR (Home)</Link>
            <button onClick={() => { localStorage.removeItem('tok'); setT(null); }} className="navbar-item button is-danger">BER HOYE JAAN (Logout)</button>
          </div>
        </div>
      </nav>

      <Routes>
        <Route path="/" element={<LogInHok setT={setT} />} />
        <Route path="/ghor" element={<AmarGhor t={t} />} />
        <Route path="/jagga/:id" element={<PathDekhun t={t} />} />
      </Routes>
    </Router>
  )
}

export default App
