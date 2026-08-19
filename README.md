cd ~/notebooklm-clone
cat > README.md << 'EOF'
# 📚 NotebookLM Clone

> Built on S17Code Agents | Real-time Visibility | 🔴→🟢 Bug Fix

[![Demo](https://img.shields.io/badge/Demo-YouTube-red)](https://youtu.be/your-video-link)
[![PR](https://img.shields.io/badge/PR-S17Code-blue)](https://github.com/shareAI-lab/learn-claude-code/pull/XXX)

## 🎯 Overview

A RAG-based document Q&A platform built on S17Code's agent framework. Upload documents, ask questions, and get answers with source citations. Features real-time observability showing agents spawning, commands running, and automated testing with 🔴→🟢 transitions.

---

## ✨ Features

| Feature | Description |
|---------|-------------|
| 📤 Document Upload | Upload PDF and TXT files |
| 🧠 Agent Orchestration | S17Code agents spawn and process documents |
| 📋 Real-time Commands | See commands running live |
| 🧪 Automated Testing | 🔴→🟢 test transitions |
| 💬 RAG Q&A | Ask questions with source citations |
| 🔍 Notebook Isolation | Documents stay in their notebooks |

---

## 🛠️ Tech Stack

| Component | Technology |
|-----------|------------|
| **Backend** | FastAPI + Python |
| **AI Engine** | S17Code Agents |
| **Frontend** | HTML + Tailwind CSS |
| **Real-time** | Server-Sent Events (SSE) |
| **RAG Pipeline** | Document chunking + embeddings |

---

## 🚀 Quick Start

### Prerequisites
- Python 3.14+
- pip
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/ranjani-cse/notebook-clone.git
cd notebook-clone
