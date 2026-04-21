# VirtualTA

An AI-powered chatbot that helps Tufts CS students learn C++ concepts and navigate course assignments. Built on top of LLMProxy with retrieval-augmented generation (RAG) over course materials.

## What it does

- Answers questions about C++ programming concepts covered in Tufts CS courses
- Helps students understand assignment requirements and expectations
- Provides context-aware responses grounded in actual course lecture slides and handouts

## Tech stack

- **Python 3.8+**
- **LLMProxy** — Tufts' internal LLM backend (via AWS API Gateway) that gives acces to multiple LLMs; we used GPT 4o-mini for it's relatable conversation style
- **RAG** — course PDFs are uploaded from the CS 11 and CS 15 course websites and indexed so the chatbot answers from real course content

## File structure

```
VirtualTA/
├── llmproxy/
│   ├── main.py        # LLMProxy client (generate, retrieve, upload)
│   └── __init__.py
├── pyproject.toml
└── .env               # API key and endpoint (not committed)
```
