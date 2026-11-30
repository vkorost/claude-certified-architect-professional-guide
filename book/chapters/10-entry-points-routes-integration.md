# Chapter 10: Entry Points, Routes, and the Integration Layer

**Summary**: *This chapter carries more exam weight than anything else in the book, and the questions in it are separable. Which capabilities an agent should hold and when their definitions load. Where authorization is actually enforced, as opposed to where it appears to be. Which integration mechanism fits, given who owns the system and whether a live call is needed at run time. Which runtime carries the agent loop, which is decided by obligations rather than by convenience. And which reliability control answers a given production failure, starting from the fact that retrying is already switched on. Each has a precise answer, and in each case the wrong answers are competent-sounding measures applied one layer too late.*

## Capability Bloat Is a Loading Problem, Not a Count Problem

Two questions get confused constantly, and separating them settles several items at once.

Should this tool exist at all? A tool stays because you can point at real use of it, either by some named piece of work, or a handoff that happens on a schedule. A **plausible imagined use is not a reason to keep a tool**. "Somebody might need to query that" is a hypothesis, not a workload, and it costs context on every request forever.

When should its definition enter the context? This is a different question with a different fix, and it is the one people miss. Definitions can be deferred so they are not sent to the model up front, and loaded when a task needs them.<sup>[1]</sup> That change **drops what you pay per request** without **taking a single capability away**. Nothing is removed. The agent can still do everything it could before.

So when a scenario complains about context cost from a large tool catalog, ask whether the option you are looking at changes *how many tools exist* or *when their definitions arrive*. The second one is usually the answer, because it is the only one that does not amputate capability to save tokens.

There is a third, separate symptom that needs a third answer. When the model picks the **wrong** tool, the fix is neither of the above: it is reducing the **number of near-identical options** the model is asked to **choose between** on any one request. Adding context does not help. Adding per-call work does not help. Swapping in a stronger model does not help, because the catalog is unchanged and the ambiguity is in the catalog.

## Two Changes Fix Tool Ambiguity, and Three Make It Worse

When tools are being confused with each other, the cause is worth naming precisely: **two entries really do overlap in the job they perform**, rather than being described too briefly.

That distinction determines which fixes work. Two changes, and only two, reach the ambiguity itself:

Make each surviving boundary explicit. Say what each tool is for and, where two are close, what separates them. Clear, specific descriptions are documented as improving selection accuracy across large tool sets.<sup>[1]</sup>

Delete the overlaps outright. If two tools genuinely do the same job, one of them is a distractor you are paying for on every request.

Three tempting alternatives make things worse or leave them unchanged. Adding another tool to handle the confusing case adds a candidate. Post-processing the wrong choice masks the symptom while the selection stays wrong. And replacing typed tool definitions with prose instructions trades a checkable schema for something nothing can validate.

## Where the Context Cost Actually Comes From

One diagnostic rule saves you from a family of plausible wrong answers.

**Context cost** comes from what the **session assembles into the request payload** before the **first turn**. Tool definitions, system prompt, loaded files, injected instructions: things that become part of what is sent.

Everything else named in these scenarios is either presentation-layer or imagined. How a client displays results does not reach the payload. Hidden standing state that the model supposedly carries between sessions does not exist and therefore occupies nothing. If it does **not get converted into request content, it costs no context**, however plausible the mechanism sounds.

## Authorization Belongs Outside the Model

Now the most important idea in this chapter, and the one that decides the most items.

The question is always this: which layer here is the one that **genuinely settles what a request is able to hand back**?

Here is the defective design that keeps appearing in different costumes. The retrieval path can reach everyone's records. The system prompt tells the model to answer only about the current user's account. It works when you test it.

It is broken, and the reason is not that the instruction is weak. The reason is that **one lapse in following instructions** stops being a **bad answer** and becomes **other people's records leaving the building**. The blast radius of a prompt failure is set by what the layer underneath permits, and here the layer underneath permits everything.

So the correct design has a grant **sized to match the job the agent was given**, and **enforced somewhere the model cannot reach**. That formulation excludes two failure modes at once, which is why it keeps being the right answer:

Over-grants that lean on model restraint. The permission exists, and the only thing stopping its use is instruction.

Under-grants that break the stated function. Locked down past the point where the agent can do its job, which gets reversed under pressure and usually reversed too far.

The **named anti-pattern is the prompt as an access control**. It is seductive because it works in every demo.

## Place the Control Where Identity Is Known and Content Can Still Be Withheld

The placement rule follows from the same idea and is worth memorizing as a sentence.

Put the control at the **first moment you know who is asking** and can **still decline to hand anything** over.

Everything later is scrubbing data that has already crossed the trust boundary. Filtering after retrieval means the records were fetched, existed in memory, and probably passed through a log. Redacting in the response means the sensitive value was assembled into a payload first.

Two specific placements are findings rather than designs, and a scenario may ask you to identify both:

A secret placed inside the prompt. It has crossed into a context you do not control, and it will appear in logs, in traces, and possibly in output.

An entitlement checked after retrieval. The data was already read on behalf of somebody who may not have been allowed to read it.

Both share the shape: a control positioned after the material moved. Controls that keep the boundary intact are not findings, however unglamorous they look.

## Three Layers, So One Mistake Is Never Enough

For agents that can change things, the documented shape of a safe configuration clamps down in three separate places at once, on the identity, on what is exposed, and on what needs a human:

| Layer | What it constrains | What it prevents alone |
|---|---|---|
| The credential | What the agent's identity is permitted to do in the target system | Anything outside the grant, regardless of what the agent tries |
| The tool surface | Which operations are exposed to the model at all | Calls that were never available to be made |
| The approval gate | Which actions require a human before they commit | Unreviewed state changes |

