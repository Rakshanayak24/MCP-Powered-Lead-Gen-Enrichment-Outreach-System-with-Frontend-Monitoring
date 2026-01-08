# MCP-Powered Lead Generation, Enrichment & Outreach System

A full-stack **Lead Generation & Outreach Automation System** demonstrating **Model Context Protocol (MCP)–based orchestration**, agent-driven workflows, and real-time monitoring via a frontend dashboard.

This project simulates an **end-to-end outbound sales pipeline**:

Lead Generation → Enrichment → Message Personalization → Outreach Sending → Monitoring

Built entirely using **free & open-source tools**.

---

## 🎯 Project Goal

To demonstrate the ability to:
- Implement MCP servers and structured tools
- Orchestrate multi-step workflows via an agent
- Track pipeline state transitions
- Build a minimal full-stack monitoring UI
- Safely simulate outbound outreach workflows

---

## 🚀 Key Features

### 🔧 Backend (FastAPI + MCP)
- MCP server exposing tools:
  - generate_leads
  - enrich_leads
  - generate_messages
  - send_outreach
  - get_metrics
  - get_leads
- Agent-driven orchestration (no manual sequencing)
- Deterministic lead generation
- Rule-based + simulated AI enrichment
- A/B outreach message generation
- Dry-run outreach with:
  - Rate limiting
  - Retry logic
  - Failure simulation
- Persistent pipeline state tracking using SQLite

### 🖥️ Frontend (Streamlit)
- Monitoring dashboard
- One-click pipeline execution
- Live metrics and progress visualization
- Pipeline states:
  - NEW
  - ENRICHED
  - MESSAGED
  - SENT
  - FAILED
- Optional lead table
- Clean, recruiter-friendly UI

---

## 🧠 MCP & Orchestration Design

### Orchestration Approach
Instead of a visual tool (n8n / Make), this system uses a **Python-based agent** that invokes MCP tools sequentially based on pipeline state.

This ensures:
- Explicit MCP tool usage
- Agent-driven execution
- Stateful, deterministic workflows
- Easy testing and extensibility

### Execution Flow
Agent →
generate_leads →
enrich_leads →
generate_messages →
send_outreach →
update_metrics

Each step:
- Calls an MCP tool
- Persists state in SQLite
- Handles retries and failures safely

---

## 🧱 Project Structure

MCP-LEADGEN-SYSTEM/
│
├── backend/
│   ├── __init__.py
│   ├── mcp_server.py        # FastAPI entrypoint
│   ├── database.py          # SQLite DB logic
│   ├── lead_generator.py    # Lead generation
│   ├── enrichment.py        # Lead enrichment
│   ├── messaging.py         # Message generation
│   └── outreach.py          # Outreach simulation
│
├── data/
│   └── leads.db             # SQLite database (auto-created)
│
├── frontend/
│   └── app.py               # Streamlit dashboard
│
├── requirements.txt
└── README.md


---

## ⚙️ Tech Stack

| Layer      | Technology |
|-----------|------------|
| Backend   | FastAPI |
| Frontend | Streamlit |
| Database | SQLite |
| Language | Python 3.9+ |
| API      | REST |
| Client   | Requests |

---

## 🛠️ Installation & Setup

### 1️⃣ Navigate to Project Root
```bash
cd MCP-LEADGEN-SYSTEM
```
### 2️⃣ Create Virtual Environment
```bash
python -m venv venv
```
### 3️⃣ Activate Virtual Environment (Windows)
```bash
venv\Scripts\activate
```
### 4️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```
### ▶️ Running the Application
# 🔹 Start Backend (FastAPI)
```bash
uvicorn backend.mcp_server:app --reload
```

## Backend will be available at:
http://127.0.0.1:8000

# 🔹 Start Frontend (Streamlit)
- Open a new terminal, activate the virtual environment again, then:
```bash
streamlit run frontend/app.py
```
## Frontend will be available at:
http://localhost:8501

### 🧪 Pipeline Execution Order (Important)
Follow this order to see correct metrics:
1. Generate Leads
- Creates synthetic leads
- Status → NEW
2. Enrich Leads
- Adds metadata to leads
- Status → ENRICHED
3. Generate Messages
- Creates personalized outreach messages
- Status → MESSAGED
4. Send Outreach (Dry-Run)
- Simulates sending emails
- Status → SENT or FAILED

# 📊 Pipeline Metrics Explained
# Metric	                         Description
NEW	                          Generated but not enriched
ENRICHED	                  Lead data enriched
MESSAGED	                  Message generated
SENT	                      Outreach sent successfully
FAILED	                      Outreach failed (simulated)
Metrics update live after each pipeline step.

## 🗃️ Data Storage
- SQLite database
- Location: data/leads.db
- Auto-created on first run
- Persistent across restarts
Pipeline states tracked as:
```bash
NEW → ENRICHED → MESSAGED → SENT / FAILED
```

### 🔌 API Endpoints
Method	Endpoint
POST	/tools/generate_leads
POST	/tools/enrich_leads
POST	/tools/generate_messages
POST	/tools/send_outreach
GET	    /tools/get_metrics
GET	    /tools/get_leads

### Free Resource Usage
- No paid APIs
- No scraping or LinkedIn automation
- Outreach is simulated (dry-run)
- Fully local execution

