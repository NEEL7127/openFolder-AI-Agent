# 🤖 FolderMind Agent

An AI Agent that finds and opens any file or folder on your PC — just by typing its name. No paths. No clicking. Just type and it opens.

---

## 🧠 How It Works

This is a **ReAct AI Agent** — it uses a Reason + Act loop:

1. You type a file/folder name
2. Agent calls `search_pc()` — scans your entire user directory
3. Agent calls `get_file_info()` — gets size, type, modified date
4. Agent calls `open_file()` — opens it with default system app
5. Returns a summary of what it found and opened

The LLM decides **which tools to call**. Python actually **runs** them.

---

## 🛠️ Tech Stack

- **Groq** — LLM inference (LLaMA / Qwen)
- **FastAPI** — Backend API
- **React + TypeScript + Tailwind** — Frontend
- **Python os module** — File system tools

---

## 📁 Project Structure

```
folder-agent/
├── backend/
│   ├── main.py        ← FastAPI app
│   ├── agent.py       ← ReAct agent loop
│   ├── tools.py       ← search, get_info, open
│   └── .env           ← API keys
├── frontend/
│   └── src/
│       └── App.tsx    ← React UI
└── requirements.txt
```

---

## ⚙️ Setup & Installation

### 1. Clone the repo

```bash
git clone https://github.com/yourusername/folder-agent.git
cd folder-agent
```

### 2. Backend Setup

```bash
cd backend
pip install -r requirements.txt
```

Create `.env` file:

```
GROQ_API_KEY=your_groq_api_key_here
```

Get your free Groq API key at [console.groq.com](https://console.groq.com)

Run backend:

```bash
uvicorn main:app --reload
```

### 3. Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

---

## 🚀 Usage

1. Open `http://localhost:5173`
2. Type any file or folder name — e.g. `resume`, `projects`, `notes`
3. Hit Enter or click **Find & Open**
4. Watch the agent steps appear in real time
5. File/folder opens automatically

---

## 🔍 Search Scope

Agent searches these locations by default:

- Desktop
- Documents
- Downloads
- Videos
- Music
- Pictures
- Full user directory (`C:\Users\username`)

### Ignored folders (for speed):

- `Windows`, `System32`, `$Recycle.Bin`
- `node_modules`, `.git`, `__pycache__`, `venv`

---

## 📌 Key Concepts Learned

| Concept | Description |
|---|---|
| AI Agent | LLM in a loop that can take actions |
| ReAct Loop | Reason → Act → Observe → Repeat |
| Tool Calling | LLM decides what to run, Python runs it |
| Tool Definition | JSON description of functions given to LLM |

---

## 🔗 Part of RAG & Agentic AI Mastery Series

This is Project 12 in my public AI/ML learning series.
Building one project at a time, from RAG to full Agentic AI.

---

## 📄 License

MIT