The point of all three is not redundancy for its own sake. It is that getting any **one of them wrong** should **never be sufficient** to let an **unreviewed write reach production**. One layer misconfigured is a near miss. One layer total is an outage waiting for a bad afternoon.

The connector documentation supports this directly: individual tools can be enabled and disabled with allowlist and denylist patterns, and the recommendation is explicit that **write or destructive tools** should be **denied** when building a **read-only assistant**, or when you want a **human confirmation step before state changes**.<sup>[1]</sup>

## Choosing the Integration Mechanism

Three mechanisms, and one question that separates the first two.

At the moment this capability runs, does it have to **reach out and talk to another system**?

If yes, it is MCP-shaped. If what you are packaging is know-how, a procedure somebody follows, and nothing has to be fetched while it runs, that is **Skill-shaped**. Nearly every distractor in this area either points at MCP or names something both mechanisms satisfy equally, which makes the live-call question the only one that discriminates.

When a scenario asks which factors actually bear on the choice, only two describe the **integration rather than the people building** it:

**Whether more than one client will use** it.

**Whether the exchange carries state between calls or does not**.

Everything else on those lists describes the implementing team, their skills, their preferences, their timeline, or names a requirement every candidate already meets. A **fact about the team is not a property of the integration**.

Then the combination that has exactly one answer: when **ownership is spread out**, **capabilities keep changing**, and **several applications consume them**, the only arrangement that survives is **one integration built and maintained by whoever owns the system**, which everybody else simply **calls**. Point-to-point integrations fail that test on all three counts, because twelve consuming teams cannot absorb changes to twelve systems they do not own.

**Agent-to-agent** has its own discriminating property, and it is a trust-boundary one. The correct arrangement keeps **every organization's agent** as the **only thing that ever touches that organization's systems**, so what travels between them is negotiation and nothing else. Not tools. Not data. An arrangement where one side publishes its internal tools to the other, or where a third party is trusted with both sides' systems, has moved the boundary rather than crossed it carefully.

## MCP: What the Protocol Guarantees, and What It Does Not

The Model Context Protocol is an open protocol connecting language model applications to external data and tools, using JSON-RPC 2.0 messages between hosts that initiate connections, clients inside those hosts, and servers that provide context and capabilities. Servers offer resources, prompts and tools, and the specification compares its role to how the Language Server Protocol standardized language support across editors.<sup>[2]</sup>

The architecture carries a security property worth knowing exactly, because scenarios are built on it. The **host** controls **connection permissions**, enforces **security policies and consent requirements**, and handles **user authorization decisions**. And as a stated design principle, servers should **not be able to read the whole conversation** or **see into other servers**, with **full conversation history staying with the host**.<sup>[3]</sup>

Two operational facts, both of which change designs:

The **connector is not covered by zero-data-retention arrangements**. Data exchanged with servers, including tool definitions and execution results, is retained under the standard retention policy.<sup>[1]</sup> If a scenario has a zero-retention requirement, that is a hard constraint on this route.

**Tunnels reach servers inside a private network over an outbound-only connection**, which removes the need to open inbound firewall ports, expose services publicly, or allowlist address ranges at the origin.<sup>[4]</sup> When a scenario frames the choice as "expose it or allowlist us", that is a false pair.

And the governance fact, which is a live risk in any organization: by default, **any user running Claude Code can connect any MCP server** they choose. Anthropic reviews connectors against its listing criteria before adding them to its directory but does **not security-audit or manage any MCP server**. Administrators can restrict this across a documented range: disabling servers entirely, deploying a fixed managed set users cannot add to, publishing an approved catalog, or leaving users unrestricted.<sup>[5]</sup>

## Tokens, Scopes, and the One Explicitly Forbidden Pattern

Authorization in the specification is optional for implementations, but where it applies the rules are strict.<sup>[6]</sup> HTTP-transport implementations should conform to it, while implementations using standard input and output should take credentials from the environment instead. And the audience rule: servers must **validate that access tokens were issued specifically for them**, must only **accept tokens valid for their own resources**, and must **not accept or transit any others**.

That last clause is the foundation for the one pattern the security guidance names as explicitly forbidden.<sup>[7]</sup>

Token passthrough is forbidden. Its documented consequences are worth carrying as three separate harms, because a scenario may test any of them:

- Controls that depend on token audience are circumvented, since the token is being used somewhere it was not issued for.
- Downstream logs show requests appearing to come from a different identity, which destroys attribution exactly when you need it.
- The server becomes a proxy for exfiltration wherever claims are not validated.

The same document covers the confused deputy problem, and a scope minimization section whose failure modes are worth naming. Broad up-front scopes expand the blast radius, make revocation disruptive to all workflows at once, and cause consent abandonment, where users stop reading requests they cannot evaluate. It also names scope inflation blindness, where an absence of metrics quietly normalizes over-broad requests.

The recommended mitigation is specific: a **minimal initial scope set, targeted incremental elevation, and logged elevation events**. Note that all three are required. Minimal scopes with no elevation path break the function; elevation without logging removes the evidence.

## Where Claude Runs Changes the Contract

Deployment route is an integration decision with documented, testable differences.

