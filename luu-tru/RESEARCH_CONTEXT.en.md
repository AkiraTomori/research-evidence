> **Bản lưu trữ, đã được thay thế (2026-12-11).** Không cập nhật file này. Tài liệu hiện hành bắt đầu tại [RESEARCH_CONTEXT.md](../RESEARCH_CONTEXT.md).

# Research Context and Decision Framework

> **Purpose:** record the context, frameworks, and research decisions for the **Graduation Project Internship** and the **Undergraduate Thesis**, so that a future session or Coding Agent can continue without the original conversation.
> This is not a repository README or a software implementation document.

| | |
|---|---|
| Created | 2026-12-11 |
| Last updated | 2026-12-11 |
| Topic selected | **No** |
| Baselines reproduced | **None** |
| Source of this version | A task brief pasted by the user on 2026-12-11. No earlier discussion transcript, paper, URL, source code, or experiment output was available in this workspace. |

## Table of Contents

0. [How to Read and Update This Document](#0-how-to-read-and-update-this-document)
1. [Researcher Context](#1-researcher-context)
2. [Research Competency Framework](#2-research-competency-framework)
3. [Topic Discovery Framework](#3-topic-discovery-framework)
4. [Paper, Baseline, and Benchmark Selection](#4-paper-baseline-and-benchmark-selection)
5. [Thesis Evaluation Framework](#5-thesis-evaluation-framework)
6. [Research Depth and Technical Contribution](#6-research-depth-and-technical-contribution)
7. [Research Directions Discussed](#7-research-directions-discussed)
8. [Current Constraints, Priorities, and Decisions](#8-current-constraints-priorities-and-decisions)
9. [Research Decision Log](#9-research-decision-log)
10. [Open Questions and Next Steps](#10-open-questions-and-next-steps)

---

## 0. How to Read and Update This Document

### Information types

| Type | Meaning | Where |
|---|---|---|
| **Fact** | Stated by the user or backed by recorded evidence | §1, §7 |
| **Framework** | Working method and criteria the user wants applied | §2–§6 |
| **Decision** | A choice the user has made | §8, §9 |
| **Hypothesis** | A testable claim not yet confirmed | §7.4 |
| **Open Question** | Unresolved | §7, §10 |

### Verification markers

- `TBD`: not yet determined or not yet provided.
- `Not verified`: mentioned, but nobody has checked it.
- `Needs investigation`: requires active work (search, reading, running code).

### Update rules

- Do not turn a hypothesis into a conclusion.
- Do not add a paper, URL, benchmark result, or research gap without a source. Record the source and the date checked.
- Do not mark `Reproduced` or `Selected` without evidence (for `Reproduced`) or an explicit user decision (for `Selected`).
- Append to the Decision Log (§9). Do not rewrite past rows.
- Do not fill missing content by inference.

---

## 1. Researcher Context

**Facts:**

- Information Technology student at **University of Science, VNU-HCM**.
- Background: Node.js, JavaScript/TypeScript, Python/FastAPI, React, PostgreSQL, REST API, Docker.
- Has software project development experience.
- Wants to build research capability in **Software Engineering** and **AI-related research**.
- The work is done as a group.

Use this context to judge feasibility when relevant. It is **not** a hard limit on which topics may be considered.

Team size, timeline, hardware, and budget: `TBD`.

---

## 2. Research Competency Framework

Six competency groups to develop:

### 2.1. Research Skills
- Problem identification.
- Paper search and reading.
- Literature review.
- Research gap identification.
- Research objectives, questions, and hypotheses.

### 2.2. Problem Solving & System Design
- Requirements analysis.
- Business/system modeling.
- Software architecture.
- Algorithms and data structures.
- Trade-off analysis and design justification.

### 2.3. Technical Skills
- Programming languages and frameworks.
- Database, API, and integration.
- Git and source control.
- Development environment and deployment.
- Libraries, tools, and platforms.

### 2.4. Experimentation & Evaluation
- Test scenarios.
- Experimental design.
- Dataset and evaluation criteria.
- Performance, accuracy, and reliability.
- Baseline comparison.

### 2.5. Academic Writing
- Introduction and problem statement.
- Literature review.
- Methodology and system design.
- Results and discussion.
- Citations and references.

### 2.6. Project Management & Communication
- Planning and progress management.
- Task breakdown and risk management.
- Research log.
- Presentation and demonstration.
- Thesis defense and technical justification.

### 2.7. Internship vs. Undergraduate Thesis

| | Graduation Project Internship | Undergraduate Thesis |
|---|---|---|
| Orientation | Solving a practical problem | Producing a research contribution |
| Emphasis | Requirements, design, implementation, testing, product | Research gap, methodology, baseline, experimental design, quantitative evaluation |
| Main output | A product that addresses the need | A research contribution supported by evidence |

*Giải thích:* Internship chủ yếu trả lời "hệ thống có giải quyết được vấn đề thực tế không?". Thesis chủ yếu trả lời "đóng góp là gì và bằng chứng nào chứng minh nó?". Hai bên khác nhau về trọng tâm; thesis vẫn có thể cần xây dựng phần mềm.

---

## 3. Topic Discovery Framework

```text
Discovery → Narrowing → Cheap Experiment → Comparison → Selection → Implementation → Evaluation
```

### Principles
- There is no need to find the perfect topic at the start.
- Start from a **field of interest**, not from one specific topic.
- Funnel: survey about **5–10 directions** → narrow to **3–5** → pick **1–2** for experiments.
- Prefer **experimental evidence** over intuition or an attractive topic name.

### Required fields for every idea

| Field | Question to answer |
|---|---|
| **Problem** | What problem is being solved? |
| **Existing Work** | What has already been done? |
| **Research Gap** | What is still missing? |
| **Cheap Experiment** | What small, low-cost test would give evidence? |
| **Kill Criterion** | What result would make us drop the idea? |

### Assessment dimensions
**Problem, Value, Technical Depth, Feasibility, Evaluation.**
Scoring scale and weights: `TBD`.

### Idea card template

```markdown
### Idea: <name>
- Date:
- Status:
- Problem:
- Existing Work:
- Research Gap:
- Cheap Experiment:
- Kill Criterion:
- Assessment (Problem / Value / Technical Depth / Feasibility / Evaluation):
- Evidence:
```

---

## 4. Paper, Baseline, and Benchmark Selection

### Selection criteria
- [ ] Paper from **2025 onwards**, when appropriate for the topic.
- [ ] **Public source code**.
- [ ] A sufficiently clear **benchmark or dataset**.
- [ ] **Reproduction instructions**.
- [ ] Runs within the group's **hardware and time** limits.
- [ ] These can be inspected: **Input, Output, Dependencies, Runtime, Evaluation Metrics**.

### Verification rules
- Compare the paper against the **actual implementation**.
- Do **not** conclude that a baseline is feasible from the abstract, the README, or the mere existence of a repository.
- If a baseline does not run: analyze the cause, then try an alternative or a **partial reproduction** before rejecting the research direction.

### Baseline verification record template

```markdown
### Baseline: <name>
- Date checked / by:
- Paper (title, year, source):
- Source code (URL, commit):
- Benchmark / dataset:
- Input / Output:
- Dependencies:
- Hardware / runtime / cost:
- Evaluation metrics:
- Paper vs. implementation differences:
- Result: Not run | Partial | Reproduced | Failed
- Evidence (logs, output paths):
- Failure analysis / alternative:
```

---

## 5. Thesis Evaluation Framework

A good topic answers all six:

| # | Element | Question |
|---|---|---|
| 1 | **Problem** | Why is this problem worth solving? |
| 2 | **Related Work** | What have previous studies done? |
| 3 | **Research Gap** | What is still missing? |
| 4 | **Solution** | What solution is proposed, and why? |
| 5 | **Evaluation** | How will we show that it is effective? |
| 6 | **Contribution** | What is the actual contribution of the research? |

Key points:
- **Working software alone is not enough** for a good thesis.
- Scientific reasoning and experimental evidence are required.
- A completely new algorithm is **not** mandatory, but the contribution must be **clear and verifiable**.

---

## 6. Research Depth and Technical Contribution

### Sources of research depth
- Evaluation problem.
- Human-in-the-loop.
- Constraint-heavy systems.
- Multi-stage pipeline.
- Data-centric research.
- Method design and optimization.

### Guiding formula

> "Build system **A** to solve problem **B** under constraints **C**, evaluated using **D**."

### What to judge a topic on
Dataset, Metrics, Baseline, Trade-offs, Failure cases, Reproducibility.

Do not add a technology, hardware, or AI just to make a topic look complex. Each must be tied to a **research question**.

---

## 7. Research Directions Discussed

**Reading note:** the directions and benchmark names below were **mentioned** by the user. None has been surveyed or verified in this workspace. The one-line problem descriptions come from the brief; they are not literature-backed problem statements. No paper, system, URL, or result has been recorded for any direction. The **Open questions** entries in these tables (and the **Next Action** column in §9) were drafted by the agent as investigation prompts; the user has not stated or approved them.

### 7.1. Software Engineering

#### A. Repository Understanding

| Field | Content |
|---|---|
| Research problem | Understanding source code and the relationships between files |
| Papers / systems mentioned | `TBD` |
| Baseline / benchmark | `TBD` |
| Source code to check | `TBD` |
| Reproducibility | `Not verified` |
| Potential research gap | `Needs investigation` |
| Open questions | Which task measures "understanding"? Which relationships between files matter, and for what use? |

#### B. Multi-Agent Code Generation

| Field | Content |
|---|---|
| Research problem | Decomposing requirements and building software |
| Papers / systems mentioned | `TBD` |
| Baseline / benchmark | `TBD` |
| Source code to check | `TBD` |
| Reproducibility | `Not verified` |
| Potential research gap | `Needs investigation` |
| Open questions | How is the quality of decomposition and of the built software measured? What single-agent baseline should it be compared with? |

#### C. Agent Coordination

| Field | Content |
|---|---|
| Research problem | Studying the coordination mechanisms between agents |
| Papers / systems mentioned | `TBD` |
| Baseline / benchmark | `TBD` (see §7.3) |
| Source code to check | `TBD` |
| Reproducibility | `Not verified` |
| Potential research gap | `Needs investigation` |
| Open questions | Which coordination mechanisms are in scope? How is the effect of coordination isolated from the effect of the model? |

#### D. Agent-Desktop / Computer-Use Agents

| Field | Content |
|---|---|
| Research problem | `TBD` |
| Papers / systems mentioned | `TBD`. Whether "Agent-Desktop" names a specific system or the general area is `Not verified` |
| Baseline / benchmark | OSWorld (named in connection with this direction) |
| Source code to check | OSWorld implementation; location `TBD` |
| Reproducibility | `Not verified` |
| Potential research gap | `Needs investigation` |
| Open questions | What are the environment, hardware, and model-access requirements? Can a subset be run? |

### 7.2. Multi-Agent Research by Domain

| Field | Software Engineering | Data Analytics | Machine Learning | Other domains |
|---|---|---|---|---|
| Research problem | See §7.1 B and C | `TBD` | `TBD` | `TBD`; domains not yet named |
| Papers / systems mentioned | `TBD` | `TBD` | `TBD` | `TBD` |
| Baseline / benchmark | `TBD` | `TBD` | `TBD` | `TBD` |
| Source code to check | `TBD` | `TBD` | `TBD` | `TBD` |
| Reproducibility | `Not verified` | `Not verified` | `Not verified` | `Not verified` |
| Potential research gap | `Needs investigation` | `Needs investigation` | `Needs investigation` | `Needs investigation` |
| Open questions | Which sub-problem? | Which analytics task? Does it need multiple agents? | Which ML task? Does it need multiple agents? | Which domains are worth surveying? |

### 7.3. Benchmarks and Baselines Named

| Name | Related direction | Benchmark or baseline? | Paper | Source code | Run status |
|---|---|---|---|---|---|
| AsynCodeBench | `Not verified` | `Not verified` | `TBD` | `TBD` | Not run |
| CooperBench | `Not verified` | `Not verified` | `TBD` | `TBD` | Not run |
| OSWorld | Computer-Use Agents | `Not verified` | `TBD` | `TBD` | Not run |

Spelling of these names is as given in the brief and should be confirmed against the original sources.

### 7.4. Hypotheses

None recorded yet.

---

## 8. Current Constraints, Priorities, and Decisions

### Decisions (working rules set by the user)

| ID | Rule |
|---|---|
| D1 | **Feasibility-first:** verify that a baseline can run before committing to a topic. |
| D2 | Prefer papers and implementations that can be reproduced. |
| D3 | Fit student resources and a group timeline. |
| D4 | Require a trustworthy benchmark, dataset, or evaluation method. |
| D5 | Require the potential for a clear contribution. |
| D6 | Do not follow a trend without a sound basis. |
| D7 | Do not measure difficulty by the number of technologies. |
| D8 | Do not confuse building a product with doing scientific research. |

**No research topic has been decided.**

---

## 9. Research Decision Log

### Status values

| Status | Meaning (proposed definitions, to be confirmed) |
|---|---|
| Exploring | Mentioned or being surveyed |
| Shortlisted | Kept after narrowing |
| Baseline Verification | Checking that a baseline can run |
| Reproduced | A baseline was run, with recorded evidence |
| Experimenting | Cheap experiment or research experiment in progress |
| Selected | Explicitly chosen by the user |
| Rejected | Dropped, with a recorded reason |
| On Hold | Paused |

### Log

| Date | Research Direction | Decision / Observation | Evidence | Status | Next Action |
|---|---|---|---|---|---|
| 2026-12-11 | Repository Understanding | Named as a direction | Task brief only | Exploring | Find candidate papers with public code |
| 2026-12-11 | Multi-Agent Code Generation | Named as a direction | Task brief only | Exploring | Find candidate papers, baselines, benchmarks |
| 2026-12-11 | Agent Coordination | Named as a direction | Task brief only | Exploring | Check whether AsynCodeBench or CooperBench applies |
| 2026-12-11 | Agent-Desktop / Computer-Use Agents | Named as a direction; OSWorld associated | Task brief only | Exploring | Check OSWorld source and run requirements |
| 2026-12-11 | Multi-Agent in Data Analytics | Named as a domain | Task brief only | Exploring | Define a concrete problem |
| 2026-12-11 | Multi-Agent in Machine Learning | Named as a domain | Task brief only | Exploring | Define a concrete problem |
| 2026-12-11 | Multi-Agent in other domains | Mentioned without specific domains | Task brief only | Exploring | Decide whether to name domains or drop |

"Multi-Agent in Software Engineering" is covered by the Multi-Agent Code Generation and Agent Coordination rows.

---

## 10. Open Questions and Next Steps

### Research questions still open
1. Which baseline can actually run under real conditions?
2. Which paper has a trustworthy implementation?
3. Which benchmark fits the research question?
4. Which research gap can be tested?
5. Which cheap experiment can be done in 1–2 weeks?
6. What conditions mean the group should continue, narrow, or reject a direction?

### Missing information about the project
- Team size and role split.
- Internship and thesis deadlines.
- Available hardware (CPU/RAM/GPU, OS).
- Budget for paid model APIs or cloud compute.
- Supervisor, faculty requirements, and grading criteria.
- Whether the Internship and the Thesis should share one topic.
- Which directions the group is most interested in.

### Proposed next steps, in priority order
*Proposed by the agent that wrote this document; not yet approved by the user.*

1. **Fill in the project constraints** listed above. Feasibility cannot be judged without them.
2. **Verify the three named benchmarks** (AsynCodeBench, CooperBench, OSWorld): original paper, source code, license, run requirements, cost, metrics.
3. **Survey each direction lightly:** a few candidate papers (2025 onwards where appropriate) with public code, recorded with sources.
4. **Fill one idea card (§3) per surviving idea**, including a Kill Criterion written *before* experimenting.
5. **Narrow to 3–5 directions**, with the user deciding.
6. **Run a minimal baseline verification** (§4) for 1–2 directions.
7. **Run a 1–2 week cheap experiment**, then compare the evidence.
8. **User selects the topic.** No agent should make this choice.

### Continue / narrow / reject
Thresholds are `TBD` and should be set per idea. The one agreed rule: a baseline failing to run is not enough to reject a direction until the cause has been analyzed and an alternative or partial reproduction has been tried (§4).
