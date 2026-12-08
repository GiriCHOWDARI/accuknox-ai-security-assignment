# Assignment 2 — Written Questions

Giri Chowdari Vemana | vemanagirichowdari@gmail.com | +91 9701133858

## 1. Self-rating on LLM / Deep Learning / AI / ML

**A** — I can code this stuff independently, not just follow a tutorial and swap variable names.

A few things I've actually built: a CI-failure triage agent that uses LangChain for orchestration and Redis for semantic caching (it's hitting around 60% cache-hit rate and F1 above 0.82, with low-confidence cases routed to a human instead of auto-resolved), two separate RAG chatbots — one on FastAPI + Qdrant + Sentence Transformers + Gemini, another on FastAPI + React + FAISS + Groq with JWT auth — plus a multi-agent test-generation tool that runs a local LLM through Ollama with AST validation to catch junk output. I also have a RAG assistant running in production on Zoho Catalyst's QuickML stack. I pick the architecture and models myself and I'm the one debugging it when something breaks, so B felt like underselling it.

## 2. Key architectural components of an LLM-based chatbot

Roughly, here's how I'd lay one out:

- **API layer** — FastAPI or Django REST endpoint, the only thing the client actually talks to.
- **Session/context tracking** — without this every message gets treated in isolation, which breaks any real conversation.
- **Retrieval (if it's RAG)** — embed the query, pull the closest-matching chunks from a vector store, use those as grounding so the model isn't just answering from memory.
- **Orchestration layer** — stitches system prompt + retrieved context + chat history into what actually gets sent to the model. This is usually where LangChain or similar sits, and where any multi-step/multi-agent logic lives.
- **The actual LLM call** — hosted (Gemini, Groq) or local (Ollama), depending on latency/cost/how sensitive the data is.
- **Guardrails** — sanitizing input, filtering output. For a security-focused bot specifically, this is where you'd want to think hard about prompt injection, since that's basically the whole attack surface.
- **Caching** — I use a semantic cache (Redis) so near-duplicate queries don't all hit the LLM again.
- **Logging** — what was asked, what came back, how long it took, what failed. Needed for debugging and for any kind of audit trail.
- **Human-in-the-loop** — anything low-confidence or high-stakes gets flagged for a person instead of auto-acting, same pattern I used in the triage agent.

## 3. Vector databases

A vector database stores embeddings (numeric representations of meaning, not just raw text) and is optimized for one question: "what in here is closest in meaning to this query?" It does that through approximate-nearest-neighbor search rather than keyword matching, which is what makes RAG and semantic search work at all — you embed the query, pull back the nearest vectors, hand those to the LLM as context.

*Hypothetical: say you're building an internal assistant for security engineers that answers questions by pulling from the company's own runbooks, past incident reports, and CVE advisories.*

I'd go with **Qdrant** here, mainly for two reasons. First, it's self-hostable — incident reports and runbooks aren't the kind of data you want sitting in someone else's managed cloud if you can avoid it. Second, it lets you filter on metadata (severity, system, date) at the same time as doing the similarity search, which matters a lot when "closest match" isn't enough on its own — you often also need "closest match, but only from critical-severity incidents in the last year." It's also fast (written in Rust) and the Python client is easy to drop into a FastAPI backend, which is the stack I've already used it with.

I did consider pgvector (makes sense if you're already all-in on Postgres and don't need much scale) and Pinecone (managed, so less ops work, but your data leaves your infrastructure and the filtering is a bit more limited) — but for something this sensitive, Qdrant's self-hosting plus native filtering won out.
