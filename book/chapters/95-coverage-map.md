# Coverage Map

**Summary**: *Every skill on the published blueprint, and the chapter that owns it. Use this
to find the chapter behind a weakness rather than reading in order. The domain weights are
the blueprint's own, and they are worth looking at before deciding where to spend an
evening. The right-hand column says plainly where this book is thin, because a coverage map
that only reports its wins is not a coverage map.*

## Which blueprint this maps

Anthropic publishes the CCAR-P exam guide, and it has been revised twice. **Identify a guide by
its effective date, never by its version number**, because two different documents are both
labeled Version 1.1 and only one of them carries the current blueprint. The one effective
November 2026 is the earlier blueprint with an administrative revision; the December guide's
own document control does not mention it.

| | July 2026 | November 2026 | **7 December 2026** |
|---|---|---|---|
| Version printed | 1.0 | 1.1 | **1.1** |
| Items | 63 | 63 | **70**, of which 60 are scored and 10 unscored and unidentified |
| Item format | Multiple-choice and multiple-response | Unchanged | **Scenario-based** multiple-choice |
| Blueprint | 38 objectives, written as verb phrases | Unchanged | **39 named skills**, each with a description |
| Document control | Initial publication | *Registration, identification, and support updates* | *Revised objectives, descriptions, and sample items* |

**This map is built against the guide effective 7 December 2026, and so are the chapters.**
They were written against the July guide and revised on 30 November 2026: the nine skills the
earlier text did not reach are now written, and the Coverage column below records the result
rather than a plan. If you are sitting the exam on or after 7 December 2026, the guide
effective that day is your blueprint.

The reweighting is the part that should change your reading order:

| Domain | v1.0 | v1.1 | Change |
|---|---|---|---|
| 1 Solution Design and Architecture | 17% | **18%** | +1 |
| 2 Claude Models, Prompting, and Context Engineering | 13% | **13%** | no change |
| 3 Integration | 19% | **21%** | +2 |
| 4 Evaluation, Testing, and Optimization | 16% | **17%** | +1 |
| 5 Governance, Safety, and Risk Management | 14% | **16%** | +2 |
| 6 Stakeholder Communication and Lifecycle Management | 14% | **7%** | **−7** |
| 7 Developer Productivity and Operational Enablement | 7% | **8%** | +1 |

Domain 6 lost exactly half its weight and dropped from five objectives to three. If you
rationed your time against the version 1.0 map, you over-invested in the lightest domain on
the exam. Integration is now more than a fifth of it.

**Reading the Coverage column.** *Covered* means a chapter argues the decision the skill
names. Where the revision of 30 November 2026 added the material, the column says so and
names the section, so you can tell what is newly written from what the book always carried.

## Domain 1: Solution Design and Architecture (18% of the exam)

| Skill | Owned by | Coverage |
|---|---|---|
| **Task Delegation Between Claude and Humans**, which parts of a process go to Claude, stay with humans, or are collaborative, justified against reversibility, stakes, and accountability | Chapter 1, *What You Are Actually Being Asked to Decide* | Covered |
| **End-to-End Architecture Evaluation**, whether a proposed input/processing/output/feedback architecture meets stated scalability, maintainability, and access-control requirements, and which component fails first | Chapter 1, *What You Are Actually Being Asked to Decide* | Covered |
| **Architectural Pattern Selection**, workflow, agentic, augmented-LLM, and Skills-based patterns under reuse, governance, and risk constraints, and the delegation boundary each establishes | Chapter 4, *Augmented Call, Workflow, Agent* | Covered |
| **Orchestrator and Subagent Decomposition**, evaluating a decomposition against observability and error-recovery requirements, and where task boundaries, control flow, or result synthesis fail | Chapter 5, *When a Second Agent Is a Liability* | Covered |
| **Value-Based Architectural Decisions**, the option that maximizes measurable outcome under a cost or SLA ceiling, against the stated business value pillars | Chapter 3, *Sizing, Scoping, and the Feasibility Verdict* | Covered |
| **Deployment Surface and Agent Runtime Selection**, Anthropic API, Bedrock, Vertex AI, or Foundry, *and* a runtime (Messages API loop, self-hosted Agent SDK, headless Claude Code, Claude Managed Agents) under residency, compliance, and operational-ownership constraints | Chapter 10, *Entry Points, Routes, and the Integration Layer* | Covered: the four surfaces were already compared; *Who Supplies the Harness Is a Separate Question from Who Hosts It* adds the runtime half, including Managed Agents and the three constraints that disqualify it, and *An Automatic Permission Decision Is Not a Human Checkpoint* adds the permission policies (added 2026-11-30) |

