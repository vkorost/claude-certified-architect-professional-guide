# Coverage Map

**Summary**: *Every skill on the published blueprint, and the chapter that owns it. Use this
to find the chapter behind a weakness rather than reading in order. The domain weights are
the blueprint's own, and they are worth looking at before deciding where to spend an
evening. The right-hand column says plainly where this book is thin, because a coverage map
that only reports its wins is not a coverage map.*

## Which blueprint this maps

Anthropic publishes the CCAR-P exam guide, and it has been revised once.

| | Version 1.0 | Version 1.1 |
|---|---|---|
| Effective | July 2026 | **7 December 2026** |
| Items | 63 | **70**, of which 60 are scored and 10 unscored and unidentified |
| Item format | Multiple-choice and multiple-response | **Scenario-based** multiple-choice |
| Blueprint | 38 objectives, written as verb phrases | **39 named skills**, each with a description |
| Document control | Initial publication | *Revised objectives, descriptions, and sample items* |

**This map is built against version 1.1.** The chapters were written against version 1.0 and
are being revised against 1.1; until that work lands, the Coverage column below is the
honest statement of where the two disagree. If you are sitting the exam on or after
7 December 2026, version 1.1 is your blueprint.

The reweighting is the part that should change your reading order:

| Domain | v1.0 | v1.1 | Change |
|---|---|---|---|
| 1 Solution Design and Architecture | 17% | **18%** | +1 |
| 2 Claude Models, Prompting, and Context Engineering | 13% | **13%** | — |
| 3 Integration | 19% | **21%** | +2 |
| 4 Evaluation, Testing, and Optimization | 16% | **17%** | +1 |
| 5 Governance, Safety, and Risk Management | 14% | **16%** | +2 |
| 6 Stakeholder Communication and Lifecycle Management | 14% | **7%** | **−7** |
| 7 Developer Productivity and Operational Enablement | 7% | **8%** | +1 |

Domain 6 lost exactly half its weight and dropped from five objectives to three. If you
rationed your time against the version 1.0 map, you over-invested in the lightest domain on
the exam. Integration is now more than a fifth of it.

**Reading the Coverage column.** *Covered* means a chapter argues the decision the skill
names. *Partial* means the chapter covers the decision but not everything version 1.1 names
inside it, and the gap is stated. *Gap* means version 1.1 asks for something this book does
not yet address.

## Domain 1: Solution Design and Architecture (18% of the exam)

| Skill | Owned by | Coverage |
|---|---|---|
| **Task Delegation Between Claude and Humans** — which parts of a process go to Claude, stay with humans, or are collaborative, justified against reversibility, stakes, and accountability | Chapter 1, *What You Are Actually Being Asked to Decide* | Covered |
| **End-to-End Architecture Evaluation** — whether a proposed input/processing/output/feedback architecture meets stated scalability, maintainability, and access-control requirements, and which component fails first | Chapter 1, *What You Are Actually Being Asked to Decide* | Covered |
| **Architectural Pattern Selection** — workflow, agentic, augmented-LLM, and Skills-based patterns under reuse, governance, and risk constraints, and the delegation boundary each establishes | Chapter 4, *Augmented Call, Workflow, Agent* | Covered |
| **Orchestrator and Subagent Decomposition** — evaluating a decomposition against observability and error-recovery requirements, and where task boundaries, control flow, or result synthesis fail | Chapter 5, *When a Second Agent Is a Liability* | Covered |
| **Value-Based Architectural Decisions** — the option that maximizes measurable outcome under a cost or SLA ceiling, against the stated business value pillars | Chapter 3, *Sizing, Scoping, and the Feasibility Verdict* | Covered |
| **Deployment Surface and Agent Runtime Selection** — Anthropic API, Bedrock, Vertex AI, or Foundry, *and* a runtime (Messages API loop, self-hosted Agent SDK, headless Claude Code, Claude Managed Agents) under residency, compliance, and operational-ownership constraints | Chapter 10, *Entry Points, Routes, and the Integration Layer* | **Partial** — the four deployment surfaces are compared, but as an integration concern rather than a Domain 1 architecture decision, and the agent-runtime half, Managed Agents in particular, is not covered |

