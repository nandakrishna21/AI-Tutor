# 8-Week AI / Agentic AI / FDE Roadmap (60 hrs/week)

**Profile:** Absolute beginner | Python | 10 hrs/day, 6 days/week (+1 review) | Goal: job-ready across DSA + AI Engineering + Agentic AI + FDE | Start-from-scratch, 8-week sprint.

## Rules
- **Open-access only:** official docs, open-source repos, arXiv, free course materials (no paywalls).
- **Daily block (10h):** 2h DSA + 1h concepts/reading + 4h build/coding + 1h testing/debugging + 1h review + 1h interview drill/notes.
- **Weekly cadence:** 6 build days + 1 recap/mock interview day. Ship 1 portfolio artifact/week.
- **Definition of done:** code runs, tests pass, README + architecture notes, demo recorded/steps written.

## Free Resource Stack
- Python: [Python Tutorial](https://docs.python.org/3/tutorial/), [Automate the Boring Stuff (free)](https://automatetheboringstuff.com/)
- DSA: [NeetCode Roadmap (free)](https://neetcode.io/roadmap), [LeetCode free problems](https://leetcode.com/problemset/), [VisuAlgo](https://visualgo.net/), [MIT 6.006 OCW](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/)
- AI Eng: [Hugging Face LLM Course](https://huggingface.co/learn/llm-course/chapter1/1), [FastAPI Docs](https://fastapi.tiangolo.com/), [Pydantic Docs](https://docs.pydantic.dev/), [Sentence Transformers](https://www.sbert.net/), [FAISS](https://github.com/facebookresearch/faiss), [Chroma Docs](https://docs.trychroma.com/)
- LLMs (free/local): [Ollama](https://ollama.com/), [Ollama Python](https://github.com/ollama/ollama-python), [Groq docs/free tier](https://console.groq.com/docs) (optional), model cards on Hugging Face
- Agentic: [Anthropic: Building Effective Agents](https://www.anthropic.com/research/building-effective-agents), [ReAct paper](https://arxiv.org/abs/2210.03629), [MCP Docs](https://modelcontextprotocol.io/), [OpenAI Cookbook (open)](https://cookbook.openai.com/) for patterns
- FDE/Prod: [12-Factor App](https://12factor.net/), [Google SRE Workbook (free)](https://sre.google/workbook/table-of-contents/), [OWASP LLM Top 10](https://owasp.org/www-project-top-10-for-large-language-model-applications/), [What is an FDE? OpenAI](https://openai.com/index/introducing-forward-deployed-engineers/)

## Milestones (8 Weeks)

### Week 1 — Python Foundations + DSA Core I (Milestone: CLI Data Tool)
- **DSA:** Big-O, arrays, strings, hashing (NeetCode Arrays & Hashing). 12 problems (easy->medium).
- **AI Eng:** Python basics, venv, git, typing, functions, files, JSON, virtualenv, debugging.
- **Build:** `projects/week1_cli_notes/` — Python CLI notes/task manager (CRUD, JSON storage, tests).
- **FDE skill:** write a 1-page problem spec + README.
- **Gate:** runs locally, handles bad input, 5+ unit tests, GitHub-ready README.

### Week 2 — Pointers/Stacks + LLM API Basics (Milestone: Structured LLM App)
- **DSA:** Two pointers, sliding window, stack, queue (12 problems).
- **AI Eng:** async I/O (`asyncio`), HTTP APIs, Pydantic/JSON schemas, prompt basics, structured outputs.
- **Build:** `projects/week2_structured_extractor/` — LLM-powered text extractor with schema validation (Ollama/local).
- **Agentic:** intro to tool calling conceptually; deterministic wrappers.
- **Gate:** schema-validated outputs, retries, error handling, eval on 20 sample inputs.

### Week 3 — Trees/Graphs I + Embeddings/RAG Foundations (Milestone: Mini RAG)
- **DSA:** Binary search, linked list basics, trees (BFS/DFS) (12 problems).
- **AI Eng:** embeddings, vector similarity, chunking, retrieval, prompt grounding, citations.
- **Build:** `projects/week3_mini_rag/` — ingest docs -> chunk/embed -> retrieve -> answer with sources.
- **FDE skill:** data intake from messy files (PDF/txt/md) + config-driven pipeline.
- **Gate:** answers cite sources, basic retrieval metrics (top-k hit rate) on 15 Q&A pairs.

### Week 4 — Graphs/Heaps + Production RAG (Milestone: Evaluated RAG Service)
- **DSA:** Graphs (BFS/DFS/topological sort), heaps/priority queue (10-12 problems).
- **AI Eng:** hybrid retrieval, reranking concepts, FastAPI service, logging, latency/cost tracking, evals.
- **Build:** `projects/week4_rag_service/` — FastAPI RAG API with `/ingest`, `/ask`, eval script.
- **FDE skill:** integration contract (API spec), auth basics, env config.
- **Gate:** automated eval report, latency logs, guardrail for "I don't know".

### Week 5 — DP Intro + Agent Foundations (Milestone: Single-Agent Tool User)
- **DSA:** 1D DP, greedy basics (10 problems; focus on patterns).
- **Agentic:** ReAct loop, tool/function calling, state machine, planning, reflection, failure modes.
- **Build:** `projects/week5_tool_agent/` — agent that uses tools (calculator, file search, web/docs fetch mock/local) with step trace.
- **Safety:** max-steps, tool allowlist, input validation, loop detection.
- **Gate:** solves 10 benchmark tasks with trace logs; handles tool errors gracefully.

### Week 6 — DP/Review + Advanced Agentic Systems (Milestone: Multi-Tool/Memory Agent)
- **DSA:** 2D DP/select problems + mixed review (10 problems).
- **Agentic:** short/long-term memory, multi-agent orchestration, MCP concepts, trajectory evaluation, human-in-loop.
- **Build:** `projects/week6_research_agent/` — research/coding assistant with memory + MCP or MCP-style tool interface + eval harness.
- **Gate:** trajectory eval on 10 scenarios, memory persistence, failure-mode tests.

### Week 7 — FDE Execution (Milestone: Client Integration Prototype)
- **DSA:** mixed timed sets (2 medium/day) + pattern review.
- **FDE:** ambiguous problem scoping, discovery questions, technical spec, rapid prototype, legacy/API integration, demo.
- **Build:** `projects/week7_fde_demo/` — end-to-end prototype integrating "messy" CSV/API data into an agentic workflow; includes spec, runbook, demo script.
- **Gate:** stakeholder-style one-pager, working demo, trade-off doc, hardened error handling.

### Week 8 — Capstone + Interview Readiness (Milestone: Job-Ready Portfolio)
- **DSA:** 20 mixed problems (timed), explain solutions aloud.
- **Capstone:** polish best 2 projects into portfolio-grade repos; add architecture diagrams, evals, CI/tests.
- **Build:** `projects/capstone_agentic_platform/` — small agentic AI platform combining RAG + tools + observability + FDE-style deployment README.
- **Interview drills:** 3 mock DSA walkthroughs, 2 system-design (RAG/agent), 2 FDE scoping mocks.
- **Gate:** 4 portfolio projects, 80+ DSA problems logged, can explain trade-offs and debug live.

## Portfolio Deliverables (minimum)
1. Structured LLM extractor (schemas + eval)
2. Evaluated RAG API (retrieval metrics + guardrails)
3. Tool-using agent with traces/safety
4. FDE client integration demo (spec + prototype + trade-offs)

## Progress Tracking
- Update `PROGRESS.md` after every session: completed, evidence (file/problem link), weak spots, next action.
- Weekly review: score DSA patterns (0-3), AI/Agent/FDE confidence (0-5), adjust plan.