## Domain 2: Claude Models, Prompting, and Context Engineering (13% of the exam)

| Skill | Owned by | Coverage |
|---|---|---|
| **Model Tier Selection**, the tier that satisfies every binding latency, cost, and quality constraint, and why each rejected alternative fails | Chapter 7, *Model, Context Window, Context Strategy* | Covered |
| **System Prompt Diagnosis and Revision**, finding the underspecification behind degraded output and constraining scope, format, and behavior without over-constraining | Chapter 8, *Prompts as Architecture* | Covered |
| **Prompting Technique Selection**, zero-shot, few-shot, prompted reasoning versus native thinking, structured output, matched to an observed failure pattern | Chapter 4, *Augmented Call, Workflow, Agent* | Covered |
| **Context Composition and Token Economics**, composition and caching against a token budget and call volume, and where consumption falls without losing task-relevant information | Chapter 7, *Model, Context Window, Context Strategy* | Covered |
| **Cache Breakpoints and Reusable Packaging**, breakpoints and modular or Skill-based packaging so stable content precedes dynamic content | Chapter 8, *Prompts as Architecture* | Covered |
| **Reasoning Effort and Context Lifecycle**, allocating reasoning effort and choosing among context editing, the memory tool, and compaction to sustain a long-running agent workload | Chapter 7, *Model, Context Window, Context Strategy* | Covered: *The Third Instrument Writes Outside the Window Altogether* adds the memory tool and presents the three as one decision, turning on what must outlive the session; the effort section now carries the per-model defaults (added 2026-11-30) |

## Domain 3: Integration (21% of the exam)

| Skill | Owned by | Coverage |
|---|---|---|
| **Least-Privilege Tool Configuration**, which tool connections to remove, scope down, or replace with a context-efficient access pattern | Chapter 10, *Entry Points, Routes, and the Integration Layer* | Covered |
| **Authentication and Authorization Posture**, credential exposure and privilege escalation risks in an integration design, and the mitigation for each | Chapter 10, *Entry Points, Routes, and the Integration Layer* | Covered |
| **Relieving the Binding Performance Constraint**, which configuration change relieves the dominant accuracy or latency constraint at least cost to the other | Chapter 11, *The Numbers Before You Build* | Covered |
| **Instrumentation and Monitoring Gaps**, the instrumentation gap behind an undetected failure in a scaled agentic architecture | Chapter 12, *Observability at Scale* | Covered |
| **Retrieval Architecture Selection**, pre-built RAG pipeline, agentic search with tools, or full-corpus context, by corpus, query pattern, and limits, plus the contextual-retrieval and fallback configuration when indexing is chosen | Chapter 9, *Chunking, Indexing, and the Query You Did Not Anticipate* | Covered, with Chapter 6 on matching a retrieval strategy to query shape and retrieving against live state, and Chapter 4 on agentic search: *The First Question Is Whether to Index at All* adds full-corpus context with its documented threshold, and *Contextual Retrieval Repairs the Chunk That Lost Its Document* adds contextual retrieval with its reported figures and retrieval depth (added 2026-11-30) |
| **Connection Mechanism Selection**, MCP, direct API/CLI, and agent-to-agent handoff against latency, security, and statefulness constraints | Chapter 10, *Entry Points, Routes, and the Integration Layer* | Covered |
| **Progressive Discovery vs. Monolithic Context Loading**, which strategy's context economics fit the workload | Chapter 7, *Model, Context Window, Context Strategy* | Covered |
| **Production Reliability Controls**, the control that addresses a failure pattern in error traces or throughput data: rate-limit handling, retry and backoff, idempotency for side-effecting tools, or fallback routing, without introducing duplicate effects | Chapter 10, *Entry Points, Routes, and the Integration Layer* | Covered: *The Retry Is Already On, So Side Effects Must Be Idempotent* was written for this skill: the default retry behavior, idempotency, ramp limits, the 429 that must not be retried, and a table matching each failure pattern to its control (added 2026-11-30) |

## Domain 4: Evaluation, Testing, and Optimization (17% of the exam)