## Domain 2: Claude Models, Prompting, and Context Engineering (13% of the exam)

| Skill | Owned by | Coverage |
|---|---|---|
| **Model Tier Selection** — the tier that satisfies every binding latency, cost, and quality constraint, and why each rejected alternative fails | Chapter 7, *Model, Context Window, Context Strategy* | Covered |
| **System Prompt Diagnosis and Revision** — finding the underspecification behind degraded output and constraining scope, format, and behavior without over-constraining | Chapter 8, *Prompts as Architecture* | Covered |
| **Prompting Technique Selection** — zero-shot, few-shot, prompted reasoning versus native thinking, structured output, matched to an observed failure pattern | Chapter 4, *Augmented Call, Workflow, Agent* | Covered |
| **Context Composition and Token Economics** — composition and caching against a token budget and call volume, and where consumption falls without losing task-relevant information | Chapter 7, *Model, Context Window, Context Strategy* | Covered |
| **Cache Breakpoints and Reusable Packaging** — breakpoints and modular or Skill-based packaging so stable content precedes dynamic content | Chapter 8, *Prompts as Architecture* | Covered |
| **Reasoning Effort and Context Lifecycle** — allocating reasoning effort and choosing among context editing, the memory tool, and compaction to sustain a long-running agent workload | Chapter 7, *Model, Context Window, Context Strategy* | **Partial** — context editing and compaction are covered; the memory tool is not, and the three are not presented as one decision alongside reasoning effort |

## Domain 3: Integration (21% of the exam)

| Skill | Owned by | Coverage |
|---|---|---|
| **Least-Privilege Tool Configuration** — which tool connections to remove, scope down, or replace with a context-efficient access pattern | Chapter 10, *Entry Points, Routes, and the Integration Layer* | Covered |
| **Authentication and Authorization Posture** — credential exposure and privilege escalation risks in an integration design, and the mitigation for each | Chapter 10, *Entry Points, Routes, and the Integration Layer* | Covered |
| **Relieving the Binding Performance Constraint** — which configuration change relieves the dominant accuracy or latency constraint at least cost to the other | Chapter 11, *The Numbers Before You Build* | Covered |
| **Instrumentation and Monitoring Gaps** — the instrumentation gap behind an undetected failure in a scaled agentic architecture | Chapter 12, *Observability at Scale* | Covered |
| **Retrieval Architecture Selection** — pre-built RAG pipeline, agentic search with tools, or full-corpus context, by corpus, query pattern, and limits, plus the contextual-retrieval and fallback configuration when indexing is chosen | Chapter 9, *Chunking, Indexing, and the Query You Did Not Anticipate* | **Partial** — chunking, indexing, and retrieval strategy are covered in depth, and agentic search appears in Chapter 4; full-corpus context as a third option and contextual retrieval by name are not covered |
| **Connection Mechanism Selection** — MCP, direct API/CLI, and agent-to-agent handoff against latency, security, and statefulness constraints | Chapter 10, *Entry Points, Routes, and the Integration Layer* | Covered |
| **Progressive Discovery vs. Monolithic Context Loading** — which strategy's context economics fit the workload | Chapter 7, *Model, Context Window, Context Strategy* | Covered |
| **Production Reliability Controls** — the control that addresses a failure pattern in error traces or throughput data: rate-limit handling, retry and backoff, idempotency for side-effecting tools, or fallback routing, without introducing duplicate effects | — | **Gap** — new in version 1.1. Rate limits and backoff are mentioned in passing; idempotency for side-effecting tools, fallback routing, and the diagnosis that selects between them are not covered |

## Domain 4: Evaluation, Testing, and Optimization (17% of the exam)

