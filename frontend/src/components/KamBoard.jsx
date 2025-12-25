import React, { useState, useEffect } from 'react'
import axios from 'axios'

const GHAR_ER_POTH = 'http://localhost:8000/api/'

// class component rule 🎭
class DigitalGhori extends React.Component {
  constructor(props) {
    super(props)
    this.state = { shomoy: new Date() }
  }
  componentDidMount() {
    this.timerID = setInterval(() => this.setState({ shomoy: new Date() }), 1000)
  }
  componentWillUnmount() {
    clearInterval(this.timerID)
  }
  render() {
    return (
      <div className="has-text-warning" style={{ fontSize: '0.8rem', position: 'fixed', bottom: 10, right: 10 }}>
        SHOMOY: {this.state.shomoy.toLocaleTimeString()} ⏰
      </div>
    )
  }
}

const KamBoard = ({ pId, t }) => {
  const [kams, setKams] = useState([])
  
  useEffect(() => {
    const dhori_kam = async () => {
      const res = await axios.get(GHAR_ER_POTH + 'kams/', {
        headers: { Authorization: `JWT ${t}` }
      })
      // filters them for this path
      setKams(list_theke_bachun(res.data.kams, pId))
    }
    dhori_kam()
  }, [pId, t])

  // extract method rule ✂️
  const list_theke_bachun = (l, id) => {
    let filtered = []
    let i = 0
    // while loop rule 🔄
    while(i < l.length) {
      if (l[i].poth == id) {
        filtered.push(l[i])
      }
      i++
    }
    return filtered
  }

  const ginti_koro = (st) => {
    let c = 0
    let i = 0
    while(i < kams.length) {
      if(kams[i].obostha === st) c++
      i++
    }
    return c
  }

  return (
    <div className="columns is-multiline">
      <DigitalGhori />
      <div className="column is-4">
        <h3 className="tag is-info is-large">BAKI ({ginti_koro('todo')}) 📝</h3>
        {kams.filter(k => k.obostha === 'todo').map(k => (
          <div key={k.id} className="kam-card">
            <strong>{k.matha}</strong>
            <p className="is-size-7">{k.bolen}</p>
          </div>
        ))}
      </div>
      <div className="column is-4">
        <h3 className="tag is-warning is-large">CHOLCHE ({ginti_koro('doing')}) ⚙️</h3>
        {kams.filter(k => k.obostha === 'doing').map(k => (
          <div key={k.id} className="kam-card" style={{ borderLeftColor: 'yellow' }}>
            <strong>{k.matha}</strong>
            <p className="is-size-7">{k.bolen}</p>
          </div>
        ))}
      </div>
      <div className="column is-4">
        <h3 className="tag is-success is-large">SHESH ({ginti_koro('done')}) ✅</h3>
        {kams.filter(k => k.obostha === 'done').map(k => (
          <div key={k.id} className="kam-card" style={{ borderLeftColor: 'green' }}>
            <strong>{k.matha}</strong>
            <p className="is-size-7">{k.bolen}</p>
          </div>
        ))}
      </div>
    </div>
  )
}

export default KamBoard
