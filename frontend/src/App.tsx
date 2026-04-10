import { useState } from "react"

interface Step {
  tool: string
  args: Record<string, string>
  result: unknown
}

interface AgentResponse {
  answer: string
  steps: Step[]
}

export default function App() {
  const [query, setQuery] = useState("")
  const [loading, setLoading] = useState(false)
  const [response, setResponse] = useState<AgentResponse | null>(null)

  const handleSearch = async () => {
    if (!query.trim()) return
    setLoading(true)
    setResponse(null)
    const res = await fetch("http://localhost:8000/search", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ query })
    })
    const data = await res.json()
    setResponse(data)
    setLoading(false)
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-gray-950 via-gray-900 to-gray-950 text-white flex flex-col items-center pt-20 px-4">
      
      {/* Header */}
      <h1 className="text-5xl font-extrabold mb-2 tracking-tight bg-gradient-to-r from-blue-400 to-purple-500 bg-clip-text text-transparent">
        FolderMind Agent
      </h1>
      <p className="text-gray-400 mb-10 text-sm">
        Smart search for your files and folders
      </p>

      {/* Search Box */}
      <div className="flex gap-3 w-full max-w-xl bg-gray-900/60 backdrop-blur-md p-3 rounded-2xl border border-gray-800 shadow-lg">
        <input
          className="flex-1 bg-transparent px-4 py-3 outline-none text-white placeholder-gray-500"
          placeholder='Search "resume", "projects"...'
          value={query}
          onChange={e => setQuery(e.target.value)}
          onKeyDown={e => e.key === "Enter" && handleSearch()}
        />
        <button
          onClick={handleSearch}
          className="bg-blue-600 hover:bg-blue-500 transition-all duration-200 px-6 py-3 rounded-xl font-semibold shadow-md hover:shadow-blue-500/20"
        >
          {loading ? "Searching..." : "Search"}
        </button>
      </div>

      {/* Results */}
      {response && (
        <div className="mt-10 w-full max-w-xl space-y-4">

          <p className="text-xs text-gray-500 uppercase tracking-widest">
            Agent Activity
          </p>

          {response.steps.map((step, i) => (
            <div
              key={i}
              className="bg-gray-900/70 backdrop-blur-md rounded-2xl p-4 border border-gray-800 shadow-md hover:shadow-lg transition"
            >
              <p className="text-blue-400 font-mono text-xs mb-1">
                🔧 {step.tool}({JSON.stringify(step.args)})
              </p>

              <p className="text-gray-400 text-xs leading-relaxed">
                {JSON.stringify(step.result).slice(0, 150)}...
              </p>
            </div>
          ))}

          {/* Final Answer */}
          <div className="bg-gradient-to-r from-green-900/40 to-green-800/30 border border-green-700 rounded-2xl p-5 shadow-lg">
            <p className="text-green-300 font-medium">
              {response.answer}
            </p>
          </div>
        </div>
      )}
    </div>
  )
}