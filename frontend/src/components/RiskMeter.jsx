export default function RiskMeter({ score }) {

  const percentage = Math.min(score, 100)

  return (
    <div style={{textAlign:"center"}}>

      <svg width="160" height="90">
        <path
          d="M10 80 A70 70 0 0 1 150 80"
          fill="none"
          stroke="#1e293b"
          strokeWidth="14"
        />

        <path
          d="M10 80 A70 70 0 0 1 150 80"
          fill="none"
          stroke="#22c55e"
          strokeWidth="14"
          strokeDasharray={`${percentage * 2.2}, 220`}
          style={{
            transition: "stroke-dasharray 1s ease"
          }}
        />
      </svg>

      <h2>{score}</h2>
      <p>Risk Score</p>

    </div>
  )
}