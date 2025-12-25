import React, { useState, useEffect } from 'react'
import axios from 'axios'
import KamBoard from './KamBoard'

const GHAR_ER_POTH = 'http://localhost:8000/api/'

const PathList = ({ jId, t }) => {
  const [paths, setP] = useState([])
  const [activePath, setAP] = useState(null)

  useEffect(() => {
    const dhori_paths = async () => {
      const res = await axios.get(GHAR_ER_POTH + 'paths/', {
        headers: { Authorization: `JWT ${t}` }
      })
      setP(res.data.filter(p => p.jagga == jId))
    }
    dhori_paths()
  }, [jId, t])

  return (
    <div className="section">
      <div className="tabs is-toggle is-fullwidth">
        <ul>
          {paths.map(p => (
            <li key={p.id} className={activePath === p.id ? 'is-active' : ''}>
              <a onClick={() => setAP(p.id)} className="has-text-warning">
                {p.naam} 🗺️
              </a>
            </li>
          ))}
        </ul>
      </div>
      {activePath ? (
        <KamBoard pId={activePath} t={t} />
      ) : (
        <div className="has-text-centered is-size-4">KONO PATH BACHUN (Select a path) 👆</div>
      )}
    </div>
  )
}

export default PathList
