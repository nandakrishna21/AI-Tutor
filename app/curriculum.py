CURRICULUM = {
    "title": "8-Week AI Engineering + Agentic AI + FDE + Full Stack Roadmap",
    "profile": "Absolute beginner | Python | 60 hrs/week | Build-first | Daily English practice",
    "tracks": [
        "DSA",
        "AI Engineering",
        "Agentic AI",
        "FDE",
        "Full Stack Engineering",
        "English & Interview Communication"
    ],
    "weeks": [
        {
            "id": 1,
            "title": "Python Foundations + DSA Core I",
            "milestone": "CLI Data Tool",
            "goal": "Get comfortable with Python, Git, and problem-solving basics while building a real CLI tool.",
            "dsa": {
                "topics": [
                    "Big-O",
                    "Arrays",
                    "Strings",
                    "Hash maps/sets"
                ],
                "problems": [
                    "Two Sum",
                    "Valid Anagram",
                    "Contains Duplicate",
                    "Group Anagrams",
                    "Top K Frequent (later)"
                ],
                "target": "12 easy-medium problems"
            },
            "build": {
                "name": "CLI Notes Manager",
                "path": "projects/week1_cli_notes/",
                "tasks": [
                    "Create notes.py with add/list/delete/exit commands",
                    "Persist notes to notes.json (id, text, created_at)",
                    "Handle bad input without crashing",
                    "Add 5+ unit tests (stretch)",
                    "Write README with problem/user/run steps"
                ]
            },
            "ai_engineering": [
                "Python basics, venv, typing, functions, files, JSON",
                "Debugging and error handling"
            ],
            "agentic_ai": [
                "What LLMs/agents are (concept only)"
            ],
            "fde": [
                "Write a 1-page problem spec (user, inputs/outputs, constraints, success)"
            ],
            "english_communication": [
                "Daily 20-min speaking: introduce yourself (name, background, goal) out loud.",
                "Learn 10 tech words/day (variable, function, loop, array, bug, test).",
                "Practice: explain your Week 1 CLI project in 60 seconds.",
                "Shadowing: listen and repeat 5 minutes from BBC 6 Minute English."
            ],
            "resources": [
                {
                    "label": "Python Tutorial (official)",
                    "url": "https://docs.python.org/3/tutorial/"
                },
                {
                    "label": "Automate the Boring Stuff (free)",
                    "url": "https://automatetheboringstuff.com/"
                },
                {
                    "label": "NeetCode Roadmap",
                    "url": "https://neetcode.io/roadmap"
                },
                {
                    "label": "VisuAlgo (data structures)",
                    "url": "https://visualgo.net/"
                },
                {
                    "label": "LeetCode - Two Sum",
                    "url": "https://leetcode.com/problems/two-sum/"
                },
                {
                    "label": "Git Basics (official)",
                    "url": "https://git-scm.com/docs/gittutorial"
                },
                {
                    "label": "MDN HTML Basics",
                    "url": "https://developer.mozilla.org/en-US/docs/Learn_web_development/Getting_started/Your_first_website/Creating_the_content"
                }
            ],
            "gate": [
                "CLI runs locally",
                "Bad input handled",
                "5+ tests or manual test cases",
                "README written"
            ],
            "days": [
                {
                    "day": 1,
                    "title": "Setup + Python basics",
                    "dsa": "Big-O basics; solve/attempt Two Sum (hash map idea)",
                    "build": "Install Python/VS Code, create `notes.py`, implement add/list skeleton",
                    "english": "Introduce yourself (60 sec) aloud; learn 10 coding terms",
                    "review": "Write what you learned in PROGRESS.md",
                    "est_hours": 10
                },
                {
                    "day": 2,
                    "title": "Arrays & Hashing",
                    "dsa": "LeetCode: Contains Duplicate, Valid Anagram",
                    "build": "Implement `add` + `list` commands; JSON save/load",
                    "english": "Shadow 5 min (BBC 6 Minute English); repeat aloud",
                    "review": "Test commands manually",
                    "est_hours": 10
                },
                {
                    "day": 3,
                    "title": "Hash maps in practice",
                    "dsa": "LeetCode: Two Sum (finish), Group Anagrams (read/attempt)",
                    "build": "Add `delete <id>` + input validation",
                    "english": "Explain your project in simple English (2 min)",
                    "review": "Note bugs/fixes",
                    "est_hours": 10
                },
                {
                    "day": 4,
                    "title": "Strings + edge cases",
                    "dsa": "LeetCode: Valid Palindrome or String problem; review hash pattern",
                    "build": "Handle bad input, empty file, missing id",
                    "english": "Practice 'Tell me about yourself' (90 sec)",
                    "review": "Write README draft",
                    "est_hours": 10
                },
                {
                    "day": 5,
                    "title": "Functions & clean code",
                    "dsa": "2 DSA problems (arrays/hash) + review mistakes",
                    "build": "Refactor into functions; add help/exit",
                    "english": "Record yourself explaining your code; listen back",
                    "review": "List weak spots",
                    "est_hours": 10
                },
                {
                    "day": 6,
                    "title": "Mini project polish",
                    "dsa": "Timed: 2 easy DSA problems",
                    "build": "Add 3-5 manual tests; optional pytest tests",
                    "english": "Tech vocabulary: explain function/loop/bug/test in sentences",
                    "review": "Update PROGRESS.md evidence",
                    "est_hours": 10
                },
                {
                    "day": 7,
                    "title": "Review + mock",
                    "dsa": "Review all Week 1 DSA patterns",
                    "build": "Demo CLI end-to-end; final README",
                    "english": "Mock: explain project + week learnings (5 min)",
                    "review": "Weekly review: what to improve",
                    "est_hours": 6
                }
            ],
            "full_stack": [
                "Web/dev basics: how frontend, backend, API, DB fit together.",
                "Install VS Code + Git + Node basics (optional) and run local Python app.",
                "Learn HTML/CSS basics (page structure, forms, buttons).",
                "Build a simple HTML page for your CLI project notes (static)."
            ]
        },
        {
            "id": 2,
            "title": "Pointers/Stacks + LLM API Basics",
            "milestone": "Structured LLM Extractor",
            "goal": "Learn core DSA patterns and call an LLM to produce validated structured output.",
            "dsa": {
                "topics": [
                    "Two pointers",
                    "Sliding window",
                    "Stack",
                    "Queue"
                ],
                "problems": [
                    "Valid Palindrome",
                    "Two Sum II",
                    "Best Time to Buy/Sell Stock",
                    "Valid Parentheses",
                    "Min Stack"
                ],
                "target": "12 problems"
            },
            "build": {
                "name": "Structured LLM Extractor",
                "path": "projects/week2_structured_extractor/",
                "tasks": [
                    "Set up local LLM with Ollama (or free API)",
                    "Define Pydantic schema for extracted fields",
                    "Build extractor script/service with prompt + schema validation",
                    "Add retries and error handling",
                    "Evaluate on 20 sample inputs"
                ]
            },
            "ai_engineering": [
                "asyncio basics",
                "HTTP APIs",
                "Pydantic/JSON schemas",
                "Prompting for structured output"
            ],
            "agentic_ai": [
                "Tool calling concept",
                "Deterministic wrappers around LLMs"
            ],
            "fde": [
                "Define input/output contract and failure cases"
            ],
            "english_communication": [
                "Explain a DSA solution aloud (problem -> approach -> complexity).",
                "Practice STAR method for behavioral answers (Situation, Task, Action, Result).",
                "Record yourself explaining your extractor project; note unclear sentences.",
                "Learn API/JSON vocabulary and use it in sentences."
            ],
            "resources": [
                {
                    "label": "Pydantic Docs",
                    "url": "https://docs.pydantic.dev/"
                },
                {
                    "label": "FastAPI Tutorial",
                    "url": "https://fastapi.tiangolo.com/tutorial/"
                },
                {
                    "label": "Ollama",
                    "url": "https://ollama.com/"
                },
                {
                    "label": "Ollama Python",
                    "url": "https://github.com/ollama/ollama-python"
                },
                {
                    "label": "Python asyncio",
                    "url": "https://docs.python.org/3/library/asyncio.html"
                },
                {
                    "label": "NeetCode - Stack",
                    "url": "https://neetcode.io/roadmap"
                },
                {
                    "label": "MDN JavaScript Guide",
                    "url": "https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide"
                },
                {
                    "label": "MDN Fetch API",
                    "url": "https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch"
                }
            ],
            "gate": [
                "Schema-validated outputs",
                "Retries/errors handled",
                "20-input eval recorded"
            ],
            "days": [
                {
                    "day": 1,
                    "title": "Two pointers",
                    "dsa": "Learn pattern; Two Sum II / Valid Palindrome",
                    "build": "Set up project folder + virtual env for extractor",
                    "english": "Explain two-pointer approach aloud",
                    "review": "Log progress",
                    "est_hours": 10
                },
                {
                    "day": 2,
                    "title": "Sliding window",
                    "dsa": "Best Time to Buy/Sell Stock + one window problem",
                    "build": "Build basic LLM call (Ollama/local)",
                    "english": "STAR method intro: write 1 story",
                    "review": "Save notes",
                    "est_hours": 10
                },
                {
                    "day": 3,
                    "title": "Stack/Queue",
                    "dsa": "Valid Parentheses, Min Stack (study)",
                    "build": "Define Pydantic schema for extracted fields",
                    "english": "Explain schema validation in English",
                    "review": "Test cases",
                    "est_hours": 10
                },
                {
                    "day": 4,
                    "title": "Async + APIs",
                    "dsa": "2 stack/queue problems",
                    "build": "Add async/API structure + error handling",
                    "english": "Practice answering: 'What did you build this week?'",
                    "review": "Review mistakes",
                    "est_hours": 10
                },
                {
                    "day": 5,
                    "title": "Structured outputs",
                    "dsa": "Mixed DSA review (2 problems)",
                    "build": "Validate output + retries/fallback",
                    "english": "Record 2-min project explanation",
                    "review": "Debug log",
                    "est_hours": 10
                },
                {
                    "day": 6,
                    "title": "Evaluation",
                    "dsa": "Timed 2 problems",
                    "build": "Run extractor on 20 sample inputs; record results",
                    "english": "Mock HR: strengths/weakness, project summary",
                    "review": "README + eval notes",
                    "est_hours": 10
                },
                {
                    "day": 7,
                    "title": "Review + mock",
                    "dsa": "Pattern recap",
                    "build": "Polish demo and error messages",
                    "english": "Mock interview: explain project + trade-offs",
                    "review": "Weekly review",
                    "est_hours": 6
                }
            ],
            "full_stack": [
                "JavaScript basics: variables, functions, arrays, objects, fetch().",
                "Understand REST APIs + JSON request/response.",
                "Create a simple web page that calls a local FastAPI endpoint.",
                "Use browser devtools (Network/Console) for debugging."
            ]
        },
        {
            "id": 3,
            "title": "Trees/Graphs I + Embeddings/RAG Foundations",
            "milestone": "Mini RAG",
            "goal": "Understand retrieval-augmented generation by building a small document Q&A system.",
            "dsa": {
                "topics": [
                    "Binary search",
                    "Linked list basics",
                    "Trees",
                    "BFS/DFS"
                ],
                "problems": [
                    "Binary Search",
                    "Invert Binary Tree",
                    "Max Depth",
                    "Level Order Traversal",
                    "Reverse Linked List"
                ],
                "target": "12 problems"
            },
            "build": {
                "name": "Mini RAG",
                "path": "projects/week3_mini_rag/",
                "tasks": [
                    "Ingest txt/md files from a folder",
                    "Chunk documents with metadata (source, chunk id)",
                    "Create embeddings and store vectors (FAISS/Chroma/local)",
                    "Retrieve top-k chunks for a question",
                    "Generate answer with source citations"
                ]
            },
            "ai_engineering": [
                "Embeddings",
                "Vector similarity",
                "Chunking",
                "Retrieval",
                "Prompt grounding/citations"
            ],
            "agentic_ai": [
                "RAG as a tool for agents (concept)"
            ],
            "fde": [
                "Handle messy real files and config-driven ingestion"
            ],
            "english_communication": [
                "Practice 'Tell me about yourself' (90 seconds) and refine.",
                "Explain how RAG works in simple English (5 sentences).",
                "Mock interview: answer 3 common HR questions in writing, then speak them.",
                "Daily pronunciation/shadowing 10 minutes."
            ],
            "resources": [
                {
                    "label": "Hugging Face LLM Course",
                    "url": "https://huggingface.co/learn/llm-course/chapter1/1"
                },
                {
                    "label": "Sentence Transformers",
                    "url": "https://www.sbert.net/"
                },
                {
                    "label": "FAISS Wiki",
                    "url": "https://github.com/facebookresearch/faiss/wiki"
                },
                {
                    "label": "Chroma Docs",
                    "url": "https://docs.trychroma.com/"
                },
                {
                    "label": "NeetCode - Trees",
                    "url": "https://neetcode.io/roadmap"
                },
                {
                    "label": "React Learn",
                    "url": "https://react.dev/learn"
                }
            ],
            "gate": [
                "Answers include citations",
                "Top-k hit rate measured on 15 Q&A pairs"
            ],
            "days": [
                {
                    "day": 1,
                    "title": "Binary search",
                    "dsa": "Binary Search + pattern notes",
                    "build": "Create mini_rag project structure and ingestion",
                    "english": "Explain binary search aloud step-by-step",
                    "review": "Log",
                    "est_hours": 10
                },
                {
                    "day": 2,
                    "title": "Trees basics",
                    "dsa": "Invert Binary Tree, Max Depth",
                    "build": "Chunk txt/md files with metadata",
                    "english": "Explain chunking in simple English",
                    "review": "Test chunks",
                    "est_hours": 10
                },
                {
                    "day": 3,
                    "title": "BFS/DFS",
                    "dsa": "Level Order Traversal / DFS problem",
                    "build": "Generate/store embeddings (FAISS/Chroma)",
                    "english": "Read/listen 10 min English tech content",
                    "review": "Notes",
                    "est_hours": 10
                },
                {
                    "day": 4,
                    "title": "Retrieval",
                    "dsa": "Linked list/review problem",
                    "build": "Implement top-k retrieval for a question",
                    "english": "Explain RAG in 5 simple sentences",
                    "review": "Debug",
                    "est_hours": 10
                },
                {
                    "day": 5,
                    "title": "Grounded answers",
                    "dsa": "2 mixed problems",
                    "build": "Generate answer with source citations",
                    "english": "Mock: 'How does your RAG work?' (2 min)",
                    "review": "Eval Q&A pairs",
                    "est_hours": 10
                },
                {
                    "day": 6,
                    "title": "Eval + polish",
                    "dsa": "Timed 2 problems",
                    "build": "Measure top-k hit rate on 15 Q&A",
                    "english": "Write project summary for interview",
                    "review": "README",
                    "est_hours": 10
                },
                {
                    "day": 7,
                    "title": "Review + mock",
                    "dsa": "Week review",
                    "build": "Demo mini RAG with citations",
                    "english": "Mock interview + English shadowing",
                    "review": "Weekly review",
                    "est_hours": 6
                }
            ],
            "full_stack": [
                "React basics: components, props, state, useEffect.",
                "Build a simple React/Vite UI for Mini RAG (question input + answer).",
                "Connect frontend to backend API (CORS basics).",
                "Show sources/citations in UI."
            ]
        },
        {
            "id": 4,
            "title": "Graphs/Heaps + Production RAG",
            "milestone": "Evaluated RAG Service",
            "goal": "Turn RAG into a service with evaluation, logging, and guardrails.",
            "dsa": {
                "topics": [
                    "Graphs (BFS/DFS/topological sort)",
                    "Heaps / priority queue"
                ],
                "problems": [
                    "Number of Islands",
                    "Clone Graph",
                    "Course Schedule",
                    "Kth Largest",
                    "Task Scheduler"
                ],
                "target": "10-12 problems"
            },
            "build": {
                "name": "RAG API Service",
                "path": "projects/week4_rag_service/",
                "tasks": [
                    "Expose /ingest and /ask endpoints with FastAPI",
                    "Add logging, latency measurement, and config/env vars",
                    "Implement 'I don't know' guardrail when retrieval is weak",
                    "Create eval script and report (hit rate/answer quality)",
                    "Document API contract"
                ]
            },
            "ai_engineering": [
                "FastAPI services",
                "Observability basics",
                "Eval pipelines",
                "Latency/cost awareness",
                "Hybrid retrieval concepts"
            ],
            "agentic_ai": [
                "Agent-ready tools/APIs design"
            ],
            "fde": [
                "Integration contract, auth basics, deployment/runbook thinking"
            ],
            "english_communication": [
                "Explain system design simply: 'How my RAG API works' (2 minutes).",
                "Practice clarifying questions like an FDE: 'Who is the user? What is success?'",
                "Do 1 Google Interview Warmup session (technical/behavioral).",
                "Write and rehearse a bug-story using STAR."
            ],
            "resources": [
                {
                    "label": "FastAPI Docs",
                    "url": "https://fastapi.tiangolo.com/"
                },
                {
                    "label": "12-Factor App",
                    "url": "https://12factor.net/"
                },
                {
                    "label": "Google SRE Workbook (free)",
                    "url": "https://sre.google/workbook/table-of-contents/"
                },
                {
                    "label": "Pydantic Settings",
                    "url": "https://docs.pydantic.dev/latest/concepts/pydantic_settings/"
                },
                {
                    "label": "NeetCode - Graphs",
                    "url": "https://neetcode.io/roadmap"
                },
                {
                    "label": "Render Deploy FastAPI",
                    "url": "https://render.com/docs/deploy-fastapi"
                }
            ],
            "gate": [
                "Automated eval report",
                "Latency logs",
                "Guardrail works",
                "API spec in README"
            ],
            "days": [
                {
                    "day": 1,
                    "title": "Graphs BFS/DFS",
                    "dsa": "Number of Islands",
                    "build": "Create FastAPI app skeleton (`/health`)",
                    "english": "Explain API in plain English",
                    "review": "Log",
                    "est_hours": 10
                },
                {
                    "day": 2,
                    "title": "Graph practice",
                    "dsa": "Clone Graph / graph traversal",
                    "build": "Build `/ingest` endpoint",
                    "english": "Practice clarifying questions (FDE style)",
                    "review": "Test API",
                    "est_hours": 10
                },
                {
                    "day": 3,
                    "title": "Topo sort/heaps",
                    "dsa": "Course Schedule or heap problem",
                    "build": "Build `/ask` endpoint + retrieval",
                    "english": "Explain trade-offs: speed vs accuracy",
                    "review": "Debug",
                    "est_hours": 10
                },
                {
                    "day": 4,
                    "title": "Service quality",
                    "dsa": "Kth Largest / Task Scheduler",
                    "build": "Add logging, latency, config/env vars",
                    "english": "STAR story: debugging/problem-solving",
                    "review": "Eval script",
                    "est_hours": 10
                },
                {
                    "day": 5,
                    "title": "Guardrails/eval",
                    "dsa": "2 mixed graph/heap problems",
                    "build": "Add 'I don't know' guardrail + eval report",
                    "english": "Present project in 3 minutes",
                    "review": "Docs",
                    "est_hours": 10
                },
                {
                    "day": 6,
                    "title": "Hardening",
                    "dsa": "Timed set",
                    "build": "API docs, error handling, cleanup",
                    "english": "Google Interview Warmup / mock questions",
                    "review": "README/runbook",
                    "est_hours": 10
                },
                {
                    "day": 7,
                    "title": "Review + mock",
                    "dsa": "Pattern review",
                    "build": "End-to-end demo",
                    "english": "FDE mock: scope + explain system",
                    "review": "Weekly review",
                    "est_hours": 6
                }
            ],
            "full_stack": [
                "FastAPI full stack: routes, validation, static files, env config.",
                "Add frontend dashboard for RAG service (upload/ingest/ask).",
                "Persist data with SQLite (basic) and handle errors.",
                "Deploy basics: Render/Vercel concepts, health checks."
            ]
        },
        {
            "id": 5,
            "title": "DP Intro + Agent Foundations",
            "milestone": "Single-Agent Tool User",
            "goal": "Build a safe tool-using agent with a visible reasoning/trace loop.",
            "dsa": {
                "topics": [
                    "1D Dynamic Programming",
                    "Greedy basics"
                ],
                "problems": [
                    "Climbing Stairs",
                    "House Robber",
                    "Coin Change",
                    "Longest Increasing Subsequence",
                    "Maximum Subarray"
                ],
                "target": "10 problems"
            },
            "build": {
                "name": "Tool-Using Agent",
                "path": "projects/week5_tool_agent/",
                "tasks": [
                    "Implement a ReAct-style loop (thought/plan, tool, observation)",
                    "Add tools: calculator, file search, notes lookup (local)",
                    "Add state machine + max-step limit",
                    "Log full trace for each run",
                    "Handle tool errors and unknown tool requests safely"
                ]
            },
            "ai_engineering": [
                "Structured tool schemas",
                "State management",
                "Logging/traces"
            ],
            "agentic_ai": [
                "ReAct",
                "Tool/function calling",
                "Planning/reflection",
                "Failure modes (loops, hallucinated tools)"
            ],
            "fde": [
                "Map business task to tool workflow; define safe boundaries"
            ],
            "english_communication": [
                "Explain an agent loop (plan, tool, observe) to a non-technical person.",
                "Practice behavioral answers: challenge, conflict, failure, learning.",
                "Mock technical interview: explain your thought process while coding.",
                "Improve fluency: summarize one tech article aloud daily."
            ],
            "resources": [
                {
                    "label": "Anthropic: Building Effective Agents",
                    "url": "https://www.anthropic.com/research/building-effective-agents"
                },
                {
                    "label": "ReAct Paper (arXiv)",
                    "url": "https://arxiv.org/abs/2210.03629"
                },
                {
                    "label": "OpenAI Cookbook",
                    "url": "https://cookbook.openai.com/"
                },
                {
                    "label": "OWASP LLM Top 10",
                    "url": "https://owasp.org/www-project-top-10-for-large-language-model-applications/"
                },
                {
                    "label": "NeetCode - 1D DP",
                    "url": "https://neetcode.io/roadmap"
                },
                {
                    "label": "Redux Toolkit Quick Start",
                    "url": "https://redux-toolkit.js.org/tutorials/quick-start"
                }
            ],
            "gate": [
                "Solves 10 benchmark tasks",
                "Trace logs saved",
                "Loop/invalid-tool protections work"
            ],
            "days": [
                {
                    "day": 1,
                    "title": "DP intro",
                    "dsa": "Climbing Stairs + DP pattern",
                    "build": "Design agent state machine and tool schema",
                    "english": "Explain agent loop simply",
                    "review": "Log",
                    "est_hours": 10
                },
                {
                    "day": 2,
                    "title": "1D DP",
                    "dsa": "House Robber / Min Cost Climbing Stairs",
                    "build": "Implement tool functions (calculator/file search)",
                    "english": "Explain tools and safety rules",
                    "review": "Test tools",
                    "est_hours": 10
                },
                {
                    "day": 3,
                    "title": "DP practice",
                    "dsa": "Coin Change (study/attempt)",
                    "build": "Build ReAct-style loop with max steps",
                    "english": "Mock: explain thought process while coding",
                    "review": "Trace logs",
                    "est_hours": 10
                },
                {
                    "day": 4,
                    "title": "Agent safety",
                    "dsa": "1 DP + 1 review problem",
                    "build": "Add tool allowlist, validation, error handling",
                    "english": "Behavioral: challenge/failure story",
                    "review": "Debug",
                    "est_hours": 10
                },
                {
                    "day": 5,
                    "title": "Tracing/eval",
                    "dsa": "2 mixed problems",
                    "build": "Run 10 benchmark tasks and save traces",
                    "english": "Record technical explanation (2-3 min)",
                    "review": "Improve prompts",
                    "est_hours": 10
                },
                {
                    "day": 6,
                    "title": "Polish",
                    "dsa": "Timed practice",
                    "build": "README + architecture notes",
                    "english": "Mock interview: agent design",
                    "review": "Progress update",
                    "est_hours": 10
                },
                {
                    "day": 7,
                    "title": "Review + mock",
                    "dsa": "DP review",
                    "build": "Demo agent with safe tool use",
                    "english": "Communication review",
                    "review": "Weekly review",
                    "est_hours": 6
                }
            ],
            "full_stack": [
                "Build agent UI: chat panel, tool trace, loading/error states.",
                "State management basics (Redux/Context) and API integration.",
                "Store chat history in local storage/DB.",
                "Add safe UX: confirmations and clear error messages."
            ]
        },
        {
            "id": 6,
            "title": "Advanced Agentic Systems",
            "milestone": "Memory/Research Agent",
            "goal": "Build a multi-tool agent with memory and evaluation.",
            "dsa": {
                "topics": [
                    "2D DP / selected DP",
                    "Mixed review"
                ],
                "problems": [
                    "Unique Paths",
                    "Longest Common Subsequence",
                    "Word Break",
                    "Mixed NeetCode review"
                ],
                "target": "10 problems"
            },
            "build": {
                "name": "Research Agent with Memory",
                "path": "projects/week6_research_agent/",
                "tasks": [
                    "Add short-term conversation state and long-term memory store",
                    "Add MCP or MCP-style tool interface",
                    "Support multi-step research/coding tasks",
                    "Build trajectory eval harness (10 scenarios)",
                    "Add human-in-the-loop confirmation for risky actions"
                ]
            },
            "ai_engineering": [
                "Persistence",
                "Evaluation harnesses",
                "Interface contracts"
            ],
            "agentic_ai": [
                "Memory architectures",
                "Multi-agent/orchestrator patterns",
                "MCP",
                "Trajectory evaluation",
                "Human-in-the-loop"
            ],
            "fde": [
                "Design for real user workflows and auditability"
            ],
            "english_communication": [
                "Practice trade-off communication: 'I chose X over Y because...'",
                "Explain memory/MCP design in clear structured English.",
                "Do 1 mock HR + 1 mock technical communication round (self-record).",
                "Vocabulary: reliability, latency, trade-off, constraint, fallback."
            ],
            "resources": [
                {
                    "label": "Model Context Protocol Docs",
                    "url": "https://modelcontextprotocol.io/"
                },
                {
                    "label": "MCP Python SDK",
                    "url": "https://github.com/modelcontextprotocol/python-sdk"
                },
                {
                    "label": "Anthropic: Building Effective Agents",
                    "url": "https://www.anthropic.com/research/building-effective-agents"
                },
                {
                    "label": "LangGraph Concepts (open docs)",
                    "url": "https://langchain-ai.github.io/langgraph/concepts/"
                },
                {
                    "label": "NeetCode - 2D DP",
                    "url": "https://neetcode.io/roadmap"
                },
                {
                    "label": "Docker Get Started",
                    "url": "https://docs.docker.com/get-started/"
                }
            ],
            "gate": [
                "10-scenario trajectory eval",
                "Memory persists across runs",
                "Risky actions gated"
            ],
            "days": [
                {
                    "day": 1,
                    "title": "2D DP / review",
                    "dsa": "Unique Paths or LCS (study)",
                    "build": "Add memory store (JSON/local DB)",
                    "english": "Explain memory design clearly",
                    "review": "Log",
                    "est_hours": 10
                },
                {
                    "day": 2,
                    "title": "Memory + state",
                    "dsa": "DP/review problem",
                    "build": "Persist short/long-term memory",
                    "english": "Practice trade-off explanation",
                    "review": "Tests",
                    "est_hours": 10
                },
                {
                    "day": 3,
                    "title": "MCP/tool interface",
                    "dsa": "Mixed problem",
                    "build": "Add MCP-style tool interface (or MCP server basics)",
                    "english": "Explain MCP in simple terms",
                    "review": "Docs",
                    "est_hours": 10
                },
                {
                    "day": 4,
                    "title": "Evaluation harness",
                    "dsa": "2 review problems",
                    "build": "Build 10-scenario trajectory eval",
                    "english": "Mock technical communication",
                    "review": "Run eval",
                    "est_hours": 10
                },
                {
                    "day": 5,
                    "title": "Human-in-loop",
                    "dsa": "Timed problems",
                    "build": "Add confirmation for risky actions",
                    "english": "FDE-style status update writing",
                    "review": "Polish",
                    "est_hours": 10
                },
                {
                    "day": 6,
                    "title": "Portfolio quality",
                    "dsa": "Mixed set",
                    "build": "README, diagrams/notes, cleanup",
                    "english": "Record project walkthrough",
                    "review": "Evidence log",
                    "est_hours": 10
                },
                {
                    "day": 7,
                    "title": "Review + mock",
                    "dsa": "Weak-pattern review",
                    "build": "Demo research agent",
                    "english": "Mock HR + technical",
                    "review": "Weekly review",
                    "est_hours": 6
                }
            ],
            "full_stack": [
                "Full-stack agent app: auth basics (sessions/tokens concept), roles.",
                "Persist memory/tasks in DB; CRUD APIs.",
                "Add Dockerfile and local dev setup.",
                "Logging/monitoring basics in UI + backend."
            ]
        },
        {
            "id": 7,
            "title": "FDE Execution",
            "milestone": "Client Integration Prototype",
            "goal": "Practice forward-deployed delivery: ambiguous problem -> scoped prototype -> demo.",
            "dsa": {
                "topics": [
                    "Mixed timed sets",
                    "Pattern review"
                ],
                "problems": [
                    "2 mediums/day timed",
                    "Re-solve weak patterns"
                ],
                "target": "12+ mixed problems"
            },
            "build": {
                "name": "FDE Integration Demo",
                "path": "projects/week7_fde_demo/",
                "tasks": [
                    "Pick a realistic customer problem (support triage, ops assistant, doc Q&A)",
                    "Write discovery questions + 1-page technical spec",
                    "Integrate messy CSV/API/local data source",
                    "Build end-to-end prototype with agentic workflow",
                    "Create demo script, runbook, and trade-off doc"
                ]
            },
            "ai_engineering": [
                "Data integration",
                "Reliability/error handling",
                "Config/secrets hygiene"
            ],
            "agentic_ai": [
                "Apply agent where it adds value; keep deterministic where possible"
            ],
            "fde": [
                "Scoping",
                "Stakeholder communication",
                "Rapid prototyping",
                "Trade-offs",
                "Production hardening plan"
            ],
            "english_communication": [
                "FDE role-play: client discovery call (ask requirements, confirm scope).",
                "Write and present a 1-page project proposal verbally (3 minutes).",
                "Practice handling unclear questions: pause, clarify, structure answer.",
                "Email/message etiquette: write clear status update and demo summary."
            ],
            "resources": [
                {
                    "label": "OpenAI: Forward Deployed Engineers",
                    "url": "https://openai.com/index/introducing-forward-deployed-engineers/"
                },
                {
                    "label": "12-Factor App",
                    "url": "https://12factor.net/"
                },
                {
                    "label": "OWASP LLM Top 10",
                    "url": "https://owasp.org/www-project-top-10-for-large-language-model-applications/"
                },
                {
                    "label": "Google SRE Workbook",
                    "url": "https://sre.google/workbook/table-of-contents/"
                },
                {
                    "label": "Web.dev Performance/UX Basics",
                    "url": "https://web.dev/learn/performance"
                }
            ],
            "gate": [
                "Working demo",
                "Spec + runbook + trade-offs",
                "Handles messy input safely"
            ],
            "days": [
                {
                    "day": 1,
                    "title": "Problem discovery",
                    "dsa": "Timed 2 mediums",
                    "build": "Choose FDE problem + write discovery questions",
                    "english": "Role-play client discovery call",
                    "review": "Spec draft",
                    "est_hours": 10
                },
                {
                    "day": 2,
                    "title": "Scoping",
                    "dsa": "Mixed review",
                    "build": "Write 1-page technical spec",
                    "english": "Practice clarifying questions",
                    "review": "Scope lock",
                    "est_hours": 10
                },
                {
                    "day": 3,
                    "title": "Data integration",
                    "dsa": "Timed 2 mediums",
                    "build": "Integrate messy CSV/API/local data",
                    "english": "Explain data issues and fixes",
                    "review": "Tests",
                    "est_hours": 10
                },
                {
                    "day": 4,
                    "title": "Prototype build",
                    "dsa": "Mixed review",
                    "build": "Build end-to-end workflow",
                    "english": "Demo script draft (3-5 min)",
                    "review": "Debug",
                    "est_hours": 10
                },
                {
                    "day": 5,
                    "title": "Hardening",
                    "dsa": "Timed 2 mediums",
                    "build": "Add validation, logging, fallback behavior",
                    "english": "Practice stakeholder update",
                    "review": "Runbook",
                    "est_hours": 10
                },
                {
                    "day": 6,
                    "title": "Demo polish",
                    "dsa": "Mixed review",
                    "build": "Trade-offs doc + final demo",
                    "english": "Present demo aloud and refine",
                    "review": "README",
                    "est_hours": 10
                },
                {
                    "day": 7,
                    "title": "Review + mock",
                    "dsa": "Interview set",
                    "build": "Final FDE package",
                    "english": "Full mock interview",
                    "review": "Weekly review",
                    "est_hours": 6
                }
            ],
            "full_stack": [
                "End-to-end FDE full-stack prototype: form/upload + workflow + results.",
                "Integrate real-world messy input and show status/progress.",
                "Deployment/runbook: env vars, secrets, build/start commands.",
                "Polish UX for demo (clear flows, empty/loading states)."
            ]
        },
        {
            "id": 8,
            "title": "Capstone + Interview Readiness",
            "milestone": "Job-Ready Portfolio",
            "goal": "Polish portfolio, prove skills with evals, and practice interviews.",
            "dsa": {
                "topics": [
                    "Mixed interview sets",
                    "Explain solutions aloud"
                ],
                "problems": [
                    "Timed mixed easy/medium",
                    "Focus on weak patterns"
                ],
                "target": "20 problems"
            },
            "build": {
                "name": "Capstone Agentic Platform",
                "path": "projects/capstone_agentic_platform/",
                "tasks": [
                    "Combine RAG + tool-using agent + observability into one cohesive project",
                    "Add tests, eval scripts, and architecture diagram/notes",
                    "Polish top 2 projects for GitHub (README, setup, demo)",
                    "Run 3 DSA mock walkthroughs + 2 system design + 2 FDE scoping mocks",
                    "Create final interview story bank (STAR + technical trade-offs)"
                ]
            },
            "ai_engineering": [
                "System design",
                "Testing/evals",
                "Production hardening checklist"
            ],
            "agentic_ai": [
                "End-to-end agent system with safety and traces"
            ],
            "fde": [
                "Live scoping/demo narrative and trade-off communication"
            ],
            "english_communication": [
                "Full mock interview: HR + technical + project walkthrough.",
                "Prepare 5 project stories (problem, impact, trade-offs, metrics).",
                "Practice salary/role/strengths-weaknesses answers confidently.",
                "Final communication checklist: clarity, pace, structure, examples."
            ],
            "resources": [
                {
                    "label": "NeetCode Roadmap (review)",
                    "url": "https://neetcode.io/roadmap"
                },
                {
                    "label": "Anthropic: Building Effective Agents",
                    "url": "https://www.anthropic.com/research/building-effective-agents"
                },
                {
                    "label": "MCP Docs",
                    "url": "https://modelcontextprotocol.io/"
                },
                {
                    "label": "FastAPI Docs",
                    "url": "https://fastapi.tiangolo.com/"
                },
                {
                    "label": "Google SRE Workbook",
                    "url": "https://sre.google/workbook/table-of-contents/"
                },
                {
                    "label": "GitHub Actions Quickstart",
                    "url": "https://docs.github.com/en/actions/writing-workflows/quickstart"
                }
            ],
            "gate": [
                "4 portfolio projects",
                "80+ DSA problems logged",
                "Mock interviews completed",
                "Can explain trade-offs live"
            ],
            "days": [
                {
                    "day": 1,
                    "title": "Capstone planning",
                    "dsa": "Timed mixed set",
                    "build": "Pick 2 projects to polish + capstone scope",
                    "english": "Prepare project story #1",
                    "review": "Plan",
                    "est_hours": 10
                },
                {
                    "day": 2,
                    "title": "Capstone build",
                    "dsa": "Timed mixed set",
                    "build": "Integrate RAG + tools + observability basics",
                    "english": "Prepare project story #2",
                    "review": "Tests/eval",
                    "est_hours": 10
                },
                {
                    "day": 3,
                    "title": "Capstone hardening",
                    "dsa": "Timed mixed set",
                    "build": "Add docs, setup, architecture notes",
                    "english": "Prepare project story #3-5",
                    "review": "Cleanup",
                    "est_hours": 10
                },
                {
                    "day": 4,
                    "title": "DSA mock",
                    "dsa": "3 timed problems",
                    "build": "Fix top bugs/gaps",
                    "english": "Mock DSA explanation aloud",
                    "review": "Review",
                    "est_hours": 10
                },
                {
                    "day": 5,
                    "title": "System design mock",
                    "dsa": "2 timed problems",
                    "build": "Polish demo flow",
                    "english": "Mock RAG/agent system design",
                    "review": "Notes",
                    "est_hours": 10
                },
                {
                    "day": 6,
                    "title": "FDE + HR mock",
                    "dsa": "2 timed problems",
                    "build": "Final README/screenshots/demo steps",
                    "english": "Mock HR + salary/strengths/role fit",
                    "review": "Checklist",
                    "est_hours": 10
                },
                {
                    "day": 7,
                    "title": "Final review",
                    "dsa": "Weak patterns recap",
                    "build": "Portfolio submission checklist",
                    "english": "Final full mock interview",
                    "review": "Weekly review + next plan",
                    "est_hours": 6
                }
            ],
            "full_stack": [
                "Capstone full-stack polish: responsive UI, tests, README, demo script.",
                "Add CI/checks (lint/test) and production config.",
                "Deploy frontend+backend and verify end-to-end.",
                "Prepare portfolio walkthrough: architecture + trade-offs."
            ]
        }
    ],
    "global_resources": [
        {
            "label": "Python Docs",
            "url": "https://docs.python.org/3/"
        },
        {
            "label": "NeetCode Roadmap",
            "url": "https://neetcode.io/roadmap"
        },
        {
            "label": "Hugging Face LLM Course",
            "url": "https://huggingface.co/learn/llm-course/chapter1/1"
        },
        {
            "label": "FastAPI",
            "url": "https://fastapi.tiangolo.com/"
        },
        {
            "label": "Pydantic",
            "url": "https://docs.pydantic.dev/"
        },
        {
            "label": "Ollama",
            "url": "https://ollama.com/"
        },
        {
            "label": "MCP Docs",
            "url": "https://modelcontextprotocol.io/"
        },
        {
            "label": "Anthropic: Building Effective Agents",
            "url": "https://www.anthropic.com/research/building-effective-agents"
        },
        {
            "label": "ReAct Paper",
            "url": "https://arxiv.org/abs/2210.03629"
        },
        {
            "label": "OWASP LLM Top 10",
            "url": "https://owasp.org/www-project-top-10-for-large-language-model-applications/"
        }
    ],
    "english_resources": [
        {
            "label": "BBC Learning English (free)",
            "url": "https://www.bbc.co.uk/learningenglish"
        },
        {
            "label": "BBC 6 Minute English",
            "url": "https://www.bbc.co.uk/learningenglish/english/features/6-minute-english"
        },
        {
            "label": "VOA Learning English",
            "url": "https://learningenglish.voanews.com/"
        },
        {
            "label": "British Council LearnEnglish",
            "url": "https://learnenglish.britishcouncil.org/"
        },
        {
            "label": "TalkEnglish (speaking practice)",
            "url": "https://www.talkenglish.com/"
        },
        {
            "label": "Google Interview Warmup",
            "url": "https://grow.google/certificates/interview-warmup/"
        },
        {
            "label": "ESLFast Interview Practice",
            "url": "https://www.eslfast.com/robot/"
        },
        {
            "label": "USA Learns (free English course)",
            "url": "https://www.usalearns.org/"
        }
    ],
    "full_stack_resources": [
        {
            "label": "MDN Web Docs (HTML/CSS/JS)",
            "url": "https://developer.mozilla.org/en-US/"
        },
        {
            "label": "web.dev Learn",
            "url": "https://web.dev/learn"
        },
        {
            "label": "JavaScript.info",
            "url": "https://javascript.info/"
        },
        {
            "label": "React Docs",
            "url": "https://react.dev/learn"
        },
        {
            "label": "Vite Guide",
            "url": "https://vite.dev/guide/"
        },
        {
            "label": "FastAPI Tutorial",
            "url": "https://fastapi.tiangolo.com/tutorial/"
        },
        {
            "label": "SQLite Tutorial",
            "url": "https://www.sqlitetutorial.net/"
        },
        {
            "label": "Render Docs (Deploy)",
            "url": "https://render.com/docs"
        },
        {
            "label": "Docker Get Started",
            "url": "https://docs.docker.com/get-started/"
        },
        {
            "label": "GitHub Skills",
            "url": "https://skills.github.com/"
        }
    ]
}
