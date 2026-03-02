# PROJECT PLAN — CrewAI Web Research Agent

## Reference
Spec: `SPEC.md`
Repo: `crewai-research-agent`
LLM: DeepSeek API (`deepseek-chat`)
Approach: Iterative development — one agent at a time, validate before adding next

---

## Iterative Development Principle

Each agent is built, tested, and manually validated before the next agent is added.
No new agent is introduced until the previous one is confirmed working.

```
Add agent → smoke test → manual check → add tools → integration test → validate → next agent
```

---

## Tasks & Subtasks

---

### TASK 1 — Repo Scaffold ✅
- [x] 1.0 Read SPEC.md §8 — confirm scaffold matches spec
- [x] 1.1 Create `src/`, `outputs/` directories
- [x] 1.2 Add `.gitkeep` files
- [x] 1.3 Commit SPEC.md + PROJECT_PLAN.md
- [x] 1.N Verified: structure matches SPEC.md §8

---

### TASK 2 — Dependencies & Environment ✅
- [x] 2.0 Read SPEC.md §5, §7 — confirm packages and constraints
- [x] 2.1 Create `requirements.txt`
- [x] 2.2 Create `.env.example`
- [x] 2.3 Verify `.gitignore`
- [x] 2.N Verified: `.env` gitignored, packages install cleanly

---

### TASK 3 — Research Agent (Iteration 1)
**Goal:** Add Research Agent only. Validate before touching anything else.

- [ ] 3.0 Read SPEC.md §3 (Research Agent row only)
- [ ] 3.1 Create `src/agents.py` with `make_research_agent()` only
- [ ] 3.2 Manually verify: instantiate agent in Python shell, print role/goal
- [ ] 3.N Verify role + goal match SPEC.md §3 exactly

---

### TASK 4 — Smoke Tests: Research Agent
**Goal:** Automated test confirms agent instantiates correctly.

- [ ] 4.0 Create `tests/` directory + `tests/__init__.py`
- [ ] 4.1 Create `tests/test_agents.py`:
  - `test_research_agent_role()` — assert role == "Web Researcher"
  - `test_research_agent_goal()` — assert "5-7" in goal
  - `test_research_agent_no_tools()` — assert tools list is empty at instantiation
- [ ] 4.2 Run `pytest tests/` — must pass before proceeding
- [ ] 4.N All assertions pass; green

---

### TASK 5 — Research Agent + Tools (Iteration 2)
**Goal:** Attach search and scraper tools. Validate tool attachment.

- [ ] 5.0 Read SPEC.md §4 (Research Agent tool row only)
- [ ] 5.1 Create `src/tools.py` with `get_research_tools()` only
- [ ] 5.2 Update `make_research_agent(tools=[])` to accept and attach tools
- [ ] 5.3 Manually verify: agent has 2 tools attached
- [ ] 5.N Tool count == 2; correct tool types

---

### TASK 6 — Integration Tests: Research Agent + Tools
**Goal:** Automated tests confirm tool attachment and types.

- [ ] 6.0 Add `test_research_agent_has_tools()` to `tests/test_agents.py`
- [ ] 6.1 Create `tests/test_tools.py`:
  - `test_research_tools_count()` — assert len == 2
  - `test_research_tools_types()` — assert SerperDevTool and ScrapeWebsiteTool
- [ ] 6.2 Run `pytest tests/` — must pass before proceeding
- [ ] 6.N All tests pass

---

### TASK 7 — Analyst Agent (Iteration 3)
**Goal:** Add Analyst Agent. Wire Research → Analyst. Validate 2-agent handoff.

- [ ] 7.0 Read SPEC.md §3 (Analyst Agent row)
- [ ] 7.1 Add `make_analyst_agent()` to `src/agents.py`
- [ ] 7.2 Create `src/tasks.py` with `research_task` and `analysis_task`
- [ ] 7.3 Create minimal `src/main.py` — 2-agent crew, sequential, run with test topic
- [ ] 7.4 Manually validate: Research → Analyst handoff works
- [ ] 7.N Analyst output contains structured findings; no errors

---

### TASK 8 — Tests: Analyst Agent + 2-Agent Pipeline
**Goal:** Automated tests for Analyst Agent and pipeline.

- [ ] 8.0 Add `test_analyst_agent_role()` and `test_analyst_agent_no_tools()` to `tests/test_agents.py`
- [ ] 8.1 Create `tests/test_tasks.py`:
  - `test_task_descriptions_non_empty()`
  - `test_task_agent_assignments()`