| Skill | Owned by | Coverage |
|---|---|---|
| **Evaluation Coverage Gaps** — which metric dimension or grading target was missing when a failure reached production | Chapter 13, *Evals as Acceptance Criteria* | Covered |
| **Deriving Evaluations from Business Processes** — which part of a process is a valid evaluation for the decision it must support, and the test-methodology mix that covers the deployed distribution | Chapter 13, *Evals as Acceptance Criteria* | Covered |
| **LLM-as-Judge Design and Bias** — correcting a judge or rubric whose results disagree with human review, by identifying the responsible bias: position, verbosity, self-preference, or judge drift | Chapter 13, *Evals as Acceptance Criteria* | **Partial** — model-based grading and the unaudited judge are covered as an anti-pattern; the four named biases and the correction each one calls for are not |
| **Experimental Design for Configuration Comparison** — a design that yields an interpretable comparison within a sample and cost budget, including the trials per case needed to separate the configuration effect from run-to-run variance | Chapter 14, *A/B, Shadow, and Not Overclaiming* | **Partial** — experimental discipline, bundled arms, and stopping rules are covered; trials-per-case against run-to-run variance is not |
| **Root-Cause Isolation from Logs and Traces** — isolating prompt failure, retrieval failure, hallucination, tool or subagent error, and model mismatch, and the corrective action | Chapter 14, *A/B, Shadow, and Not Overclaiming* | Covered |
| **Cost and Latency Optimization** — where spend or latency concentrates, including cache hit rates, and the optimization that reduces it without breaching the quality floor | Chapter 11, *The Numbers Before You Build* | Covered |
| **Model Version Migration** — migration readiness from a deprecation timeline and regression results, and whether to pin, re-tune prompts, re-baseline evaluations, or defer | Chapter 7, *Model, Context Window, Context Strategy* | **Partial** — deprecation and partner-set schedules are covered; the four-way migration response against a timeline is not |

## Domain 5: Governance, Safety, and Risk Management (16% of the exam)

| Skill | Owned by | Coverage |
|---|---|---|
| **Guardrail Placement** — the control that closes a described misuse path without degrading a legitimate use case | Chapter 15, *The Safety Stack, and Where the Guardrails Sit* | Covered |
| **Prompt Injection Surface and Controls** — preventing untrusted content from being treated as instruction when context includes retrieved documents, tool results, MCP server responses, or third-party Skills | Chapter 15, *The Safety Stack, and Where the Guardrails Sit* | **Partial** — the principle is covered; the injection surface is not enumerated across all four channels version 1.1 names, and third-party Skills as a channel is absent |
| **Risk Assessment and Ranking** — ranking attack surface, failure modes, token and quota exhaustion, and dependency and supply-chain risk by exposure | Chapter 15, *The Safety Stack, and Where the Guardrails Sit* | Covered |
| **Human-in-the-Loop Checkpoints** — where gates must sit in a workflow containing irreversible or high-stakes actions, pausing execution without stalling acceptable-risk paths | Chapter 16, *Human Review by Stakes, Not by Volume* | Covered |
| **Architectural Controls for Compliance Obligations** — residency and deployment surface, retention and zero-data-retention configuration, PII detection and redaction, audit logging, and tenant isolation, selected to evidence a stated obligation | Chapter 17, *Proving It to Someone Who Was Not There* | **Partial** — residency, retention, zero data retention, redaction, and audit logging are covered; tenant isolation is not. Note that version 1.1 no longer names GDPR, HIPAA, or FedRAMP, and asks instead which control evidences the obligation |
| **Bias Source Identification and Mitigation** — distinguishing data bias from prompt-framing and evaluation-design bias when outputs differ across groups, and matching the mitigation to the source | Chapter 17, *Proving It to Someone Who Was Not There* | Covered |

## Domain 6: Stakeholder Communication and Lifecycle Management (7% of the exam)

Three skills now, down from five, and half the weight. The chapters behind them are good
and there are more of them than this domain can justify. Read them once; do not ration a
second evening to them.