| Route | Documented differences that matter |
|---|---|
| **Amazon Bedrock** | Runs on AWS-managed infrastructure with **zero operator access**, with Anthropic personnel having no access to the inference infrastructure. Model identifiers carry a provider prefix. **Current computer and browser tool sets are not available**, though earlier beta versions remain.<sup>[8]</sup> |
| **Google Cloud** | The model is named in the **endpoint URL** rather than in the **request body**, and a **version field goes in the body rather than in a header**. **Deprecation and retirement terms are set by the partner** and can differ from the Claude API schedule.<sup>[9]</sup> |
| **Microsoft Foundry** | **Two hosting options chosen at deployment configuration time**, one on Azure infrastructure and one on Anthropic infrastructure, differing in which models and deployment types are available. Billed through the Azure Marketplace, and a **deployment name cannot be changed after creation**.<sup>[10]</sup> |

Two of those rows are the kind of detail that decides an item. A **partner-operated platform sets its own lifecycle schedule**, so a migration plan built on the Claude API's retirement dates does not transfer. And a **deployment name that cannot be changed after creation** is an irreversible decision hiding inside a configuration screen.

Finally, the identity mechanics.<sup>[11]</sup> Three authentication methods are documented: API keys, Workload Identity Federation for workloads that already hold a platform-issued identity, and App Attest for iOS and macOS applications distributed to end users. Keys can carry preset or custom expirations, and the guidance is blunt about what that buys: **expiration limits the lifetime of a leaked credential** and is **not a substitute for secret hygiene**.

Workspaces separate projects, environments or teams inside one organization while keeping billing and administration central, with API keys, members and resource limits assignable per workspace and members able to hold different roles in each.<sup>[12]</sup> When a scenario needs environment separation without organizational separation, that is the mechanism.

## Who Supplies the Harness Is a Separate Question from Who Hosts It

The route decides the contract. A second decision sits beside it and gets confused with it: which **agent runtime** carries the loop. By runtime, mean the thing that takes a model response, runs the tool it asked for, appends the result and goes round again, together with whatever manages the context while that repeats.

Two independent questions separate the options, and because they are independent there are four answers rather than a spectrum. Who supplies the **harness**, meaning the loop and the context management? And who supplies the **deployment**, meaning the machine the loop and its tools actually run on?

| Runtime | Harness | Deployment | What you write |
|---|---|---|---|
| **Messages API loop** | You | You | The loop itself, turn by turn |
| **Agent SDK, or Claude Code run headless** | The SDK, with built-in tools | You | A prompt and some options |
| **Claude Managed Agents** | Anthropic | Anthropic | An agent configuration |
| **Managed Agents, self-hosted sandbox** | Anthropic | You | A worker that serves the sandbox |

**Claude Managed Agents** is a managed harness: Anthropic runs the agent loop, and an **environment** decides where sessions run, either an Anthropic-managed cloud sandbox or a self-hosted sandbox on your own infrastructure.<sup>[13]</sup> An agent is created once and referenced by identifier across sessions; agents are versioned, and a session either pins a version or takes the latest.<sup>[14]</sup>

Now the part that decides items, because it has nothing to do with how much code each option saves.

**Three documented constraints can disqualify the managed runtime outright**, and a scenario that states any of them has answered the question before you weigh convenience:

Availability. Managed Agents is documented on the Claude API, Claude Platform on AWS, and Claude Models on Google Cloud under Anthropic management.<sup>[13]</sup> A design already committed to a partner-operated platform therefore builds its agent on the Messages API, because the managed runtime is not there to choose.

Retention. Sessions are **stateful resources whose transcripts persist until you delete them**, with conversation history, sandbox state and outputs held server-side.<sup>[13]</sup> Managed Agents is documented as **not eligible for zero data retention, except for self-hosted Managed Agents**, and **not eligible under HIPAA**, across all of its sub-features.<sup>[13]</sup> So a zero-retention requirement does not merely complicate the managed runtime, it forces either the self-hosted sandbox or the Messages API.

Cost ceiling. A session can carry a **budget**, a hard ceiling on its list cost, with the amount given as a whole number of US cents.<sup>[14]</sup> Two details in that mechanism are the kind that an option list gets built from: the cap is **enforced between model requests**, so the request that crosses it finishes and the final cost can land a fraction past the ceiling; and a budget **cannot be added later to a session created without one**.<sup>[14]</sup>

The **named anti-pattern is the runtime chosen on how much code it saves**. It is seductive because that is the only axis the options advertise, and it is the one axis no compliance obligation cares about.

## An Automatic Permission Decision Is Not a Human Checkpoint

One mechanism inside the managed runtime deserves separating out, because it looks exactly like the human review of Chapter 16 and is not it.

Server-executed tools carry a **permission policy**, with three documented values.<sup>[15]</sup> Under `always_allow` the call runs with no confirmation. Under `always_ask` the session pauses for approval. Under `auto` the server evaluates each call and then runs it, denies it, or pauses.<sup>[15]</sup>

The defaults are worth holding, because they are asymmetric: the prebuilt agent toolset defaults to `always_allow`, declared MCP toolsets default to `always_ask`, and **no toolset uses `auto` by default**.<sup>[15]</sup> Custom tools run in your own application, so the policy mechanism does not reach them at all.<sup>[15]</sup>

And then the documented warning, which is the whole reason this section exists:

> `auto` is not a human checkpoint. If the server determines that a call is safe, the call runs before anyone sees it, and its effects might not be reversible.<sup>[15]</sup>

Read that against the rule from Chapter 16 about gating irreversible actions and the trap assembles itself. An option offering `auto` for a workflow containing an irreversible action is offering a **classifier where a gate was required**, and it will be described in the words of a safety measure. The test is the one this chapter keeps returning to: if the evaluation got it wrong, what has already happened?

## The Retry Is Already On, So Side Effects Must Be Idempotent

A production integration fails in ways the design review never discussed, and the controls that address them are specific rather than general diligence. Start with the fact that reorders everything else.