- [ ] 8.2 Run `pytest tests/` — must pass before proceeding
- [ ] 8.N All tests pass; Analyst has no tools confirmed

---

### TASK 9 — Writer Agent + Full Pipeline (Iteration 4)
**Goal:** Add Writer Agent. Complete all three agents. Validate full pipeline.

- [ ] 9.0 Read SPEC.md §3 (Writer) and §2 (Output format)
- [ ] 9.1 Add `make_writer_agent(tools=[])` to `src/agents.py`
- [ ] 9.2 Add `get_writer_tools()` to `src/tools.py`
- [ ] 9.3 Add `writing_task` to `src/tasks.py`
- [ ] 9.4 Update `src/main.py` — full 3-agent crew with `--topic` CLI argument
- [ ] 9.5 Run: `python src/main.py --topic "test topic"`
- [ ] 9.6 Manually verify: report saved to `outputs/`, all sections present
- [ ] 9.N Report has Title, Executive Summary, Key Findings, Sources per SPEC.md §2

---

### TASK 10 — End-to-End Tests + Output Validation
**Goal:** Full test suite covering Writer, pipeline, and output format.

- [ ] 10.0 Add `test_writer_agent_role()` and `test_writer_agent_has_tools()` to `tests/test_agents.py`
- [ ] 10.1 Create `tests/test_pipeline.py`:
  - `test_main_importable()` — import main without errors
  - `test_output_file_created()` — run crew, assert file exists in `outputs/`
  - `test_output_contains_sections()` — assert required markdown headers present
- [ ] 10.2 Run `pytest tests/` — full suite must pass
- [ ] 10.N All tests pass end-to-end

---

### TASK 11 — Observability (Langfuse)
**Goal:** Add tracing so every agent step is visible.

- [ ] 11.0 Add `langfuse` to `requirements.txt`; add `LANGFUSE_*` keys to `.env.example`
- [ ] 11.1 Integrate Langfuse callback in `src/main.py`
- [ ] 11.2 Run a topic, verify traces in Langfuse dashboard
- [ ] 11.N Traces visible; no errors added by observability

---

### TASK 12 — Output & Sample Report
**Goal:** Timestamped reports, sample committed.

- [ ] 12.0 Read SPEC.md §2 — confirm filename format and sections
- [ ] 12.1 Ensure filename is `outputs/report_<YYYYMMDD_HHMMSS>.md`
- [ ] 12.2 Test with 3 different topics
- [ ] 12.3 Commit `outputs/sample_report.md`
- [ ] 12.N All 5 success criteria in SPEC.md §6 met

---

### TASK 13 — Documentation
**Goal:** Resume-ready README, docstrings, writeups.

- [ ] 13.0 Read SPEC.md §1 — README intro must match problem statement
- [ ] 13.1 Complete `README.md` — fill all TODO placeholders
- [ ] 13.2 Add Google-style docstrings to all `.py` files
- [ ] 13.3 Write `blog.md` (1200–1500 words)
- [ ] 13.4 Write `simple-explanation.md` (200–300 words)
- [ ] 13.N README examples work; diagram matches SPEC.md §5

---

### TASK 14 — Final Polish
**Goal:** Clean up, verify, tag release.

- [ ] 14.0 Read SPEC.md §6 + §7 — final checklist
- [ ] 14.1 Verify all SPEC.md §6 success criteria
- [ ] 14.2 Verify all SPEC.md §7 constraints
- [ ] 14.3 Run full `pytest tests/` — all green
- [ ] 14.4 Confirm `.env` not tracked
- [ ] 14.5 Tag: `git tag v1.0.0`
- [ ] 14.N Ship it

---

## Progress Tracker

| Task | Description | Status |
|------|-------------|--------|
| Task 1 | Repo Scaffold | done |
| Task 2 | Dependencies & Environment | done |
| Task 3 | Research Agent (Iteration 1) | done |
| Task 4 | Smoke Tests: Research Agent | pending |
| Task 5 | Research Agent + Tools (Iteration 2) | pending |
| Task 6 | Integration Tests: Research Agent + Tools | pending |
| Task 7 | Analyst Agent (Iteration 3) | pending |
| Task 8 | Tests: Analyst + 2-Agent Pipeline | pending |
| Task 9 | Writer Agent + Full Pipeline (Iteration 4) | pending |
| Task 10 | End-to-End Tests + Output Validation | pending |
| Task 11 | Observability (Langfuse) | pending |
| Task 12 | Output & Sample Report | pending |
| Task 13 | Documentation | pending |
| Task 14 | Final Polish | pending |
