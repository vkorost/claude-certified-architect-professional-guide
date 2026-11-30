# Glossary

**Summary**: *Two kinds of entry. The names this book coins for recurring shapes, which exist so you can recognize a pattern in a scenario you have not seen. And the platform terms whose precise definitions decide items, where being approximately right is the same as being wrong. Chapter references point at where each one is argued.*

## Names This Book Coins

**Chunk by corpus, index by query** (ch. 9). Two decisions that get made as one. Where you cut the material follows the structure of the material; how you match against it follows the questions people actually ask.

The **50-session winner** (ch. 14). A variant declared better on a sample too small to separate it from noise. The defect is not the sample size, it is that the stopping rule was chosen after somebody had seen the data.

The **delegation boundary** (ch. 1). The line separating work handed to the model from work kept under deterministic or human control. Drawing it is the design, not a step within it.

The **evidence artifact** (ch. 17). A record of one single interaction, holding everything that went into it, proof nobody edited it afterwards, and a lifespan matching what a regulator requires. The only thing that answers what happened on a specific transaction.

The **failure taxonomy** (ch. 12). The list of distinct ways a system can be wrong, each needing its own detection. Its defining feature here is that almost every entry reads as success to conventional monitoring.

The **feasibility verdict** (ch. 3). A written answer to whether this can be built inside the stated constraints, issued before the build starts. Comes in three flavors and only two ever get issued.

The **load-bearing control** (ch. 11). The one input that, when changed, actually moves the number you care about. Everything else is a knob you can turn all day.

**Retrieval applied to live state** (ch. 6). Pointing an index at data that changes faster than the index is rebuilt. Produces the worst available output: a confident, well-sourced, stale answer.

**Review by stakes** (ch. 16). Setting each gate according to what a mistake there would cost, judged on whether the outcome can be undone and how far it spreads. The alternative to reviewing by volume, which is unaffordable, or by convenience, which is unsafe.

The **signal that reaches a person** (ch. 19). The only part of a feedback loop that counts. Everything upstream is plumbing, and plumbing loses things quietly.

The **three readers** (ch. 20). The implementer, who needs what to build; the operator, who needs how to run and diagnose it; the reviewer, who needs why it was decided this way. Most documents serve one.

The **uncatchable failure** (ch. 5). A subagent returning a confident, well-formed, wrong result that the orchestrator has no independent means of doubting.

The **uninformed approval** (ch. 18). A yes from somebody who could not have said no, because nothing they were shown would have told them to. Looks exactly like success and transfers no accountability.

The **undocumented assumption** (ch. 2). A constraint that binds the design, was true before the project started, and has never been said aloud because nobody asked a question that would have surfaced it.

The **unencoded policy** (ch. 15). A rule that exists in intent, in prose or in a system prompt, but nowhere in machinery. Holds exactly as long as the model chooses to comply.

The **underspecification gap** (ch. 8). The distance between what you told the model and what you actually require. A contradiction in a prompt is that gap made visible; most of it is not visible at all.

The **verification checklist** (ch. 21). The short run of observations that pins down the faulty layer before anybody touches a setting. Exists because a change made before diagnosis destroys attribution.

The **working-memory cliff** (ch. 7). The point where adding context stops helping and starts costing you recall of what is already there. Silent, and not uniform across the window.

## Platform and Blueprint Terms

**Activity Feed** (ch. 17). The Compliance API's event stream. At-least-once, so deduplicate on activity id, and it offers no completeness signal.

**Adaptive thinking** (ch. 7). Reasoning with no fixed token budget, steered by effort. Requesting it on an extended-thinking-only model returns a 400.

**Adversarial test** (ch. 13). A test anchored to deliberate attack: the system exercised by somebody trying to break it, rather than by somebody checking it works.

**Agent** (ch. 4). The pattern that picks each next step by looking at what the last one returned. Not "more capable" or "more autonomous".

**Agent runtime** (ch. 10). The thing that carries the agent loop: takes a model response, runs the tool it asked for, appends the result and repeats, managing context while that happens. Two independent questions pick one, who supplies the harness and who supplies the deployment, which is why there are four options rather than a spectrum.