**Retrying is on by default.** The SDKs retry a failed request **up to two times, three attempts in all**, configurable and disabled by setting the limit to zero.<sup>[16]</sup> What gets retried is documented: if the response carries an `x-should-retry` header the SDK follows it, and otherwise it retries connection errors, timeouts, and the statuses **408, 409, 429, and 500 and above**.<sup>[16]</sup> How long it waits is documented too: the `retry-after` header if present, and otherwise **exponential backoff from 0.5 to 8 seconds**.<sup>[16]</sup>

Now put a tool with a side effect behind that. A tool that issues a refund, sends a message, creates a ticket or moves money can be invoked **more than once from a single logical call**, and the duplicate was not issued by your code. It was issued by a library default nobody in the review chose.

That is what makes **idempotency**, the property that performing an operation twice leaves the system in the same state as performing it once, a structural requirement rather than an optimization. The control is a key the caller supplies and the receiving system recognizes, so a replay is identified as the same operation instead of a second one. **Nothing in the model layer can supply this**, which is why it belongs with the authorization rules earlier in this chapter rather than with prompt design.

Four controls cover the documented failure patterns, and the exam-shaped question is which pattern points to which control.

| What the traces or throughput show | The control | Why the obvious alternative fails |
|---|---|---|
| Duplicate downstream effects, one per failed-then-succeeded call | **Idempotency keys** on side-effecting tools | Reducing retries lowers the rate and leaves the defect; the operation is still replayable |
| 429s clustered in bursts while the minute's total sits under the limit | **Spreading requests**, and reading the limit headers | Retrying immediately: limits are enforced over shorter intervals than a minute, so a burst re-collides |
| 429s rising as traffic grows, under the per-minute ceilings | **Ramp handling**: step the increase up gradually | Treating it as a quota problem; a documented ramp limit caps how fast usage may grow |
| 5xx and overload responses on a dependency that is otherwise healthy | **Bounded retry with backoff**, then **fallback routing** | Unbounded retry, which converts a dependency's bad minute into your own outage |

Three documented details sharpen the second and third rows. Limits are enforced by a token-bucket scheme and over intervals shorter than the stated window, so **a rate of 60 requests per minute may be enforced as one request per second** and a short burst can exceed it.<sup>[17]</sup> A separate **ramp limit** caps how fast an organization's token usage on a model may grow, reports itself as `ramp_limit_exceeded`, and is answered by increasing load gradually and spreading requests evenly rather than by waiting for a quota reset.<sup>[17]</sup> And the limit state is readable rather than guessable: `anthropic-ratelimit-` headers report each limiter's limit, remaining allowance and reset time, with `retry-after` giving the seconds to wait.<sup>[17]</sup>

Finally, the exception that catches a careless answer. **Not every 429 should be retried.** A spend-cap 429 carries no `retry-after`, and retrying it, including the SDK's automatic retries, **fails until access resumes**.<sup>[17]</sup> An answer that handles rate limiting with a single catch-and-retry treats a budget exhaustion as congestion and spends the rest of the window failing.

The **named anti-pattern is the retry that makes the incident worse**: unbounded, immediate, and in front of an operation that is not safe to repeat.

## How Wrong Answers Are Built on Integration and Access Questions
- A **control placed after the boundary**. The option filters, redacts or checks entitlement once the data has already been fetched or the secret already embedded. The test: at the moment this control runs, has the **sensitive material already moved**?
- **Instruction standing in for enforcement**. The option narrows behavior with a prompt while the underlying permission stays broad. The test: if the model **ignored this instruction entirely**, what could the **request return**?
- **Capability removed to save context**. The option deletes tools rather than deferring their definitions. The test: does this reduce what the **agent** can do, or only what is **loaded up front**?
- A **property of the team offered as a property of the integration**. The test: would this fact **still be true if a different team built** it?
- **One layer where three are needed**. The test: is there a **single misconfiguration** here that permits an **unreviewed write**?
- A **runtime chosen on effort saved**. The option recommends a harness because it is less code, in a scenario that stated a retention, platform or compliance obligation. The test: does the **obligation permit** this runtime at all?
- An **automatic evaluation offered as a human gate**. The option satisfies a requirement for oversight with a server-side permission decision. The test: if the evaluation **ran and allowed it**, who saw the action **before** it took effect?
- A **retry placed in front of an unrepeatable operation**. The option adds resilience without asking whether the call is safe to issue twice. The test: if this ran **three times**, how many times did the **side effect land**?

