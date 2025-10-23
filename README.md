# 🧠 Team Knowledge Bot (Streamlit)

A simple internal chatbot that answers questions by matching them against your **own knowledge base (KB)**.  
Fully local by default (no API needed) — can later be upgraded with OpenAI or Ollama for smarter matching.

---

## ✨ Features
- Add & delete notes to a local SQLite database (`knowledge.db`)
- Ask questions → finds the best matching note or sentence using TF-IDF + cosine similarity
- 100% local, no internet or API keys required
- One single file: `app.py`
- Optional upgrades:
  - **OpenAI** for embedding & LLM-based answers
  - **Ollama** for local LLMs (no cloud dependency)

---

## 🧰 Tech Stack
- **Python 3.10+** (3.11 recommended)
- **Streamlit** – for the GUI
- **SQLite** – for storing notes locally

---

## ⚙️ Prerequisites

### Required
- **Windows** or **macOS**
- **Python 3.10+**
  - 🪟 Windows: [Download from python.org](https://www.python.org/downloads/)
  - 🍎 macOS (Homebrew): `brew install python`

### Recommended
- **Git** → [git-scm.com/downloads](https://git-scm.com/downloads)
- **VS Code** → [code.visualstudio.com](https://code.visualstudio.com)

---

## 🚀 Quick Start (Local setup — no API required)

#### 1️⃣ Clone or create the project

    # if starting fresh
    mkdir team-knowledge-bot && cd team-knowledge-bot
    # or clone your GitHub repo
    git clone https://github.com/<your-username>/team-knowledge-bot.git
    cd team-knowledge-bot


#### 2️⃣ Create and activate a virtual environment

Windows (PowerShell)

    
    python -m venv .venv
    .\.venv\Scripts\Activate.ps1

macOS / Linux (bash/zsh)

    
    python3 -m venv .venv
    source .venv/bin/activate


To deactivate later: deactivate

#### 3️⃣ Install dependencies
    
    
    pip install streamlit


(sqlite3 and datetime are built into Python.)

#### 4️⃣ Run the app
python -m streamlit run app.py


It’ll open at http://localhost:8501

### 🧠 How to Use
    ➕ Add Knowledge
    Go to the 📚 Knowledge tab
    Enter a title and content (the functional explanation, steps, or rules)
    Click Save
    ❓ Ask Questions
    Switch to the 💬 Chat tab
    Type your question
    The bot finds the most relevant sentence or note and displays the result.
    🗑️ Delete Notes
    Each note in the Knowledge tab has a Delete button to remove it from the database.

#### 🗂️ Git Setup (main → feature branch)

    
    git init -b main                    # or: git init && git branch -M main
    echo .env > .gitignore
    echo knowledge.db >> .gitignore
    echo __pycache__/ >> .gitignore
    echo .streamlit/ >> .gitignore
    echo .vscode/ >> .gitignore
    git add .
    git commit -m "Initial commit: KB chatbot (TF-IDF) + delete feature"
    git remote add origin https://github.com/<your-username>/team-knowledge-bot.git
    git push -u origin main

# Create feature branch from main
    
    git checkout -b feature/add-chatbot-upgrade
    git push -u origin feature/add-chatbot-upgrade

Then open a Pull Request on GitHub:
Base: main ← Compare: feature/add-chatbot-upgrade

# 🔐 Optional: Upgrade to OpenAI (RAG mode)
Add smarter matching and natural language responses using OpenAI embeddings & chat models.

#### 1️⃣ Get an API Key

Go to https://platform.openai.com/
Sign in → View API Keys → Create new secret key
Copy it (starts with sk-...)

#### 2️⃣ Install extra packages
pip install openai tiktoken langchain-text-splitters requests python-dotenv

#### 3️⃣ Store your key
Create a .env file in the project root: OPENAI_API_KEY=sk-your-api-key-here

#### 4️⃣ Run your upgraded app
python -m streamlit run app.py


#### ⚠️ Note:
Using OpenAI means text content (your notes and questions) is sent to OpenAI’s API.
For sensitive data, prefer the local Ollama setup below.

🖥️ Optional: Run Locally with Ollama (No Cloud, No API Key)

If you want the chatbot to use local language models instead of OpenAI:

##### 1️⃣ Install Ollama
Download and install from https://ollama.com/download

##### 2️⃣ Pull local models
ollama pull llama3.1
ollama pull nomic-embed-text

##### 3️⃣ Install the Python bindings
    
    pip install ollama

##### 4️⃣ Run Streamlit with Ollama enabled

Windows (PowerShell)
    
    $env:LLM_PROVIDER="ollama"
    $env:EMBED_PROVIDER="ollama"
    python -m streamlit run app.py


macOS / Linux
    
    export LLM_PROVIDER=ollama
    export EMBED_PROVIDER=ollama
    python -m streamlit run app.py


Everything runs locally — no data leaves your machine.

#### 🧪 Verify Installation

Windows

    python --version
    pip --version
    python -c "import streamlit as s; print(s.__version__)"


macOS / Linux

    python3 --version
    pip --version
    python -c "import streamlit as s; print(s.__version__)"


If streamlit command isn’t recognized, always use:

python -m streamlit run app.py

### 🧯 Troubleshooting
Issue	Fix
streamlit: not recognized	Use python -m streamlit run app.py
Port already in use (8501)	Run with --server.port 8502
Virtual env not activating (Windows)	Run PowerShell as admin once:
Set-ExecutionPolicy RemoteSigned
Changes not showing	Press Rerun or restart the Streamlit server
Empty answers	Add more KB notes with relevant keywords

### 📁 Folder Structure
    team-knowledge-bot/
    ├── app.py               # main Streamlit app
    ├── knowledge.db         # local database (auto-created)
    ├── .env                 # (optional) OPENAI_API_KEY
    ├── .gitignore
    └── README.md