| Skill | Owned by | Coverage |
|---|---|---|
| **Evaluation Coverage Gaps**, which metric dimension or grading target was missing when a failure reached production | Chapter 13, *Evals as Acceptance Criteria* | Covered |
| **Deriving Evaluations from Business Processes**, which part of a process is a valid evaluation for the decision it must support, and the test-methodology mix that covers the deployed distribution | Chapter 13, *Evals as Acceptance Criteria* | Covered |
| **LLM-as-Judge Design and Bias**, correcting a judge or rubric whose results disagree with human review, by identifying the responsible bias: position, verbosity, self-preference, or judge drift | Chapter 13, *Evals as Acceptance Criteria* | Covered: *Four Named Biases, and the Correction Each One Takes* adds position, verbosity, self-preference and drift, each with its correction and a diagnostic keyed to the structure of the setup (added 2026-11-30) |
| **Experimental Design for Configuration Comparison**, a design that yields an interpretable comparison within a sample and cost budget, including the trials per case needed to separate the configuration effect from run-to-run variance | Chapter 14, *A/B, Shadow, and Not Overclaiming* | Covered: *Repeating a Case Is How You Separate the Change from the Noise* adds run-to-run variance, the square-root relationship between resolution and cases times repetitions, and the worked magnitudes (added 2026-11-30) |
| **Root-Cause Isolation from Logs and Traces**, isolating prompt failure, retrieval failure, hallucination, tool or subagent error, and model mismatch, and the corrective action | Chapter 14, *A/B, Shadow, and Not Overclaiming* | Covered |
| **Cost and Latency Optimization**, where spend or latency concentrates, including cache hit rates, and the optimization that reduces it without breaching the quality floor | Chapter 11, *The Numbers Before You Build* | Covered |
| **Model Version Migration**, migration readiness from a deprecation timeline and regression results, and whether to pin, re-tune prompts, re-baseline evaluations, or defer | Chapter 7, *Model, Context Window, Context Strategy* | Covered: *A Deprecation Timeline Is a Four-State Lifecycle, Not a Date* adds the four lifecycle states, the 60-day notice, and the migrate / re-tune / re-baseline / defer choice keyed to regression evidence (added 2026-11-30) |

## Domain 5: Governance, Safety, and Risk Management (16% of the exam)

| Skill | Owned by | Coverage |
|---|---|---|
| **Guardrail Placement**, the control that closes a described misuse path without degrading a legitimate use case | Chapter 15, *The Safety Stack, and Where the Guardrails Sit* | Covered |
| **Prompt Injection Surface and Controls**, preventing untrusted content from being treated as instruction when context includes retrieved documents, tool results, MCP server responses, or third-party Skills | Chapter 15, *The Safety Stack, and Where the Guardrails Sit* | Covered: *A Skill's Description Is Loaded Before Anything Triggers It* adds third-party Skills as a channel, turning on the documented fact that a Skill's description sits in the system prompt before anything triggers it (added 2026-11-30) |
| **Risk Assessment and Ranking**, ranking attack surface, failure modes, token and quota exhaustion, and dependency and supply-chain risk by exposure | Chapter 15, *The Safety Stack, and Where the Guardrails Sit* | Covered |
| **Human-in-the-Loop Checkpoints**, where gates must sit in a workflow containing irreversible or high-stakes actions, pausing execution without stalling acceptable-risk paths | Chapter 16, *Human Review by Stakes, Not by Volume* | Covered |
| **Architectural Controls for Compliance Obligations**, residency and deployment surface, retention and zero-data-retention configuration, PII detection and redaction, audit logging, and tenant isolation, selected to evidence a stated obligation | Chapter 17, *Proving It to Someone Who Was Not There* | Covered: *Tenant Isolation Is Evidenced by Separation, Not by Filtering* adds the missing control, including the documented trap that a separate workspace does not separate cloud permissions (added 2026-11-30). Note that the December guide no longer names GDPR, HIPAA, or FedRAMP, and asks instead which control evidences the obligation |
| **Bias Source Identification and Mitigation**, distinguishing data bias from prompt-framing and evaluation-design bias when outputs differ across groups, and matching the mitigation to the source | Chapter 17, *Proving It to Someone Who Was Not There* | Covered |

## Domain 6: Stakeholder Communication and Lifecycle Management (7% of the exam)

Three skills now, down from five, and half the weight. The chapters behind them are good
and there are more of them than this domain can justify. Read them once; do not ration a
second evening to them.

| Skill | Owned by | Coverage |
|---|---|---|
| **Unsupportable Commitments in Requirements and SLAs**, the commitment in discovery notes or a draft SLA the architecture cannot meet, and the clarification or architectural change that resolves it | Chapter 19, *Feedback Loops and What You Owe When One Breaks* | Covered, with Chapter 2 on eliciting the commitment and Chapter 3 on the feasibility verdict that rejects it |
| **Architecture Decision Records**, the stakeholder constraint a draft ADR fails to address, and the revision that makes the trade-off and residual risk explicit without overstating certainty about model behavior | Chapter 20, *Documentation That Survives Your Absence* | Covered, with Chapter 18 on defending the decision in the room |
| **Operational Handoff Completeness**, the missing assumption, dependency, or runbook element that would block the receiving team, and the documentation that closes it | Chapter 20, *Documentation That Survives Your Absence* | Covered |

