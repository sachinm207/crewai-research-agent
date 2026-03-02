# SPEC — CrewAI Web Research Agent

## 1. Problem Statement
Researching a topic thoroughly requires searching multiple sources, reading and filtering
content, and synthesizing findings into a coherent report. This is time-consuming when
done manually.

This project builds an autonomous multi-agent system that takes any research topic as
input and produces a structured, readable markdown research report — automatically.

**Primary user:** The developer (you), running it from the command line.

---

## 2. Inputs & Outputs

### Input
| Field | Type | Example |
|-------|------|---------|
| `topic` | string (CLI argument) | `"impact of AI on healthcare"` |

### Output
| Field | Detail |
|-------|--------|
| Format | Markdown file (`.md`) |
| Location | `outputs/report_<YYYYMMDD_HHMMSS>.md` |
| Sections | Title, Executive Summary, Key Findings (3–5 points), Sources |

### Example invocation
```bash
python src/main.py --topic "impact of AI on healthcare"
```

### Example output file: `outputs/report_20260513_143022.md`
```markdown
# Research Report: Impact of AI on Healthcare

## Executive Summary
...

## Key Findings
1. ...
2. ...

## Sources
- [Title](URL)
```

---

## 3. Agent Roles

### Agent 1 — Research Agent
| Field | Detail |
|-------|--------|
| Role | Web Researcher |
| Goal | Find 5–7 credible web sources on the given topic and extract raw content |
| Tools | Web search, web scraper |
| Output | Raw notes: bullet points of facts + source URLs |

### Agent 2 — Analyst Agent
| Field | Detail |
|-------|--------|
| Role | Research Analyst |
| Goal | Read raw notes, remove noise, identify the 3–5 most important findings |
| Tools | None (pure LLM reasoning) |
| Output | Concise bullet-point findings with supporting evidence |

### Agent 3 — Writer Agent
| Field | Detail |
|-------|--------|
| Role | Technical Writer |
| Goal | Turn analyst findings into a polished, structured markdown report |
| Tools | File writer (saves report to disk) |
| Output | Final markdown report saved to `outputs/` |

---

## 4. Tool Contracts

| Tool | Used By | Input | Output |
|------|---------|-------|--------|
| `SerperDevTool` | Research Agent | search query string | list of URLs + snippets |
| `ScrapeWebsiteTool` | Research Agent | URL | page text content |
| `FileWriterTool` | Writer Agent | filename + content string | file written to `outputs/` |

---

## 5. Workflow

```
User Input (topic)
      │
      ▼
┌─────────────────┐
│  Research Agent │  ── searches web, scrapes pages → raw notes
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Analyst Agent  │  ── reads raw notes → key findings
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│   Writer Agent  │  ── writes markdown report → saves to outputs/
└────────┬────────┘
         │
         ▼
  report_<timestamp>.md
```

**Process type:** Sequential (each agent waits for the previous to finish)
**LLM:** DeepSeek API (`deepseek-chat` model)

---

## 6. Success Criteria

The project is considered complete when:

- [ ] Running `python src/main.py --topic "<any topic>"` completes without errors
- [ ] A markdown report is saved to `outputs/` with all required sections
- [ ] The report contains at least 3 key findings with source references
- [ ] The system works for at least 3 different topics (tested manually)
- [ ] README.md explains the project clearly enough for a non-technical reader

---

## 7. Constraints

- Must NOT commit `.env` (API keys) — only `.env.example`
- Must NOT hardcode API keys anywhere in source code
- Report generation must complete in under 5 minutes per topic
- Scope is limited to web research — no database, no UI, no API server
- DeepSeek API is the only LLM; no fallback to OpenAI/Anthropic

---

## 8. Project Structure

```
crewai-research-agent/
├── SPEC.md                  ← this file
├── PROJECT_PLAN.md          ← tasks, subtasks, commits (written next)
├── README.md                ← written last
├── requirements.txt
├── .env.example
├── .gitignore
├── src/
│   ├── agents.py            ← Agent 1, 2, 3 definitions
│   ├── tasks.py             ← Task definitions (one per agent)
│   ├── tools.py             ← Tool instantiation
│   └── main.py              ← CLI entry point, Crew assembly
└── outputs/                 ← generated reports (gitignored except sample)
    └── .gitkeep
```