| When the scenario says | The answer is usually | The trap is usually |
|---|---|---|
| A large tool catalog is consuming context | Defer definitions so they load when a task needs them | Deleting tools, which removes capability to save tokens |
| A tool might be useful someday | Remove it; only real use, by named work or a recurring handoff, earns a place | Keeping it against an imagined use |
| The model chooses the wrong tool | Cut how many near-identical options it faces per request | More context, more per-call work, or a stronger model |
| Tools overlap, two answers wanted | Make each remaining boundary explicit and delete genuine duplicates | Adding a tool for the confusing case, post-processing the choice, or replacing schemas with prose |
| Something is blamed for context cost | Only what the session assembles into the payload before the first turn | Presentation-layer behavior or imagined standing state |
| A prompt restricts what the model may disclose, while retrieval can reach everything | Enforce the restriction below the model, outside its control | Strengthening the instruction |
| Access must be limited | A grant sized to the job the agent was given, enforced beyond the model's reach | Over-granting and relying on restraint, or under-granting until the function breaks |
| You must choose where a control sits | The first moment you know the caller and can still refuse to hand anything over | Post-retrieval filtering or response redaction |
| An agent can write to production | Clamp the identity's permissions, the exposed operations, and the human approval step | Relying on any single one of the three |
| The capability must reach another system while it runs | MCP | A Skill, which carries know-how and fetches nothing |
| The capability is know-how that fetches nothing at run time | A Skill | MCP, which is more machinery than the job needs |
| Which factors bear on the integration choice | How many clients will call it, and whether state carries between calls | Team skills, timelines, preferences, or requirements every option meets |
| Ownership spread out, capabilities changing, many consumers | One integration built by the system's owners and called by all | Point-to-point integrations maintained by consumers |
| Two organizations' agents must cooperate | Each side's agent alone touches that side's systems; only negotiation travels | Publishing internal tools outward, or trusting a third party with both sides |
| Zero data retention is required | The connector route does not qualify | Assuming retention policy follows the rest of the account |
| A private-network server must be reachable | An outbound-only tunnel | Opening inbound ports or allowlisting address ranges |
| A token is forwarded to a downstream service | Forbidden; validate audience and issue your own | Passing it through because it works |
| Broad scopes are requested up front | Minimal initial scope, targeted elevation, logged elevation events | Requesting everything once to avoid interruptions later |
| Deployment is on a partner platform | Check the partner's own lifecycle schedule | Assuming Claude API retirement dates apply |
| Environments must be separated inside one organization | Workspaces, with per-workspace keys, members and limits | A separate organization, or shared keys with naming conventions |
| An agent is wanted and the scenario names zero data retention or HIPAA | Not the managed runtime: a self-hosted sandbox or the Messages API loop | Managed Agents, on the strength of how much it saves you writing |
| An agent is wanted on a partner-operated platform | The Messages API loop; the managed runtime is not offered there | Assuming runtime availability follows model availability |
| A session's spend must be capped | A session budget, set at creation, in whole cents | Adding one later, which is not possible, or expecting the cap to be exact |
| Irreversible actions need oversight in a managed session | `always_ask`, which pauses for a person | `auto`, which decides and runs before anyone sees it |
| Duplicate refunds, messages or tickets appear after a transient failure | Idempotency keys on every side-effecting tool | Reducing the retry count, which lowers the rate and keeps the defect |
| 429s arrive in bursts while the minute's total is under the limit | Spread the requests; limits bind over shorter intervals than a minute | Immediate retry, which re-collides with the same bucket |
| 429s grow as traffic grows, under the per-minute ceilings | Step the increase up gradually; this is a ramp limit, not a quota | Waiting for a reset, which never comes for a growth cap |
| A 429 keeps failing however long you wait | A spend cap: retrying cannot clear it until access resumes | Treating every 429 as congestion with one catch-and-retry |
| A dependency returns overload responses | Bounded retry with backoff, then fallback routing | Unbounded retry, which turns their bad minute into your outage |

The habit worth carrying: for every control in a design, ask **what it protects** if the model **does exactly the wrong thing**. Controls that only work when the model behaves are not controls.