| Skill | Owned by | Coverage |
|---|---|---|
| **Unsupportable Commitments in Requirements and SLAs** — the commitment in discovery notes or a draft SLA the architecture cannot meet, and the clarification or architectural change that resolves it | Chapter 19, *Feedback Loops and What You Owe When One Breaks* | Covered, with Chapter 2 on eliciting the commitment and Chapter 3 on the feasibility verdict that rejects it |
| **Architecture Decision Records** — the stakeholder constraint a draft ADR fails to address, and the revision that makes the trade-off and residual risk explicit without overstating certainty about model behavior | Chapter 20, *Documentation That Survives Your Absence* | Covered, with Chapter 18 on defending the decision in the room |
| **Operational Handoff Completeness** — the missing assumption, dependency, or runbook element that would block the receiving team, and the documentation that closes it | Chapter 20, *Documentation That Survives Your Absence* | Covered |

## Domain 7: Developer Productivity and Operational Enablement (8% of the exam)

| Skill | Owned by | Coverage |
|---|---|---|
| **Packaging and Distributing Claude Code Workflows** — plugin contents (skills, hooks, subagents, commands, MCP configuration), marketplace and managed settings, and which controls are enforced centrally so the workflow stays safe unattended | Chapter 21, *Team Enablement and the Debugging Loop* | Covered |
| **Agent SDK and Claude Code Configuration** — permission modes, hooks, subagent definitions, and headless or CI operation within stated safety and automation guardrails | Chapter 21, *Team Enablement and the Debugging Loop* | Covered |
| **Accountability for AI-Generated Code** — the control that preserves human ownership of AI-generated code | Chapter 21, *Team Enablement and the Debugging Loop* | Covered |

## Where the Weight Is

Reading order follows the decisions rather than the blueprint, so the weights are spread
across the book rather than concentrated. If you are rationing time, these are the numbers
that should drive it.

| Domain | Weight | Chapters covering it |
|---|---|---|
| 3 Integration | **21**% | 6, 7, 9, 10, 11, 12 |
| 1 Solution Design and Architecture | **18**% | 1, 3, 4, 5, 10 |
| 4 Evaluation, Testing, and Optimization | **17**% | 7, 11, 12, 13, 14 |
| 5 Governance, Safety, and Risk Management | **16**% | 15, 16, 17 |
| 2 Claude Models, Prompting, and Context Engineering | **13**% | 4, 7, 8 |
| 7 Developer Productivity and Operational Enablement | **8**% | 21 |
| 6 Stakeholder Communication and Lifecycle Management | **7**% | 2, 3, 18, 19, 20 |

Total skills: **39**. Thirty are covered, eight are partial, and one is a gap.

## What This Book Does Not Yet Cover

Version 1.1 asks for nine things this book either does not address or addresses less fully
than the blueprint now requires. They are listed here rather than left for you to discover
in the exam.

| Missing | Named under | Where to read instead |
|---|---|---|
| Claude Managed Agents, and agent-runtime selection against a self-hosted Agent SDK or headless Claude Code | D1, Deployment Surface and Agent Runtime Selection | Anthropic's platform documentation on Managed Agents and the Agent SDK |
| The memory tool, and the context-lifecycle trio as one decision | D2, Reasoning Effort and Context Lifecycle | Chapter 7 covers context editing and compaction; the memory tool needs the platform docs |
| Full-corpus context as a retrieval option, and contextual retrieval by name | D3, Retrieval Architecture Selection | Chapter 9 for everything else in that skill |
| Idempotency for side-effecting tools, fallback routing, and selecting a reliability control from a failure pattern | D3, Production Reliability Controls | Nothing in this book. The one outright gap |
| The four judge biases — position, verbosity, self-preference, judge drift | D4, LLM-as-Judge Design and Bias | Chapter 13 for judge design, which is most of the skill |
| Trials per case against run-to-run variance | D4, Experimental Design for Configuration Comparison | Chapter 14 for the rest |
| The pin / re-tune / re-baseline / defer response to a deprecation timeline | D4, Model Version Migration | Chapters 7 and 10 for deprecation itself |
| Third-party Skills as an injection channel | D5, Prompt Injection Surface and Controls | Chapter 15 for the principle and the other channels |
| Tenant isolation | D5, Architectural Controls for Compliance Obligations | Chapter 17 for the other five controls |

Eight of the nine sit inside a skill the book otherwise covers, so the reading is a top-up
rather than a replacement. The ninth, Production Reliability Controls, is new to the
blueprint and new to this book.
