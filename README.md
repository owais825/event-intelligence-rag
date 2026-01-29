# Event Intelligence RAG System (Hybrid RAG + HyDE)

A **free, production-style Retrieval-Augmented Generation (RAG) system** for operational event intelligence built using **LangChain, LangGraph, and Groq**. The system answers natural-language questions over a CSV dataset of alarms/incidents using **Hybrid Retrieval (Dense + Sparse)** and **HyDE**.

---

## 🚀 Highlights

* ✅ CSV-only ingestion (no database)
* 🧠 Hybrid RAG: **Dense (FAISS) + Sparse (BM25)**
* 🔍 **HyDE** for improved recall on analytical questions
* 🤖 **LangGraph** agent orchestration
* ⚡ **Groq (LLaMA-3)** for fast inference (free tier friendly)
* 🧪 Notebook-first workflow 

---

## 📁 Repository Structure

```
event-intelligence-rag/
│
├── data/
│   └── V_EVENT_DETAILS_202512311554.csv
│
├── src/
│   ├── config.py
│   ├── data_loader.py
│   ├── feature_engineering.py
│   ├── chunking.py
│   ├── hyde.py
│   ├── rag_prompt.py
│   ├── agent.py
│   ├── main.py
│   └── retrievers/
│       ├── dense.py
│       ├── sparse.py
│       └── hybrid.py
│
├── notebooks/
│   └── Event_Intelligence_RAG.ipynb   # Recommended entry point
│
├── requirements.txt
├── .env.example
└── README.md
```

> **Tip:** For assignment submission and demos, use the **Notebook**. It avoids Python packaging issues and is easiest to explain.

---

## ⚙️ Setup

### 1) Install dependencies

```bash
pip install -r requirements.txt
```

### 2) Configure environment

Create `.env` from the example:

```bash
cp .env.example .env
```

Add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key
```

---

## ▶️ How to Run

### Option A — **Notebook (Recommended)**

1. Open Jupyter Notebook / JupyterLab
2. Open `Event_Intelligence_RAG.ipynb`
3. Run cells **top-to-bottom**

This runs the full pipeline:
CSV → Feature Engineering → Chunking → Hybrid Retrieval + HyDE → LangGraph Agent → Answer

### Option B — Python Module

From the project root:

```bash
python -m src.main
```

> Ensure all imports are prefixed with `src.` and that `__init__.py` exists in packages.

---

## 🧠 Architecture

```
User Question
     ↓
LangGraph Agent
     ↓
HyDE (Hypothetical Document Generation)
     ↓
Hybrid Retrieval
  ├─ Dense: FAISS + Sentence-Transformers
  └─ Sparse: BM25
     ↓
Context Fusion
     ↓
Groq LLM (Grounded Answer)
```

---

## 🧪 Validation Scenarios (Examples)

* **Incident Overview**

  * "Give me complete details on the Event INC020147"
  * "What actions were taken for INC020147?"

* **SOP & Workflow**

  * "What are the SOP steps recommended for INC020147?"

* **Multi-Event Analysis**

  * "How many pending water leakage events are there?"
  * "List recent water leakage events in Bangalore at night"

> The agent answers **strictly from retrieved context** and gracefully responds when information is unavailable.

---

## 🔧 Design Choices (Interview-Ready)

* **Why Hybrid RAG?**

  * Sparse handles exact IDs (e.g., INC020147)
  * Dense handles semantic analysis ("why", patterns)

* **Why HyDE?**

  * Improves recall for analytical queries by generating a hypothetical answer for retrieval.

* **Why No DB?**

  * The task is retrieval intelligence, not transactions. CSV-as-corpus enables faster iteration and lower cost.

---

## 🆓 Cost & Free Resources

* HyDE is a **technique** (free). Any cost depends on the LLM used to generate the hypothetical text.
* Embeddings run **locally** (free).
* FAISS/BM25 run **locally** (free).
* Groq offers a **free tier**; swap to a local LLM for zero cost end-to-end.

---

## 🧩 Extensibility

* Add metadata filters (date, city, severity)
* Add counts/aggregations for analytics questions
* Add evaluation (LangSmith)
* Dockerize for deployment

---

## 📜 License

MIT
