# 🤖 AI Incident Triage Assistant

An AI-powered IT incident analysis system that uses **Retrieval-Augmented Generation (RAG)**, **Semantic Search**, **FAISS**, **Sentence Transformers**, **Groq Llama 3.3**, and **FastAPI** to provide intelligent troubleshooting recommendations.

---

## 📌 Features

- ✅ Retrieval-Augmented Generation (RAG)
- ✅ Semantic Search using FAISS
- ✅ Sentence Transformer Embeddings
- ✅ Groq Llama 3.3 Integration
- ✅ Input Guard Rails
- ✅ FastAPI Backend
- ✅ Interactive Frontend
- ✅ Historical Ticket Retrieval
- ✅ AI-generated Root Cause Analysis
- ✅ Troubleshooting Steps
- ✅ Prevention Recommendations

---

## 🛠️ Tech Stack

- Python
- FastAPI
- HTML, CSS, JavaScript
- Sentence Transformers
- FAISS
- Groq API (Llama 3.3)
- Pandas

---

## 📂 Project Structure

```
incident-triage-ai/
│── backend/
│── frontend/
│── data/
│── README.md
```

---

## 🔄 System Workflow

User Input
↓
Input Guard Rails
↓
Sentence Transformer
↓
FAISS Semantic Search
↓
Retrieve Similar Ticket
↓
Groq LLM
↓
AI Troubleshooting Report

---

## 🛡️ Guard Rails

- Empty input validation
- Maximum length validation
- Special character filtering
- Numeric-only rejection
- Minimum descriptive query validation

---

## 🧠 RAG Implementation

The system retrieves the most relevant historical incident using semantic search before sending the context to the LLM, resulting in more accurate and context-aware responses.

---

## 🚀 How to Run

### Backend

```bash
cd backend
source venv/bin/activate
uvicorn app:app --reload
```

### Frontend

Open `frontend/index.html` using Live Server.

---

## 👨‍💻 Developed By

**Vikas Reddy**