## What to Remember
- Keeping a tool requires **some named piece of work**, or a **handoff that happens on a schedule**. An **imagined future use is not a justification**, and it costs context on every request.
- **Deferring when tool definitions load** is a different fix from **deleting tools**. Deferral cuts the per-request bill **without removing anything the agent** can do. Deleting tools **removes capability to save tokens**.
- The model picks the wrong tool because **two entries genuinely cover the same ground**, not because their descriptions run short. Two things fix it: **making each remaining boundary explicit**, and **deleting real duplicates**. Adding a tool, post-processing the choice, or swapping schemas for prose all fail.
- Context cost comes only from what the session **assembles into the request payload** before the first turn. **Presentation-layer behavior** and **imagined standing state** reach nothing.
- Always ask which **layer genuinely settles** what a request is able to hand back. A retrieval path that can reach everyone's data, narrowed only by a prompt, turns a **single lapse in following instructions** into **records leaving the building**, rather than into a bad answer.
- The right grant is **sized to the job the agent was actually given**, and **enforced somewhere the model cannot reach**. That excludes **over-grants relying on model restraint** and **under-grants that break the stated function**.
- Put every control at the **first moment you know who is asking** and can **still refuse to hand anything** over. Everything later **scrubs data that already crossed the boundary**. A secret inside the prompt and an entitlement checked after retrieval are **both findings**, because both sit **after the material moved**.
- An agent that can write is constrained in **three separate places**: what its **identity** may do, which **operations are exposed to it at all**, and which **actions need a human** before they commit. Get any single one of them wrong and that still must **not be enough** to let an unreviewed write reach production. Deny write and destructive tools for read-only assistants or where human confirmation is wanted.
- The mechanism question is whether the thing has to **talk to another system while it runs**. If it does, that is **MCP**. Know-how that **fetches nothing at run time** is **Skill-shaped**.
- Only **two of the usual factors** describe the integration rather than its builders: **whether more than one client will use** it, and **whether the exchange carries state between calls**. Team skills, preferences and timelines are **facts about the builders**.
- **Spread-out ownership**, **capabilities that keep changing**, and **several consuming applications** together force **one integration**, built by **whoever owns the system** and simply called by everybody else, because consuming teams cannot absorb changes to systems they do not own.
- In agent-to-agent work, **each side's agent** is the **only thing that ever touches that side's systems**, so **negotiation is all that travels** between them, never tools and never data.
- MCP uses **JSON-RPC 2.0** between **hosts, clients and servers**, servers offering resources, prompts and tools. The **host controls permissions**, security policy, consent and authorization, and by design servers **cannot read the whole conversation** or **see into other servers**, with full history staying with the host.
- The **connector is not covered by zero-data-retention**, and data exchanged with servers including tool definitions and execution results is **retained under the standard policy**.
- Tunnels reach private-network servers over an **outbound-only connection**, removing any need to **open inbound ports**, expose services publicly, or allowlist address ranges.
- By default **any Claude Code user can connect any MCP server**. Anthropic reviews connectors for directory listing but does **not security-audit or manage any server**; administrators can **disable servers**, **deploy a fixed managed set**, **publish an approved catalog**, or leave users unrestricted.
- Servers must **validate that a token was issued** for them, accept only tokens valid for their **own resources**, and **never accept or transit others**. **Token passthrough is explicitly forbidden**, and its harms are **circumvented audience controls**, **downstream logs showing the wrong identity**, and the **server acting as an exfiltration proxy**.
- Broad up-front scopes **expand blast radius**, **make revocation disruptive**, **cause consent abandonment**, and produce **scope inflation blindness** when nothing is measured. The mitigation is **minimal initial scopes**, **targeted incremental elevation**, and **logged elevation events**, all three.
- **Deployment route** changes the contract. Bedrock runs with **zero operator access** and lacks the current computer and browser tools. Google Cloud puts the **model in the URL and the version in the body**, and partner platforms set their **own deprecation schedules**. Microsoft Foundry picks **Azure or Anthropic infrastructure** at deployment configuration time, and its **deployment name is immutable after creation**.
- Authentication comes in **three documented forms**: **API keys**, **Workload Identity Federation** for workloads holding a platform-issued identity, and **App Attest** for distributed iOS and macOS apps. **Key expiration limits a leaked credential's lifetime** and does **not replace secret hygiene**.
- **Workspaces separate projects, environments or teams** within one organization while **billing and administration stay central**, with keys, members and resource limits assignable per workspace.
- The **agent runtime** is two questions, not one: who supplies the **harness**, and who supplies the **deployment**. That gives four options rather than a spectrum, from the **Messages API loop** where you own both, through the **Agent SDK or headless Claude Code** where the harness is supplied and you host, to **Managed Agents** where Anthropic supplies both, with a **self-hosted sandbox** as the split case.
- Three documented constraints **disqualify the managed runtime before convenience is weighed**. It is available on the **Claude API, Claude Platform on AWS, and Google Cloud under Anthropic management**, so a partner-operated platform forces the Messages API. Its sessions are **stateful, with transcripts persisting until deleted** and history, sandbox state and outputs held server-side. And it is **not eligible for zero data retention, except self-hosted, nor under HIPAA**.
- A session **budget** is a hard ceiling on list cost, set in **whole US cents**, **enforced between model requests** so the final cost can land a fraction past it, and it **cannot be added to a session created without one**.
- Permission policies on server-executed tools are **`always_allow`, `always_ask` and `auto`**, with the prebuilt agent toolset defaulting to **allow**, MCP toolsets to **ask**, and **nothing to `auto`**. Custom tools run in your application, so the mechanism **does not reach them**.
- **`auto` is not a human checkpoint.** A call the server judges safe **runs before anyone sees it**, and the effects may be irreversible. An irreversible action in a managed session needs **`always_ask`**, and an option offering `auto` for one is a **classifier dressed as a gate**.
- **The retry is already on.** The SDKs retry **up to two times**, following `x-should-retry` where present and otherwise retrying **connection errors, timeouts, 408, 409, 429 and 500 and above**, waiting per `retry-after` or else backing off from **0.5 to 8 seconds**.
- Because of that default, a tool with a side effect can fire **more than once from one logical call**, and the duplicate came from a library default nobody chose. **Idempotency is therefore structural, not an optimization**, and **no model-layer control can supply it**.
- Rate limits bind over **intervals shorter than the stated window**: **60 requests per minute may be enforced as one per second**, so a burst collides even when the minute's total is legal. A separate **ramp limit** caps how fast usage may **grow**, reports as `ramp_limit_exceeded`, and is answered by **stepping load up gradually**, not by waiting.
- **Not every 429 should be retried.** A **spend-cap** 429 carries **no `retry-after`** and keeps failing, automatic SDK retries included, **until access resumes**. One catch-and-retry for every 429 spends the window failing.
- Limit state is **readable, not guessable**: `anthropic-ratelimit-` headers carry each limiter's limit, remaining allowance and reset time.

## Endnotes for this chapter

1. The connector page documents per-tool configuration, including enabling and disabling individual tools with allowlist and denylist patterns, deferring a tool description so it is not sent to the model initially, and a recommendation to deny write or destructive tools when building read-only assistants or when a human confirmation step before state changes is wanted; it also notes that clear, specific tool descriptions improve selection accuracy across large tool sets, and states that the connector is not covered by zero-data-retention arrangements, with data exchanged with servers, including tool definitions and execution results, retained under Anthropic's standard retention policy. Anthropic, *MCP connector* (Claude Platform Docs, accessed 2026-08-25), [https://platform.claude.com/docs/en/agents-and-tools/mcp-connector](https://platform.claude.com/docs/en/agents-and-tools/mcp-connector)

