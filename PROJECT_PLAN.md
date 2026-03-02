# PROJECT PLAN — CrewAI Web Research Agent

## Reference
Spec: `SPEC.md`
Repo: `crewai-research-agent`
LLM: DeepSeek API (`deepseek-chat`)

---

## Tasks & Subtasks

---

### TASK 1 — Repo Scaffold
**Goal:** Establish the base project structure so every subsequent task has a home.

- [x] 1.0 Read SPEC.md §8 (Project Structure) — confirm scaffold matches spec before creating anything
- [x] 1.1 Create directory structure: `src/`, `outputs/`
- [x] 1.2 Add `outputs/.gitkeep` (track folder, ignore generated files)
- [x] 1.3 Commit `SPEC.md` + `PROJECT_PLAN.md`
- [x] 1.N Verify: `src/` and `outputs/` exist, first commit made, structure matches SPEC.md §8

---

### TASK 2 — Dependencies & Environment
**Goal:** Pin all dependencies and document required environment variables.

- [ ] 2.0 Read SPEC.md §5 (Workflow) and §7 (Constraints) — confirm required packages and env vars
- [ ] 2.1 Create `requirements.txt` with pinned versions:
  - `crewai`, `crewai-tools`, `python-dotenv`
- [ ] 2.2 Create `.env.example` with placeholders:
  - `DEEPSEEK_API_KEY=your_key_here`
  - `SERPER_API_KEY=your_key_here`
- [ ] 2.3 Verify `.gitignore` covers `.env`, `miscellaneous.md`, `__pycache__`, `.venv`, `outputs/*.md`
- [ ] 2.N Verify: running `pip install -r requirements.txt` succeeds; `.env` is gitignored per SPEC.md §7

---

### TASK 3 — Agent Definitions
**Goal:** Define all three agents per the spec — roles, goals, backstories, LLM config.

- [ ] 3.0 Read SPEC.md §3 (Agent Roles) — keep it open while writing agents.py
- [ ] 3.1 Create `src/agents.py`
- [ ] 3.2 Implement `ResearchAgent` — role, goal, backstory match SPEC.md §3 exactly
- [ ] 3.3 Implement `AnalystAgent` — role, goal, backstory match SPEC.md §3 exactly
- [ ] 3.4 Implement `WriterAgent` — role, goal, backstory match SPEC.md §3 exactly
- [ ] 3.5 Configure DeepSeek LLM; load API key from environment via python-dotenv
- [ ] 3.N Verify: each agent's role/goal matches SPEC.md §3 word-for-word intent; no agent has tools yet (that's Task 4)

---

### TASK 4 — Tool Integration
**Goal:** Attach the correct tools to agents per the spec's tool contracts.

- [ ] 4.0 Read SPEC.md §4 (Tool Contracts) — confirm which tool goes to which agent
- [ ] 4.1 Create `src/tools.py`
- [ ] 4.2 Instantiate `SerperDevTool` → Research Agent only (per SPEC.md §4)
- [ ] 4.3 Instantiate `ScrapeWebsiteTool` → Research Agent only (per SPEC.md §4)
- [ ] 4.4 Instantiate `FileWriterTool` → Writer Agent only (per SPEC.md §4)
- [ ] 4.5 Update `src/agents.py` to accept and attach tools
- [ ] 4.N Verify: tool assignments match SPEC.md §4 exactly; Analyst Agent has no tools (pure reasoning per spec)

---

### TASK 5 — Tasks, Crew & CLI
**Goal:** Wire agents into a sequential Crew and expose a CLI entry point.

- [ ] 5.0 Read SPEC.md §2 (Inputs & Outputs) and §5 (Workflow) — confirm CLI shape and process type
- [ ] 5.1 Create `src/tasks.py` — one Task per agent:
  - `research_task` — finds 5-7 sources, outputs raw notes with URLs (per SPEC.md §3)
  - `analysis_task` — extracts 3-5 key findings (per SPEC.md §3)
  - `writing_task` — produces markdown report with all sections (per SPEC.md §2)
- [ ] 5.2 Create `src/main.py`:
  - Parse `--topic` CLI argument (per SPEC.md §2)
  - Assemble Crew with sequential process (per SPEC.md §5)
  - `crew.kickoff(inputs={"topic": topic})`
- [ ] 5.3 Smoke test with a simple topic
- [ ] 5.N Verify: `python src/main.py --topic "test"` runs end-to-end; process is sequential per SPEC.md §5

---

### TASK 6 — Output & Reporting
**Goal:** Ensure output is well-structured, timestamped, and saved correctly.

- [ ] 6.0 Read SPEC.md §2 (Output format and sections) — confirm required report structure
- [ ] 6.1 Ensure report saves to `outputs/report_<YYYYMMDD_HHMMSS>.md` (per SPEC.md §2)
- [ ] 6.2 Verify report contains all sections: Title, Executive Summary, Key Findings, Sources (per SPEC.md §2)
- [ ] 6.3 Test with 3 different topics (per SPEC.md §6 success criteria)
- [ ] 6.4 Add `outputs/sample_report.md` as committed example
- [ ] 6.N Verify all 5 success criteria in SPEC.md §6 are met

---

### TASK 7 — Documentation
**Goal:** Make the project resume-ready with professional documentation.

- [ ] 7.0 Read SPEC.md §1 (Problem Statement) — README intro must reflect this accurately
- [ ] 7.1 Write `README.md`:
  - Project overview (what it does, what you learn)
  - Architecture diagram (ASCII, must match SPEC.md §5 workflow diagram)
  - Prerequisites and setup instructions
  - Usage with examples (must match SPEC.md §2 example invocation)
  - Key concepts learned (agents, tools, sequential process)
- [ ] 7.2 Add module-level docstrings to `agents.py`, `tasks.py`, `tools.py`, `main.py`
- [ ] 7.N Verify: README examples actually work; architecture diagram matches SPEC.md §5

---

### TASK 8 — Final Polish
**Goal:** Clean up, verify every success criterion, and tag the release.

- [ ] 8.0 Read SPEC.md §6 (Success Criteria) and §7 (Constraints) — this is the final checklist
- [ ] 8.1 Verify every item in SPEC.md §6 is met — check off each one explicitly
- [ ] 8.2 Verify every constraint in SPEC.md §7 is satisfied
- [ ] 8.3 Remove debug print statements or temporary code
- [ ] 8.4 Confirm `.env` is not tracked: `git status` should not show it
- [ ] 8.5 Tag release: `git tag v1.0.0`
- [ ] 8.N All SPEC.md §6 success criteria checked — project complete

---

## Progress Tracker

| Task | Status |
|------|--------|
| Task 1 — Repo Scaffold | done |
| Task 2 — Dependencies & Environment | pending |
| Task 3 — Agent Definitions | pending |
| Task 4 — Tool Integration | pending |
| Task 5 — Tasks, Crew & CLI | pending |
| Task 6 — Output & Reporting | pending |
| Task 7 — Documentation | pending |
| Task 8 — Final Polish | pending |