**AI Fluency, the 4Ds** (ch. 1). **Delegation**, deciding what the model does at all; **Description**, telling it what you want; **Discernment**, judging what came back; **Diligence**, owning what you ship. Three named parts each, twelve in total.

**Approval rate parity** (ch. 17). Whether each group gets a yes at a similar rate. Silent on **who was refused in error**, which is **error rate parity**, a separate measurement.

**Architecture decision record (ADR)** (ch. 20). One decision to a record, carrying the **context** that made it necessary, the **decision**, the **alternatives considered**, the **consequences** accepted, and the **date and authors**.

**Augmented call** (ch. 4). A single model call given tools, retrieval, or both.

**Bare mode** (ch. 21). A non-interactive run that skips auto-discovery of hooks, skills, commands, subagents, plugins, servers and memory files. Without it, an untrusted repository's hooks and servers run with no prompt.

**Batch processing** (ch. 3, 11, 13). Asynchronous request handling at 50% of standard pricing, mostly finishing inside an hour. Order is not guaranteed; match on your own custom identifier.

**Best-of-N verification** (ch. 14). Running the same prompt repeatedly and comparing outputs, treating inconsistency as a hallucination signal. A detector, not a constraint.

**Cache breakpoint** (ch. 8). Where a cache write happens. A read walks backward from it across at most 20 positions, and a breakpoint on a block that changes every request finds nothing.

**Cache diagnostics** (ch. 8, 12). Comparison against a previous response id reporting the first point of divergence. Only the earliest is reported, so later ones hide behind it.

**Compaction** (ch. 7). Automatic summarization of older context near the window limit. Drops all content blocks before the compaction block, triggers at a default of 150,000 input tokens, and custom instructions replace the default prompt entirely.

**Constrained decoding** (ch. 8, 13). The mechanism behind structured outputs. Does not guarantee the capitalization of enum and const values, and breaks on a refusal or on hitting max_tokens.

**Context awareness** (ch. 7). Injection of the total token budget into every system prompt plus a remaining-capacity update after each tool call. Present on some models and absent on others, unrelated to capability.

**Context editing** (ch. 7). Selective clearing of conversation history. Removes rather than summarizes, and clearing tool results invalidates cached prefixes.

**Context rot** (ch. 1, 7). Anthropic's name for accuracy and recall degrading as the token count grows.

**Context window** (ch. 7). Working memory rather than storage. Everything counts toward it, including tool definitions and cached prefixes.

**Contextual retrieval** (ch. 9). Prepending a short piece of chunk-specific explanatory context, usually 50 to 100 tokens, to each chunk before it is embedded and before the keyword index is built, so a chunk keeps the document that gave it meaning. The largest single reported step of the three; a reranker in front of contextless chunks skips it.

**Discernment observation** (ch. 1). A statement about the **output**, the **reasoning that produced it**, or the **system's behavior**. A caveat about **sample size or study duration** is not one.

**Effort** (ch. 7). Soft guidance on how much of the output allowance goes to thinking, with levels max, xhigh, high, medium and low, where high is the default. Controls how much the model thinks, not how much it says.

**Error rate parity** (ch. 17). Whether each group suffers **wrong decisions** at a similar rate. The measurement an approval-rate study leaves unmade.

**Fast mode** (ch. 11). Up to 2.5x higher output tokens per second on Opus 5 and Opus 4.8 at premium pricing. Same weights, quicker inference configuration, no capability change.

**Files API** (ch. 6). Create-once, use-many: upload a file once and reference it by identifier rather than re-sending it.

**Full-corpus context** (ch. 9). Putting the whole body of material in the request and letting the model read it, instead of retrieving from it. Documented as the right answer under about 200,000 tokens, roughly 500 pages. It removes every chunking and embedding defect at once, because selection never happens.

**Functional requirement** (ch. 2). A statement of what the system does, expressed in the subject matter of the job. Move it to a system doing different work and it stops making sense.

**Handoff package** (ch. 20). The fixed set of artifacts that transfers a system to another team: architecture overview, decision records, component contracts, an evaluation framework with its reference set, runbooks, an on-call playbook, and known limitations.

**HIPAA readiness** (ch. 17). Requires a countersigned BAA and the arrangement enabled. Enforces feature restrictions automatically with a 400, is bound to the exact BAA version, and is permanent once enabled.

