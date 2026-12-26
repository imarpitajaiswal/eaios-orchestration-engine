# 🚀 Enterprise AI Orchestration System (EAIOS)

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.12+-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
  <img src="https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white"/>
  <img src="https://img.shields.io/badge/LangGraph-Agentic_AI-blueviolet?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/LangChain-LLM%20Integration-121D33?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/Groq-GPT--OSS--20B-orange?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/Next.js-15-black?style=for-the-badge&logo=nextdotjs"/>
  <img src="https://img.shields.io/badge/JWT-Authentication-red?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/Docker-Containerized-2496ED?style=for-the-badge&logo=docker"/>
</p>

> **Full-Stack AI Orchestration Prototype with Stateful LLM Conversations & JWT Authentication**

A modular development prototype that explores how an authenticated API, an LLM conversation workflow and a decoupled frontend work together.

---

# 📖 Overview

Enterprise AI Orchestration System (EAIOS) brings together a Next.js interface, FastAPI API and LangGraph state machine. The application demonstrates stateful LLM conversations and database-backed user authentication, while keeping application layers separate.

The current implementation uses a single reasoning node and in-memory checkpoints. It does not yet implement autonomous multi-agent routing, tool calling, RAG or durable conversation persistence.

---

# 🎯 Design Objectives

- Separate frontend, API, authentication and reasoning layers.
- Explore stateful conversation workflows using LangGraph.
- Validate JWT signatures and expiry and check active user records.
- Provide reproducible, loopback-bound local infrastructure for development.

---

# 🏗 System Architecture

```text
Next.js Login / Chat Interface
          │  HTTP / Bearer JWT
          ▼
      FastAPI Gateway
      │               │
      │               └── PostgreSQL / SQLAlchemy
      │                   User records & validation
      ▼
 LangGraph Conversation Graph
      │   In-memory checkpoints
      ▼
 Groq GPT-OSS 20B (configurable)
      │
      ▼
 Response to Chat Interface

Local Docker Compose provisions:
PostgreSQL, Redis, Qdrant
(Redis and Qdrant are not integrated into the graph.)
```

---

# 🧠 Platform Architecture

## Intelligence Layer

- [LangGraph](backend/app/agents/graph.py) runs a single reasoning node with an in-memory checkpointer.
- The model is Groq-hosted GPT-OSS 20B by default.

## API Gateway

- [Chat API](backend/app/api/endpoints/chat.py) accepts authenticated prompts and returns responses.
- [Authentication API](backend/app/api/endpoints/auth.py) issues JWTs through database-backed login and supports signature/expiry and active-user validation.

## Client Interface

- [Next.js Chat UI](frontend/app/chat/page.tsx) sends bearer-token requests.

## State Management

- [Database](backend/app/db/database.py) uses SQLAlchemy and PostgreSQL for user records.
- Conversation checkpoints are process-local, not durable.
- [Docker Compose](docker-compose.yml) provisions PostgreSQL, Redis and Qdrant; Redis/Qdrant are not integrated into the graph.

---

# 🔐 Security Architecture

- Database-backed authentication and JWT signature, expiry and active-user checks.
- Strong signing secret and explicit administrator seed credentials.
- Development CORS restricted to local frontend; local services bound to loopback.
- Token storage in browser localStorage and public deployment controls require additional hardening.
- Do not expose the development services publicly. Rotate previously seeded accounts and database passwords.

---

# 🔄 Configurable AI Layer

Groq GPT-OSS 20B is the configured default; override GROQ_MODEL to use another supported Groq model. OPENAI_API_KEY is optional and unused by the current inference path. A broader multi-vendor routing layer is a future enhancement, not an implemented feature.

---

# ⚙️ Technology Stack

| Component | Technology |
| --- | --- |
| Backend | Python / FastAPI |
| LLM workflow | LangGraph |
| Model | Groq GPT-OSS 20B |
| Frontend | Next.js / React / TypeScript |
| Authentication | JWT |
| Database | PostgreSQL / SQLAlchemy |
| Local infrastructure | Docker Compose; Redis and Qdrant provisioned, not graph-integrated |

---

# ✨ Engineering Highlights

- Stateful LangGraph conversation prototype.
- Authenticated chat API with active-user validation.
- Separated frontend and backend application layers.
- Credential-free JWT validation and mocked chat integration tests.
- Frontend build included in CI.

---

# 🚀 Infrastructure Initialization

Use Python, Node.js, Docker Compose and a Groq key. Run with synthetic inputs only.

1. Set a unique local POSTGRES_PASSWORD and optional POSTGRES_USER / POSTGRES_DB in the shell or an ignored root .env. Run `docker compose up -d` from the root.
2. In backend, create an ignored .env with SECRET_KEY (random signing secret of at least 32 characters), POSTGRES_USER, POSTGRES_PASSWORD, POSTGRES_SERVER=127.0.0.1, POSTGRES_PORT=5433, POSTGRES_DB, REDIS_URL, QDRANT_HOST, QDRANT_PORT, GROQ_API_KEY (optional GROQ_MODEL defaults to openai/gpt-oss-20b; OPENAI_API_KEY is optional and unused).
3. Run `cd backend`, `python -m venv .venv`, activate it, then `pip install -r requirements.txt`.
4. Export EAIOS_ADMIN_EMAIL and EAIOS_ADMIN_PASSWORD (at least 16 characters) in the shell and run `python -m app.initial_data`. Previously seeded accounts and database passwords must be rotated separately.
5. Run `uvicorn app.main:app --reload --port 8000`. In a separate terminal, from frontend, run `npm install` and `npm run dev`; set `NEXT_PUBLIC_API_URL=http://127.0.0.1:8000/api/v1` in an ignored frontend `.env.local` before starting; open /login.

Never commit real credentials. Do not expose the development services to the internet.

---

# 💼 Enterprise Use Cases

- Explore authenticated AI assistant patterns.
- Prototype internal conversation workflows.
- Study separation of model orchestration, API and UI.

---

# 📈 Future Roadmap

- Real-provider end-to-end verification.
- Tool routing and additional agent nodes where justified.
- Durable checkpoints and retrieval integration.
- Explicit deployment CORS, safer token handling and public deployment hardening.

---

# 🔍 Limitations and Test Status

This is not a production or zero-trust system. The current graph does not implement multiple agents, tool routing, durable checkpoints or RAG. JWT validation and mocked chat regression tests are included. Configure explicit deployment CORS origins, avoid token storage in browser localStorage, and add workflow tests before public deployment. End-to-end execution has not been independently verified in this review.

---

# 🎓 Skills Demonstrated

- Full-stack API design with React/Next.js and FastAPI.
- Stateful LLM orchestration using LangGraph.
- JWT validation and PostgreSQL user storage.
- Local Docker infrastructure and automated regression testing.

---

# 👩‍💻 Author

## Arpita Jaiswal

AI/ML Engineer • Generative AI • Agentic AI • RAG

### Connect

- 🌐 [Portfolio](https://arpita-portfolio-puce.vercel.app/)
- 💻 [GitHub](https://github.com/imarpitajaiswal)
- 💼 [LinkedIn](https://www.linkedin.com/in/imarpitajaiswal/)
- ✍️ [Medium](https://medium.com/@imarpitajaiswal)
- 𝕏 [X](https://x.com/imarpitajaiswal)