## Domain 7: Developer Productivity and Operational Enablement (8% of the exam)

| Skill | Owned by | Coverage |
|---|---|---|
| **Packaging and Distributing Claude Code Workflows**, plugin contents (skills, hooks, subagents, commands, MCP configuration), marketplace and managed settings, and which controls are enforced centrally so the workflow stays safe unattended | Chapter 21, *Team Enablement and the Debugging Loop* | Covered |
| **Agent SDK and Claude Code Configuration**, permission modes, hooks, subagent definitions, and headless or CI operation within stated safety and automation guardrails | Chapter 21, *Team Enablement and the Debugging Loop* | Covered |
| **Accountability for AI-Generated Code**, the control that preserves human ownership of AI-generated code | Chapter 21, *Team Enablement and the Debugging Loop* | Covered |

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

Total skills: **39**, and all thirty-nine are covered. Nine of them were reached by the
revision of 30 November 2026, which added about 13,000 words across chapters 7, 9, 10, 13,
14, 15 and 17 and left the chapter numbering untouched, so every earlier reference still
resolves.

## What the Revision of 30 November 2026 Added

Version 1.1 asked for nine things the earlier text either did not address or addressed less
fully than the blueprint now requires. All nine are written. They are listed here rather than
left for you to find, because a reader who studied the first edition should know exactly what
is new and where it sits.

| What was added | Named under | Where it is |
|---|---|---|
| Agent-runtime selection, Managed Agents, and the constraints that disqualify the managed runtime | D1, Deployment Surface and Agent Runtime Selection | Chapter 10, *Who Supplies the Harness Is a Separate Question from Who Hosts It* |
| Permission policies, and why an automatic decision is not a human gate | D1, Deployment Surface and Agent Runtime Selection | Chapter 10, *An Automatic Permission Decision Is Not a Human Checkpoint* |
| The memory tool, and the three context-lifecycle instruments as one decision | D2, Reasoning Effort and Context Lifecycle | Chapter 7, *The Third Instrument Writes Outside the Window Altogether* |
| Full-corpus context, with the documented threshold under which no pipeline is right | D3, Retrieval Architecture Selection | Chapter 9, *The First Question Is Whether to Index at All* |
| Contextual retrieval, its reported figures, and the retrieval depth it implies | D3, Retrieval Architecture Selection | Chapter 9, *Contextual Retrieval Repairs the Chunk That Lost Its Document* |
| Production reliability controls: the default retry, idempotency, ramp limits, and the 429 that must not be retried | D3, Production Reliability Controls | Chapter 10, *The Retry Is Already On, So Side Effects Must Be Idempotent* |
| The four judge biases, and the correction each one takes | D4, LLM-as-Judge Design and Bias | Chapter 13, *Four Named Biases, and the Correction Each One Takes* |
| Run-to-run variance, and trials per case against it | D4, Experimental Design for Configuration Comparison | Chapter 14, *Repeating a Case Is How You Separate the Change from the Noise* |
| The four-state model lifecycle, and the response chosen from regression evidence | D4, Model Version Migration | Chapter 7, *A Deprecation Timeline Is a Four-State Lifecycle, Not a Date* |
| Third-party Skills as an injection channel | D5, Prompt Injection Surface and Controls | Chapter 15, *A Skill's Description Is Loaded Before Anything Triggers It* |
| Tenant isolation, and why a separate workspace does not separate cloud permissions | D5, Architectural Controls for Compliance Obligations | Chapter 17, *Tenant Isolation Is Evidenced by Separation, Not by Filtering* |

Eleven sections for nine skills, because two of them split: the Domain 1 runtime skill carries
both a selection decision and a permission mechanism, and the Domain 3 retrieval skill carries
both the decision not to index and the technique for when you must.

Sources for the new material were consulted on 30 November 2026 and are dated as such in the
endnotes. The rest of the book's citations keep their August 2026 access dates, which is the
honest record of when each claim was checked rather than a claim that nothing has moved since.
One figure did move and was corrected in passing: Chapter 7 previously recorded `high` as the
effort default without qualification, and the parameter now documents per-model defaults, with
Claude Opus 5.5 and Claude Haiku 5.5 defaulting to `medium`.