**Hooks** (ch. 21). Shell commands run at fixed lifecycle points, giving deterministic control so an action always happens rather than depending on the model choosing it.

**Idempotency** (ch. 10). The property that performing an operation twice leaves the system in the same state as performing it once. Structural rather than optional, because retrying is on by default and no model-layer control can supply it: a side-effecting tool without it can fire more than once from a single logical call.

**inference_geo** (ch. 17). The request parameter controlling where inference runs, `global` or `us`. Distinct from workspace geography, which is fixed at creation.

**Integration test** (ch. 13). A test anchored to the seam between components, where each side works alone and the contract between them may not.

**Judge drift** (ch. 13). An automated judge whose agreement with human labels held when it was installed and was never remeasured, so its scores keep arriving in the same format while meaning something different. Answered by re-measuring on a schedule, and by reading a fall in agreement as an instrument fault rather than a quality change.

**Managed Agents** (ch. 10). The runtime in which Anthropic supplies the agent harness and, by default, hosts the sandbox the agent's tools run in. Sessions are stateful and their transcripts persist until deleted, and it is documented as not eligible for zero data retention except when self-hosted, nor under HIPAA, which is what disqualifies it before convenience is weighed.

**Managed settings** (ch. 21). The highest layer of the settings precedence stack. Array settings merge, so developers can extend managed lists but not remove from them.

**MCP** (ch. 10). An open protocol connecting model applications to external data and tools over JSON-RPC 2.0, between hosts, clients and servers. The host controls permissions and consent; servers cannot read the whole conversation or see into other servers.

**Memory files** (ch. 21). Loaded at the start of every conversation and treated as context, not as enforced configuration.

**Memory tool** (ch. 7). File operations Claude requests and your application executes against storage you control, with the files persisting between sessions. The third context-lifecycle instrument, and the only one that crosses a session boundary. Not **memory files** (ch. 21), which are Claude Code's own context files.

**Minimum necessary** (ch. 17). The HIPAA rule that only the protected information a purpose requires may be used or disclosed. **Role-based access control implements it**.

**Model ID** (ch. 14). A pinned version whose underlying model stays constant for that ID's lifetime. A dateless ID is not an evergreen pointer; updates ship under a new ID.

**Non-functional requirement** (ch. 2). A bound on how a behavior is delivered, measured in units the subject matter never supplies: latency, availability, cost per transaction, jurisdiction. It reads correctly when moved to an unrelated system, which is the test.

**Permission mode** (ch. 15, 16). Which actions run without asking. Manual runs reads only, acceptEdits adds file edits and common filesystem commands, auto runs everything with background checks, dontAsk runs only pre-approved tools, bypassPermissions runs everything. Deny rules survive all of them.

**Permission policy** (ch. 10). Which server-executed tool calls run, pause or are refused in a managed session: always_allow, always_ask, or auto, where the server decides. Documented as not a human checkpoint under auto, because an allowed call runs before anyone sees it. Not **permission mode** (ch. 15, 16), which is Claude Code's own setting.

**Plan mode** (ch. 16). Research and proposal with edits blocked until the plan is approved. The reviewer can edit the plan before approving it.

**Position bias** (ch. 13). An automated judge preferring a candidate because of where it sat in the comparison. Removed structurally, by randomizing the order per case or scoring both orders and averaging, never by instructing the judge to ignore position.

**Programmatic tool calling** (ch. 4). Model-written code that calls your tools from inside a code execution container, replacing a round trip per invocation.

**Prompt caching** (ch. 8, 11). Reuse of an identical prefix. Prefixes build tools, then system, then messages, so editing tool definitions invalidates everything. Reads cost 0.1x base input; a 5-minute write costs 1.25x and a 1-hour write 2x.

**Ramp limit** (ch. 10). A cap on how fast an organization's token usage on a model may grow, separate from the per-minute ceilings. Produces a rate limit error while the minute's totals are legal, and is answered by stepping load up gradually rather than by waiting for a reset.

**Refusal** (ch. 11, 13, 15). Returned as a successful HTTP 200, not an error. Carries a policy category that may legitimately be null, and the context must be reset before continuing or refusals repeat.

