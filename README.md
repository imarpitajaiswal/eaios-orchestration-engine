# Enterprise AI Orchestration System (EAIOS)

A full-stack **development prototype** exploring stateful LLM conversations, API authentication and separation of application layers.

## Implemented architecture

Next.js login/chat UI → FastAPI → LangGraph single reasoning node → Groq GPT-OSS 20B (configurable).

- [Graph](backend/app/agents/graph.py): a single-node conversation workflow with an in-memory LangGraph checkpointer.
- [API](backend/app/api/endpoints/chat.py): accepts prompts and returns model responses.
- [Authentication](backend/app/api/endpoints/auth.py): database-backed login, JWT issuance, signature/expiry checks and active-user validation.
- [Database](backend/app/db/database.py): SQLAlchemy and PostgreSQL for user records.
- [Frontend](frontend/app/chat/page.tsx): chat UI with bearer-token requests.
- [Infrastructure](docker-compose.yml): local PostgreSQL, Redis and Qdrant services. Redis and Qdrant are provisioned, not integrated into the graph.

## Local setup

Use Python, Node.js, Docker Compose and a Groq key. Run with synthetic inputs only.

1. Set a unique local POSTGRES_PASSWORD and optional POSTGRES_USER / POSTGRES_DB in the shell or an ignored root .env. Run `docker compose up -d` from the root.
2. In backend, create an ignored .env with SECRET_KEY (random signing secret of at least 32 characters), POSTGRES_USER, POSTGRES_PASSWORD, POSTGRES_SERVER=127.0.0.1, POSTGRES_PORT=5433, POSTGRES_DB, REDIS_URL, QDRANT_HOST, QDRANT_PORT, GROQ_API_KEY (optional GROQ_MODEL defaults to openai/gpt-oss-20b; OPENAI_API_KEY is optional and unused).
3. Run `cd backend`, `python -m venv .venv`, activate it, then `pip install -r requirements.txt`.
4. Export EAIOS_ADMIN_EMAIL and EAIOS_ADMIN_PASSWORD (at least 16 characters) in the shell and run `python -m app.initial_data`. Previously seeded accounts and database passwords must be rotated separately.
5. Run `uvicorn app.main:app --reload --port 8000`. In a separate terminal, from frontend, run `npm install` and `npm run dev`; set `NEXT_PUBLIC_API_URL=http://127.0.0.1:8000/api/v1` in an ignored frontend `.env.local` before starting; open /login.

Never commit real credentials. Do not expose the development services to the internet.

## Limitations and next steps

This is not a production or zero-trust system. The current graph does not implement multiple agents, tool routing, durable checkpoints or RAG. JWT validation and mocked chat regression tests are included. Configure explicit deployment CORS origins, avoid token storage in browser localStorage, and add workflow tests before public deployment. End-to-end execution has not been independently verified in this review.

[GitHub profile](https://github.com/imarpitajaiswal) · [LinkedIn](https://www.linkedin.com/in/imarpitajaiswal/)
