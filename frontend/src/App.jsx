import { useState } from "react"
import { api } from "./api/apiClient"
import RiskMeter from "./components/RiskMeter"

export default function App() {

  const [domain, setDomain] = useState("")
  const [data, setData] = useState(null)
  const [loading, setLoading] = useState(false)

  const runScan = async () => {
    setLoading(true)
    setData(null)

    try {
      const res = await api.get(`/full-scan?domain=${domain}`)
      setData(res.data)
    } catch (err) {
      alert("Scan failed. Check backend.")
    }

    setLoading(false)
  }

  return (
    <div className="container">

      <h1>🛡 Quantum Risk Command Center</h1>

      <div className="card">
        <input
          placeholder="Enter domain"
          value={domain}
          onChange={(e) => setDomain(e.target.value)}
        />
        <button onClick={runScan}>Run Full Scan</button>
      </div>

      {loading && (
        <div className="card" style={{ textAlign: "center" }}>
          <div className="loader"></div>
          <p>Scanning infrastructure...</p>
        </div>
      )}

      {data && (
        <>
          <div className="grid">

            <div className="card">
              <h3>Asset</h3>
              <p>{data.asset.domain}</p>
              <span className={`badge ${data.asset.severity.badge_color}`}>
                {data.asset.severity.severity}
              </span>
            </div>

            <div className="card">
              <RiskMeter score={data.risk.score} />
              <p>{data.risk.level}</p>
            </div>

            <div className="card">
              <h3>Quantum Threat Timeline</h3>
              <p>{data.risk.quantum_break_estimate}</p>
            </div>

          </div>

          <div className="card">
            <h3>AI Security Assistant</h3>
            <p>{data.ai_security_assistant.explanation}</p>
          </div>

          <div className="card">
            <h3>Migration Playbook</h3>
            {data.ai_security_assistant.playbook.map((step, i) => (
              <p key={i}>• {step}</p>
            ))}
          </div>

          <div className="card">
            <h3>Remediation Steps</h3>
            {data.remediation_steps.map((step, i) => (
              <p key={i}>• {step}</p>
            ))}
          </div>

        </>
      )}

    </div>
  )
}