**Regression test** (ch. 13). A test anchored to behavior that already worked, pinned so a later change cannot quietly remove it. Names the reason a test exists, not the scope it covers, so a regression suite may be built from unit tests, integration tests or both.

**Run-to-run variance** (ch. 14). The spread in results when nothing has changed and the same input is submitted again. Mostly a property of the harness rather than the model. Resolution against it grows with the square root of cases times repetitions, so a difference smaller than the spread is not a result.

**Runbook** (ch. 12). The operator's response document: named alerts, triage steps in order, escalation path, rollback procedure, and pointers to the dashboards and logs. Holds the response, never the decision to fire.

**Self-preference** (ch. 13). An automated judge favoring output that resembles its own. Answered by not making the model under test its own judge: a separate context window at minimum, a different family or a small panel where the call is close.

**Session budget** (ch. 10). A hard ceiling on a managed session's list cost, set at creation in whole US cents. Enforced between model requests, so the request that crosses it finishes and the final cost can land a fraction past the cap, and it cannot be added to a session created without one.

**SIEM** (ch. 15, ch. 17). Security information and event management: the system an organization forwards logs and security events to for correlation, alerting and after-the-fact review. Useful as a record and as an audit destination, including for compliance queries themselves. It observes rather than intervenes, so forwarding to one never satisfies a requirement that something must not happen.

**Skills** (ch. 8, 21). Versioned packages of instructions, scripts and resources. The body loads only when used. A new version is a complete snapshot, not a delta.

**Smoke test** (ch. 13). A test anchored to the critical path end to end, run fast, answering only whether the build is worth testing further.

**Stop reason** (ch. 11, 12). The field saying why generation ended, with distinct values for a natural finish, the output limit, a stop sequence, a tool call, a pause, a refusal, and an exceeded context window. Not an error field.

**Structured outputs** (ch. 8, 16). Schema-constrained responses so downstream code receives parseable output. See constrained decoding for what it does not guarantee.

**Subagent** (ch. 5, 21). A delegated worker with its own prompt, tools and model. Worth defining only for work that recurs and needs non-default handling.

**Task budget** (ch. 5, 7). A token allowance for a whole agentic loop, shown as a countdown. A soft hint the model may exceed; the enforced ceiling remains the request's max_tokens.

**Tenancy** (ch. 9, ch. 17). The boundary inside which a customer's content is held. A constraint that content must not be stored outside it rules out any design creating a durable copy elsewhere, an external index included, independently of that design's other merits.

**Tenant isolation** (ch. 17). The control that evidences that one tenant's material cannot reach another's, by separating what a credential can address rather than by filtering what a component returns. A separate workspace per trust boundary, and on Google Cloud a separate project, because a worker's role spans every workspace in one. Distinct from **tenancy** (ch. 9, ch. 17), which is the boundary itself.

**Token passthrough** (ch. 10). Forwarding a received token to a downstream service. Explicitly forbidden: it circumvents audience controls, misattributes identity in logs, and turns the server into an exfiltration proxy.

**Tool search tool** (ch. 9). Searching a large tool catalog at request time and loading only what a task needs, by regular expression, by natural language against BM25, or by a custom embedding search.

**Unit test** (ch. 13). A test anchored to one component in isolation, with everything it depends on stubbed.

**Verbosity bias** (ch. 13). An automated judge preferring the longer answer. Its tell is that the preferred outputs are reliably longer across cases with nothing else in common. Answered by a rubric stating that length earns nothing on its own, and by scoring against a named list rather than against bulk.

**Webhooks** (ch. 19). Event delivery to endpoints subscribed at the moment of emission. Three attempts, then dropped rather than queued with no signal of loss, and no replay for events emitted while an endpoint was disabled.

**Workflow** (ch. 4). A fixed sequence of separately inspectable calls, chosen when the path through the work is settled before any request arrives.

**Workspace** (ch. 10). Separation of projects, environments or teams inside one organization, with keys, members and resource limits assignable per workspace and central billing.

**Zero data retention** (ch. 17). Prompts and responses not stored at rest after the response returns. Does not block ineligible features; using one steps outside the arrangement for that data, silently.