2. The Model Context Protocol is published as an open protocol for connecting language model applications to external data sources and tools, using JSON-RPC 2.0 messages between hosts that initiate connections, clients within those hosts, and servers that provide context and capabilities; servers offer resources, prompts, and tools, and the specification compares its role to the way the Language Server Protocol standardized language support across development tools. Model Context Protocol, *Specification* (accessed 2026-08-25), [https://modelcontextprotocol.io/specification/draft](https://modelcontextprotocol.io/specification/draft)

3. The specification's architecture section describes a client-host-server arrangement in which the host controls connection permissions, enforces security policies and consent requirements, and handles user authorization decisions, and states as a design principle that servers should not be able to read the whole conversation or see into other servers, with full conversation history staying with the host. Model Context Protocol, *Architecture* (accessed 2026-08-25), [https://modelcontextprotocol.io/specification/draft/architecture](https://modelcontextprotocol.io/specification/draft/architecture)

4. Tunnels are documented as a way to reach servers running inside a private network over an outbound-only connection, removing the need to open inbound firewall ports, expose services publicly, or allowlist Anthropic's address ranges at the origin. Anthropic, *MCP tunnels* (Claude Platform Docs, accessed 2026-08-25), [https://platform.claude.com/docs/en/agents-and-tools/mcp-tunnels/overview](https://platform.claude.com/docs/en/agents-and-tools/mcp-tunnels/overview)

5. By default any user running Claude Code can connect any MCP server they choose; Anthropic states that it reviews connectors against its listing criteria before adding them to its directory but does not security-audit or manage any MCP server. Administrators can restrict this across a documented range of patterns, from disabling servers entirely or deploying a fixed managed set users cannot add to, through a published approved catalog, to leaving users unrestricted. Anthropic, *Control MCP server access for your organization* (Claude Code Docs, accessed 2026-08-25), [https://code.claude.com/docs/en/managed-mcp](https://code.claude.com/docs/en/managed-mcp)

6. The authorization specification states that authorization is optional for implementations, that HTTP-transport implementations should conform to it while implementations using standard input and output should instead take credentials from the environment, and that servers must validate that access tokens were issued specifically for them as the intended audience, must only accept tokens valid for their own resources, and must not accept or transit any others. Model Context Protocol, *Authorization* (accessed 2026-08-25), [https://modelcontextprotocol.io/specification/draft/basic/authorization](https://modelcontextprotocol.io/specification/draft/basic/authorization)

7. The security best practices document names token passthrough as an explicitly forbidden anti-pattern and sets out its consequences: circumvention of controls that depend on token audience, downstream logs that show requests appearing to come from a different identity, and use of the server as a proxy for exfiltration where claims are not validated. The same document covers the confused deputy problem and a scope minimization section describing the risks of broad up-front scopes, including expanded blast radius, revocation that disrupts all workflows, consent abandonment, and what it names scope inflation blindness, where a lack of metrics normalizes over-broad requests; the recommended mitigation is a minimal initial scope set with targeted incremental elevation and logged elevation events. Model Context Protocol, *Security Best Practices* (accessed 2026-08-25), [https://modelcontextprotocol.io/specification/draft/basic/security_best_practices](https://modelcontextprotocol.io/specification/draft/basic/security_best_practices)

8. Anthropic documents its Amazon route as running on AWS-managed infrastructure with zero operator access, stating that Anthropic personnel have no access to the inference infrastructure; the page also documents three authentication paths, notes that model identifiers carry a provider prefix, and lists the current computer and browser tool sets as not available on that route while earlier beta versions remain. Anthropic, *Claude in Amazon Bedrock* (Claude Platform Docs, accessed 2026-08-25), [https://platform.claude.com/docs/en/build-with-claude/claude-in-amazon-bedrock](https://platform.claude.com/docs/en/build-with-claude/claude-in-amazon-bedrock)

9. On Google Cloud the request format differs in two ways: the model is specified in the endpoint URL rather than passed in the request body, and a version field is passed in the body rather than as a header. The page also states that lifecycle terms such as deprecation and retirement are set by the partner on partner-operated platforms and can differ from the Claude API schedule. Anthropic, *Claude on Google Cloud* (Claude Platform Docs, accessed 2026-08-25), [https://platform.claude.com/docs/en/build-with-claude/claude-on-vertex-ai](https://platform.claude.com/docs/en/build-with-claude/claude-on-vertex-ai)

10. Microsoft Foundry offers two hosting options chosen at deployment configuration time, one running on Azure infrastructure and one on Anthropic infrastructure, differing in which models are available and which deployment types are supported; usage is billed through the Azure Marketplace, and a deployment name cannot be changed after creation. Anthropic, *Claude in Microsoft Foundry* (Claude Platform Docs, accessed 2026-08-25), [https://platform.claude.com/docs/en/build-with-claude/claude-in-microsoft-foundry](https://platform.claude.com/docs/en/build-with-claude/claude-in-microsoft-foundry)

11. Three authentication methods are documented: API keys, Workload Identity Federation for workloads that already hold a platform-issued identity, and App Attest for iOS and macOS applications distributed to end users. Keys can be created with preset or custom expirations, and the page states that expiration limits the lifetime of a leaked credential but is not a substitute for secret hygiene. Anthropic, *Authentication* (Claude Platform Docs, accessed 2026-08-25), [https://platform.claude.com/docs/en/manage-claude/authentication](https://platform.claude.com/docs/en/manage-claude/authentication)

12. Workspaces are documented as a way to separate projects, environments, or teams within one organization while keeping billing and administration central, with API keys, members, and resource limits assignable per workspace and members able to hold different roles in each. Anthropic, *Workspaces* (Claude Platform Docs, accessed 2026-08-25), [https://platform.claude.com/docs/en/manage-claude/workspaces](https://platform.claude.com/docs/en/manage-claude/workspaces)

13. Managed Agents is documented as providing the harness and infrastructure for running Claude as an autonomous agent, so that instead of building an agent loop, tool execution and runtime, the developer gets a managed environment. Its four core concepts are the agent, which holds the model, system prompt, tools, MCP servers and skills; the environment, described as configuration for where sessions run, either an Anthropic-managed cloud sandbox or a self-hosted sandbox on the customer's own infrastructure; the session, a running agent instance within an environment; and events. The page directs that the agent be created once and referenced by identifier across sessions. Its availability table lists the Claude API, Claude Platform on AWS, and Claude Models on Google Cloud under Anthropic management, and records the feature as beta, requiring the `managed-agents-2026-04-01` beta header. The same table records it as not eligible for zero data retention except for self-hosted Managed Agents, and not eligible under HIPAA, noting that this applies to all Managed Agents sub-features. On retention the page states that sessions are stateful resources whose transcripts persist until the customer deletes them, that conversation history, sandbox state and outputs are stored server-side, and that sessions and uploaded files can be deleted at any time through the API; it gives no retention period. Anthropic, *Claude Managed Agents overview* (Claude Platform Docs, accessed 2026-11-30), [https://platform.claude.com/docs/en/managed-agents/overview](https://platform.claude.com/docs/en/managed-agents/overview)

14. The sessions page documents a two-step lifecycle in which a session is created and then started by sending a user event, and describes the session as a state machine that tracks progress while events drive execution; a session created with a non-empty initial event list is created directly in the running status, and the environment's sandbox begins provisioning as soon as the session is created so that the first tool call does not wait on it. The page states that agents are versioned resources and that passing the agent identifier as a string creates the session with the latest agent version, while a pinned version may be given instead. It documents an optional budget object as a hard ceiling on the session's list cost, with the amount given as a whole number of US cents written as a string and US dollars the only currency currently supported; when the session reaches the cap it pauses and goes idle with the stop reason recorded as a budget being reached. Two limits on that mechanism are stated: the cap is enforced between model requests, so the request that crosses it completes first and the session's final list cost can land a fraction past the cap, and while a budget can later be changed or removed, one cannot be added to a session created without it. Anthropic, *Start a session* (Claude Platform Docs, accessed 2026-11-30), [https://platform.claude.com/docs/en/managed-agents/sessions](https://platform.claude.com/docs/en/managed-agents/sessions)

15. Permission policies are documented as applying to server-executed tools, namely the prebuilt agent toolset and MCP toolsets, and explicitly not to custom tools, which the page says run in the developer's own application and under their control. Three policy values are defined: one that executes automatically with no confirmation, one that pauses and waits for approval, and an automatic mode in which the server evaluates each call and then runs it, denies it, or pauses for approval. The page records the defaults as the agent toolset defaulting to automatic execution and MCP toolsets defaulting to asking, and states that no toolset uses the evaluating mode by default. For a denied call the agent receives an error tool result and the page states that the client cannot override the denial. The decision is reported on tool-use events through an evaluated-permission field taking the values allow, ask or deny, alongside an evaluation object whose reason codes include one for a high-risk determination and one for an indeterminate result. The page carries an explicit warning that the evaluating mode is not a human checkpoint, that a call the server determines to be safe runs before anyone sees it, and that its effects might not be reversible. Anthropic, *Permission policies* (Claude Platform Docs, accessed 2026-11-30), [https://platform.claude.com/docs/en/managed-agents/permission-policies](https://platform.claude.com/docs/en/managed-agents/permission-policies)

16. The errors page documents the SDK retry behavior relied on above: by default the SDK retries a failed request up to two times, three attempts in all, configurable through a maximum-retries setting that disables retries when set to zero. It states that if the response carries an `x-should-retry` header the SDK follows it, and that otherwise the SDK retries connection errors, timeouts, and the statuses 408, 409, 429, and 500 and above; that if the response carries a `retry-after` header the SDK waits as long as the header says, and otherwise uses exponential backoff from 0.5 to 8 seconds; and that an implementation not using the SDK should follow both headers in its own code and use backoff and a retry limit. The page documents the status codes and error types used above, including a conflict error for a request conflicting with the current resource state, with the instruction to resolve the conflict and then retry; a timeout error for a request that timed out while processing; and an overload error, with the note that it can occur when the API experiences high traffic across all users. It also states that an error can occur after a 200 response within a server-sent-event stream and that the SDK does not retry an error in a stream, and advises the streaming Messages API or the Message Batches API for long-running requests, especially those over ten minutes. Anthropic, *Claude API errors* (Claude Platform Docs, accessed 2026-11-30), [https://platform.claude.com/docs/en/api/errors](https://platform.claude.com/docs/en/api/errors)

17. The rate limits page states that limits are set at the organization level and that Messages API limits are measured in requests per minute and input and output tokens per minute for each model class. It warns that limits may be hit over shorter time intervals, giving the example that a rate of 60 requests per minute might be enforced as one request per second and that short bursts can exceed the limit and trigger rate limit errors, and states that the API uses the token bucket algorithm. It documents a separate ramp limit that caps how fast an organization's token usage on a model can grow, notes that a sharp increase can produce a rate limit error even under the per-minute token ceilings and that a burst within a few seconds can count as a sharp increase, names the error code reported for it, and recommends increasing load by at most one step per minute and spreading requests evenly. The page documents the response headers used above, including a family of headers prefixed `anthropic-ratelimit-` carrying each limiter's limit, remaining allowance and reset time, with reset values as RFC 3339 timestamps and remaining token counts rounded to the nearest thousand, and describes `retry-after` as the number of seconds to wait until the request can be retried. On the spend cap it states that once a tier's cap is reached API usage pauses until the start of the next month and that retrying, including the SDK's automatic retries, fails until access resumes, and it notes that the spend-cap response does not carry `retry-after`. It also states that default input-token limits count only uncached input tokens, so cache reads do not count toward them. Anthropic, *Rate limits* (Claude Platform Docs, accessed 2026-11-30), [https://platform.claude.com/docs/en/api/rate-limits](https://platform.claude.com/docs/en/api/rate-limits)
