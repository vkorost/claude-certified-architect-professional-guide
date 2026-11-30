# Chapter 7: Model, Context Window, Context Strategy

**Summary**: *This is the most heavily documented material on the exam, which means the questions can be precise and the wrong answers can be specific. Three things decide most of it: what actually consumes the window, why filling it makes quality worse rather than merely expensive, and when to load material up front against fetching it on demand. Model choice sits underneath all of that, and the defensible way to make it is to measure rather than to argue.*

## Everything in the Request Counts, Including the Part You Cached

Start with the inventory, because a surprising number of design errors are just bad accounting.

Everything in a request counts toward the context window: the system prompt, every message in the conversation along with its tool results, images and documents, the tool definitions, and the output generated for the turn. Each response reports what it consumed in its usage field.<sup>[1]</sup>

Two entries there catch people out.

Tool definitions occupy the window. A catalog of 60 tools is paid for on every request whether or not any of them is called. This is the fact that makes the progressive-discovery question later in this chapter a real trade-off rather than a preference.

Cached prompt prefixes still occupy the window. Caching changes what you are charged for those tokens. It does not change whether they count.<sup>[1]</sup> A design that caches a large preamble and concludes it has therefore freed up room has made an arithmetic error, and it will find out at the cliff rather than at the invoice.

## The Working-Memory Cliff

The context window is working memory rather than storage, and Anthropic is direct that more context is not automatically better, because **accuracy and recall degrade as the token count grows**.<sup>[1]</sup>

Name it: the **working-memory cliff** is the point where adding material stops helping and starts costing you recall of the material already there. It has two properties that make it dangerous.

It is not an error. Nothing fails, nothing throws, no status code changes. The system returns a fluent answer that has quietly stopped attending to something in the middle of what you gave it.

It is not uniform. Recall does not degrade evenly across the window, which is why the characteristic symptom is that material near the middle of a long collection stops being used while material at either end still works.

That second property is what makes the fix specific. When both **cost and mid-collection recall** are failing, they are the **same problem**: **volume**. Any option that keeps the full corpus loaded addresses neither, however clever it is about ordering, prompting or emphasis. Only reducing what enters the window per request touches both.

## Which Models Have Which Window, and Which Know How Full It Is

| Property | Which models |
|---|---|
| **1M-token context window**, up to 128k output tokens per request | Claude Opus 5, Opus 4.8, Opus 4.7, Opus 4.6, Sonnet 5, Sonnet 4.6 |
| **200k-token window** | Other models, including Claude Sonnet 4.5 |
| **Context awareness**: total token budget injected into the system prompt of every request, plus a remaining-capacity update after each tool call | Claude Sonnet 5, Sonnet 4.6, Sonnet 4.5, Haiku 4.5 |
| **No injected capacity tags** | Claude Opus 4.7 and later Opus models, Claude Fable 5, Claude Mythos 5 |

That third row is the one worth holding, because it is counter-intuitive twice over.<sup>[1]</sup>

Context awareness is not a function of how capable a model is. Some Opus models do not receive the tags while Haiku 4.5 does. A design that assumes the strongest model must also be the best informed about its own remaining capacity has it backwards.

A model without those tags cannot pace itself against the window. If your design depends on the model budgeting its own remaining room, that dependency is model-specific and needs checking rather than assuming.

One pricing fact removes a common worry: on Claude 4.6 and later, the full 1M-token window is available at standard pricing, so a 900k-token request is billed at the same per-token rate as a 9k-token request.<sup>[2]</sup> There is no premium tier for using the large window. The cost of a big request is the tokens, and the quality cost is the cliff, not a rate change.

## Two Ways to Exceed the Window, and They Fail Differently

This distinction is precise and worth memorizing exactly, because the two failures need different handling.

Input alone exceeds the window. Every model returns a 400 invalid request error. The request never runs. You find out immediately.<sup>[1]</sup>

Input plus max_tokens exceeds the window. On Claude 4.5 models and newer the request is *accepted*, runs, and stops with a `model_context_window_exceeded` stop reason if generation actually reaches the limit.<sup>[1]</sup>

The second one is the dangerous shape, because it is not an error at submission time. You get a partial result and a stop reason, and a caller that only **checks for HTTP errors** will treat a **truncated answer as a complete one**. Any design generating long output near a full window has to read stop reasons, not just status codes.

## Choosing a Tier: Measure, Then Keep Measuring

Model selection is where opinion is cheapest and most expensive.

The documented starting advice is to begin with Claude Opus 5 for complex agentic coding and enterprise work when you are unsure.<sup>[3]</sup> Published per-million-token pricing sets the shape of the trade-off:

| Model | Input | Output |
|---|---|---|
| Claude Fable 5 | $10 | $50 |
| Claude Opus 5 | $5 | $25 |
| Claude Sonnet 5 | $2 | $10 |
| Claude Haiku 4.5 | $1 | $5 |

Two starting approaches are documented and both are legitimate.<sup>[4]</sup> **Cost-first** begins with a faster, cheaper model such as Claude Haiku 4.5, which allows quick iteration at lower development cost and is often sufficient. **Capability-first** implements against the strongest starting point for the task and optimizes down to more efficient models later.

Now the part the exam actually tests. A tier you can defend is **pinned to an accuracy bar somebody measured**, and it **stays pinned because the measuring continues**. Not settled by assumption, not by splitting the difference between two humans in a room, not inherited from whatever the prototype was built on.

And the counterpart, which decides several items on its own: match capability to the **difficulty of the decision**, not to the **importance of the system**. A high-volume labeling task cannot convert deeper reasoning into accuracy, because there is no reasoning to deepen, and the charge for that depth lands on every message, of which there are millions. Reasoning depth bought for work with no depth in it is a pure cost line.

One structural note about running the comparison. A trial needs precisely **two things** before it can start: a **quality bar everyone has agreed on**, and **one named model to test against** it. Everything else that gets proposed as a prerequisite, signing off the deployment, reading the results, settling the rollout plan, either happens afterwards or belongs to some other decision entirely.

## What Thinking and Effort Actually Cost

**Thinking tokens** are **billed as output tokens** even when the **thinking text is not returned**, and they **count toward max_tokens** alongside the response.<sup>[5]</sup> That is the sentence that surprises people. Reasoning is not free and not separate; it competes for the same output allowance the answer needs.

On adaptive models, no thinking budget is set, and two controls bound the cost.<sup>[6]</sup>

**max_tokens is a hard ceiling on the request's total output**. Generation stops there.

**effort is soft guidance** about how much of that allowance is spent thinking rather than answering. Its levels run max, xhigh, high, medium, low, and omitting the parameter is the same as **setting that model's own default**.<sup>[7]</sup> Do not carry a single default across a lineup: **most models default to high, and some default to medium**, Claude Opus 5.5 and Claude Haiku 5.5 among them.<sup>[7]</sup> Not every model offers max and xhigh either.<sup>[7]</sup> Behavior runs from always thinking with no constraint on depth at the top, through moderate thinking that may skip simple queries at medium, down to minimized thinking that skips simple tasks where speed matters most at low.<sup>[6]</sup>

That is a per-model fact rather than a platform-wide one, which makes it the kind of thing a design inherits by accident. A request written against a model whose default was high, pointed at a model whose default is medium, **changes its own reasoning depth without a line of the request changing**. Effort is documented as a behavioral signal rather than a strict token budget, so nothing fails; the output just gets thinner.<sup>[7]</sup>

Then the trap that catches agentic designs: in a tool-use loop, **each request has its own max_tokens**, so it does **not bound the whole turn's spend**.<sup>[6]</sup> Ten round trips means ten separate max_tokens ceilings. If a scenario needs the total bounded, max_tokens is the wrong instrument. **Task budgets** declare a **token allowance for the full agentic loop**, covering **thinking, tool calls, tool results and output**, with a running countdown the model paces against, much as a human does with a deadline.<sup>[8]</sup> Effort controls thoroughness per step; a task budget caps the total across the loop. They complement each other and neither substitutes for the other.

One migration fact worth knowing: manual extended thinking, which sets a fixed per-request budget with `budget_tokens`, is documented as deprecated in favor of adaptive thinking controlled by effort. On models that support only extended thinking, including Claude Sonnet 4.5, Opus 4.5 and Haiku 4.5, **requesting adaptive thinking returns a 400 error**.<sup>[9]</sup> The control you use is a function of the model, not a preference.

## Compaction and Context Editing Are Different Instruments

Both manage a growing conversation. They work differently and answer different scenarios.

Compaction automatically summarizes older context when a conversation approaches the window limit, which extends effective context length, and it also keeps the active context small because response quality degrades as a conversation grows.<sup>[10]</sup> The mechanics matter:

- On later requests the API **drops all content blocks prior to the compaction block**. What was not carried into the summary is gone.
- The trigger defaults to **150,000 input tokens** and must be at least **50,000**.
- The default summarization prompt varies by model and instructs Claude to record the state, next steps and learnings needed to continue in a future window.
- **Custom instructions** supplied through the **`instructions` parameter** **replace the default prompt completely** rather than supplementing it.

That last point is a live defect generator. A team writing custom instructions to capture one extra thing usually intends to add to the default behavior, and instead silently discards the instruction to record state and next steps. If you override, you own the whole prompt.

Context editing selectively clears content from conversation history as it grows, described as active curation on the grounds that context is a finite resource with diminishing returns and that irrelevant content degrades focus.<sup>[11]</sup> Its cost is specific: **clearing tool results invalidates cached prompt prefixes**. That is why a `clear_at_least` parameter exists, so a worthwhile minimum is cleared each time and you are not paying a cache invalidation to reclaim a handful of tokens.

The distinction to carry: compaction **summarizes** and is triggered by approaching the limit; context editing **removes** and is a curation decision you make deliberately, at a cost to your cache.

## The Third Instrument Writes Outside the Window Altogether

Compaction and context editing both operate on the conversation. A long-running agent needs a third option, and the exam treats the three as **one decision rather than three features**, so the selection rule matters more than the mechanics.

The **memory tool** gives Claude file operations, view, create, edit, insert, delete and rename, against a store your application holds.<sup>[12]</sup> Two properties decide when it is the answer. Claude requests the operations and **your own application executes them against storage you control**, so the files live in your system rather than Anthropic's.<sup>[12]</sup> And the files **persist between sessions**: a later conversation that declares the same tool and is served by the same handler continues from the same store.<sup>[12]</sup>

That is the property the other two instruments cannot offer at any setting. Compaction and context editing both make a **single conversation** survive longer. Neither carries anything into the **next** one. So the question that separates them is not how aggressive you want to be, it is **what has to outlive this session**.

| Instrument | What it does to the window | What survives the session |
|---|---|---|
| **Compaction** | Replaces older turns with a summary | Only what the summary happened to capture |
| **Context editing** | Clears tool results or thinking outright | Nothing |
| **Memory tool** | Nothing; content is written outside it | Whatever Claude chose to write, in your store |

Two consequences follow, and both are exam-shaped.

**A requirement to remember something across sessions is not a context-management problem at all.** Tuning a compaction trigger or a clearing threshold cannot satisfy it, because both instruments operate inside one conversation. An option offering either in answer to a complaint that the agent forgets between runs is answering a different question.

**Holding memory makes you the one enforcing its limits.** Because the handler is yours, the documented cautions land on you: the store's paths must be validated, since a crafted path such as one climbing out of the memory directory is a traversal attempt; file sizes want capping; and stale files want deleting.<sup>[12]</sup> The documentation notes that the model usually refuses to write sensitive information and recommends validation that strips it where a stronger guarantee is needed.<sup>[12]</sup> Read that against Chapter 15: a store the model writes to and later reads back is a channel, and **whatever the model wrote into it arrives in a later context as text the model will act on**.

## A Deprecation Timeline Is a Four-State Lifecycle, Not a Date

Model choice has a maintenance tail, and the exam asks you to pick a response from a deprecation timeline and a set of regression results rather than to recite a policy.

The lifecycle has **four documented states**, and the distinction between the middle two is where answers are won.<sup>[13]</sup> A model is **active** when it is fully supported and recommended. It is **legacy** when it will receive no further updates and might be deprecated later. It is **deprecated** when it still functions but is no longer recommended, at which point a replacement is named and a **retirement date is assigned**. It is **retired** when it is gone and requests to it fail.<sup>[13]</sup>

Two facts bound the planning. Anthropic documents **at least 60 days' notice before retirement** for publicly released models.<sup>[13]</sup> And after retirement the Messages API answers a request for that model with a not-found error.<sup>[13]</sup> So the failure mode of ignoring the timeline is not degraded quality, it is a **hard failure on a date that was published in advance**.

The response is a choice among four, and the regression results decide it rather than the calendar:

| What the regression run shows | The response | Why |
|---|---|---|
| The replacement matches or beats the current model | **Migrate now** | The timeline is irrelevant once the evidence is in; nothing is gained by waiting |
| The replacement regresses on behavior the prompt was tuned for | **Re-tune the prompts, then re-measure** | The deficit is in the prompt's fit, not the model's capability |
| The replacement differs broadly, and the current baseline no longer describes it | **Re-baseline the evaluations** | Comparing against a baseline built for the old model measures the wrong thing |
| The replacement is unevaluated and the retirement date is far off | **Defer, with the date on the calendar** | Deferring is legitimate; deferring without a date is the defect |

Note what is not on that list. **Pinning is not a response to deprecation.** Pinning a version protects you from an unannounced change; it does nothing about an announced retirement, because the pinned identifier is the thing being retired. An option that answers a retirement date by pinning has mistaken one risk for the other.

And the route changes the dates. **Partner-operated platforms set their own retirement schedules**, so a lifecycle status and its dates can differ there from the Anthropic-operated ones.<sup>[13]</sup> A migration plan built on the Claude API's calendar does not transfer to a deployment on a partner platform, which is the same lesson Chapter 10 draws about partner lifecycle terms, arriving here as a scheduling problem instead of a contractual one.

## Progressive Discovery Against Loading Everything Up Front

The last decision in this chapter is whether material enters the window before the request is understood, or after.

The pattern that wins when it wins is the one that **makes the loaded set a function of the request itself**. Every alternative either fixes the set before anything is known about the request, or pays for all of it regardless.

Deferral is not free, so it needs the conditions spelled out. **Progressive discovery** pays when the **catalog is mostly irrelevant to any given request**, and when the **token load is already degrading output quality**. Those are the two conditions that make the round trips worth it.

It buys nothing in three cases, and each is a trap in its own right. Material that is **small** is not worth a round trip. Material that is **unchanging** can be cached and left in place. Material that is **required every time** will be fetched every time, so deferring it adds latency and removes nothing.

There is a subtlety worth stating for tool catalogs specifically. The aim is to shrink how much text the model wades through without making the schemas unusable. **Trim the descriptions** so hard that the **tools stop being distinguishable** and you have **swapped a context problem for a selection problem**, and the second one is much harder to spot.

## A Filter in Front of a Grown Catalog Leaves the Catalog Grown

A tool catalog that grew one addition at a time eventually starts producing wrong selections, and the first proposal in the room is almost always a **router**: a step ahead of the model that narrows the list before the model ever sees it.

Be precise about what that buys. A router **reduces how many tools are visible per request**. It **changes nothing about the descriptions** the model is choosing between, so **two tools that overlap still overlap** on every request where both survive the filter. The selection errors caused by ambiguity are untouched, and a new component now has to be right about intent before any reasoning has happened, which moves the failure earlier rather than removing it.

**Decomposition** is the alternative: **split the catalog along a seam in the domain** into smaller sets, each one owned and each one coherent read on its own.

Two findings justify that split, and **both have to be present**.

**Descriptions that overlap**, because overlap is the **mechanism actually producing the wrong selections**, rather than a symptom of the catalog's size.

**A seam that already exists in the domain**, so the split produces sets a person can describe in a sentence instead of an arbitrary partition that has to be memorized.

**Sheer count is not a finding.** Neither is latency, nor spend, nor anybody's discomfort at the length of the list. And an argument that the **router is a poor idea** is not an argument that **decomposition is a good one**: decomposition earns its place from the overlap and the seam, and without them you have reorganized something that was never the problem.

## How Wrong Answers Are Built on Model and Context Questions
- **Capacity confused with quality**. The option addresses degraded recall by reordering, re-emphasizing or instructing, while the same volume stays loaded. The test: does this **reduce what enters the window** on each request? If not, it cannot fix a **volume symptom**.
- **Depth bought where there is none to buy**. The option raises the model tier or the reasoning depth for a task that is classification, extraction or lookup. The test: is there **multi-step reasoning** here that a stronger model could perform better?
- A **per-request control offered against a whole-loop problem**. The option bounds spend with max_tokens across an agentic loop. The test: how **many requests does this ceiling apply** to?
- **Preference standing in for measurement**. The option settles a tier by seniority, compromise, precedent or what the prototype used. The test: is there a **stated accuracy bar** and a **run against** it?
- **Deferral applied to material that is small, static or always needed**. The test: what **fraction of requests actually need** this, and is it **already hurting quality**?

| When the scenario says | The answer is usually | The trap is usually |
|---|---|---|
| Recall fails in the middle of a long loaded collection | Reduce what enters the window per request | Reordering, emphasizing, or instructing the model to read carefully |
| Both cost and mid-collection accuracy are degrading | One cause, volume, and one fix | Treating them as two problems needing two changes |
| A large preamble is cached | It still occupies the window | Concluding that caching freed context room |
| A model must pace itself against remaining capacity | Check whether that model receives capacity tags at all | Assuming the strongest model is the best informed |
| Long output is generated near a full window | Read stop reasons, expect `model_context_window_exceeded` | Checking only for HTTP errors and treating truncation as completion |
| Input by itself is too large | A 400 error, before anything runs | Expecting a partial result |
| A model tier must be justified | A measured accuracy threshold, still being measured | Assumption, compromise, seniority, or whatever the prototype used |
| High-volume classification or labeling | The cheapest tier that clears the bar | Deep reasoning, which the task cannot convert to accuracy but pays for per message |
| Total spend across a multi-step loop must be bounded | A task budget covering the full loop | max_tokens, which applies per request |
| Custom compaction instructions are needed | Write the whole prompt, including state and next steps | Adding one instruction and losing the default behavior |
| Tool results are cleared to reclaim room | Expect cache invalidation; clear a worthwhile amount at once | Frequent small clears that pay the cache cost repeatedly |
| A tool catalog is mostly irrelevant per request and quality is suffering | Load tools as a function of the request | Fixing the set in advance, or trimming descriptions until tools are indistinguishable |
| Material is small, unchanging, or needed on every request | Load it up front | Deferring it, which adds round trips and removes nothing |
| The agent forgets between runs, not within one | The memory tool, which writes outside the window into your own store | Tuning a compaction trigger or a clearing threshold, which only ever helps inside one conversation |
| Something must outlive the session | A store you hold and serve; persistence is the deciding property | A larger window or a gentler summary, neither of which crosses a session boundary |
| Memory files are held by your application | You own path validation, size caps and deletion of stale files | Assuming the model's reluctance to write sensitive data is the control |
| A model has a published retirement date | Migrate, re-tune, re-baseline, or defer with the date recorded | Pinning the version, which answers unannounced change and not announced retirement |
| The replacement regresses on tuned behavior | Re-tune the prompts, then measure again | Rejecting the replacement on the first run, or shipping it and absorbing the loss |
| The current baseline no longer describes the replacement | Re-baseline the evaluations before comparing | Comparing against a baseline built for the model being retired |
| Deployment sits on a partner-operated platform | Read that partner's own lifecycle schedule | Planning against the Anthropic-operated retirement dates |
| An effort level was chosen on another model | Re-check that model's own default; most are high, some are medium | Carrying one default across a lineup, which changes reasoning depth silently |
| A grown tool catalog is producing wrong selections | Decompose along a domain seam, on evidence that descriptions overlap | A router in front, which narrows visibility and leaves the overlap exactly where it was |

The habit worth carrying: **before adding anything to a request, ask what it displaces**. The window is working memory, and everything in it competes with everything else.

## What to Remember
- **Everything in the request counts** toward the window: system prompt, every message and tool result, images, documents, **tool definitions**, and the turn's output. **Cached prefixes still occupy the window**, because caching changes what you pay for those tokens, not whether they count.
- The context window is **working memory, not storage**, and **accuracy and recall degrade** as the token count grows. The failure is **silent and uneven**, showing up as material in the **middle of a long collection** going unused while both ends still work.
- When cost and mid-collection recall are both failing, they have **one cause: volume**. Only **reducing what enters the window** per request fixes either.
- A **1M-token window** with up to **128k output tokens** is available on Opus 5, 4.8, 4.7, 4.6 and Sonnet 5, 4.6; other models including Sonnet 4.5 have **200k**. On Claude 4.6 and later the full window is **standard pricing**, so a 900k request costs the same per token as a 9k one.
- **Context awareness is model-specific** and **not tied to capability**. Sonnet 5, 4.6, 4.5 and Haiku 4.5 receive their total budget in every system prompt plus a remaining-capacity update after each tool call; **Opus 4.7 and later Opus**, **Fable 5 and Mythos 5** do not.
- **Input alone over the window returns a 400** on every model. **Input plus max_tokens over the window is accepted** on Claude 4.5 and newer and stops with **`model_context_window_exceeded`** if generation reaches the limit, so a caller checking only HTTP status will **read truncation as completion**.
- A model tier you can defend is **pinned to an accuracy bar somebody measured**, and the **measuring does not stop**. Match capability to how **hard the decision** is, not to how **important the system** is: labeling work cannot turn reasoning depth into accuracy and gets charged for it on every message. A trial needs **two things only**, an **agreed quality bar** and **one named model**.
- **Thinking tokens bill as output** even when not returned and **count against max_tokens**. **max_tokens is a hard cap per request**; **effort is soft guidance** on how much goes to thinking, with levels max, xhigh, high, medium, low and **high as the default**.
- In a tool-use loop **each request has its own max_tokens**, so it does **not bound the turn**. A **task budget covers the whole agentic loop**, thinking and tool calls and results and output, with a countdown the model paces against.
- **`budget_tokens` manual extended thinking is deprecated** in favor of effort, and requesting **adaptive thinking on an extended-thinking-only model** (Sonnet 4.5, Opus 4.5, Haiku 4.5) **returns a 400**.
- **Compaction** summarizes older context near the limit and **drops all content blocks before the compaction block**, triggering at a default of **150,000 input tokens, minimum 50,000**. Custom `instructions` **replace the default prompt entirely**, so an override that means to add one thing silently loses the instruction to record state and next steps.
- **Context editing removes rather than summarizes**, and **clearing tool results invalidates cached prefixes**, which is why **`clear_at_least` exists**: clear a worthwhile amount at once rather than paying the cache cost repeatedly.
- **Progressive discovery pays** when the catalog is **mostly irrelevant per request** and the load is **already degrading quality**. It buys nothing for material that is **small, unchanging, or needed every time**. Trimming tool descriptions until the tools stop being distinguishable **swaps a context problem for a selection problem**.
- **Decomposing a grown tool catalog** requires **two findings, both present**: **descriptions that overlap**, which is the **mechanism producing the wrong selections**, and a **seam already in the domain** to cut along. A **router narrows what is visible per request** and **leaves overlapping descriptions overlapping**, so **arguing against the router is not arguing for decomposition**.
- **Three instruments manage a growing conversation and they are not interchangeable.** Compaction **summarizes** older turns; context editing **clears** tool results or thinking outright; the **memory tool** writes **outside the window** into a store your application holds. The first two make **one conversation** last longer and carry **nothing into the next**.
- So a requirement to **remember across sessions is not a context-management problem**. No compaction trigger and no clearing threshold can satisfy it, because both work inside a single conversation. The deciding property of the memory tool is that its files **persist between sessions**.
- Because the **memory store is yours**, its limits are yours: **validate every path** against traversal, **cap file sizes**, and **delete stale files**. The model's reluctance to write sensitive data is **not the control**. And a store the model writes and later reads is a **channel**: what it wrote returns as text it will act on.
- The model lifecycle has **four states**, and the middle two decide answers. **Active** is recommended; **legacy** receives no updates and may be deprecated; **deprecated** still works, is not recommended, and **carries a named replacement and an assigned retirement date**; **retired** fails the request. Notice is **at least 60 days** for publicly released models.
- A retirement timeline has **four responses, chosen on the regression evidence** rather than the calendar: **migrate** when the replacement holds, **re-tune the prompts** when it regresses on tuned behavior, **re-baseline the evaluations** when the old baseline no longer describes it, and **defer with the date recorded**. Deferring is legitimate; deferring **without a date** is the defect.
- **Pinning is not an answer to deprecation.** It protects against **unannounced change**; a retirement is **announced**, and the pinned identifier is the thing being retired.
- **Partner-operated platforms set their own retirement schedules**, so a plan built on the Anthropic-operated dates does not transfer.
- **Effort has no single default across the lineup.** Omitting it means that model's own default: **most are high, some are medium**. Point a request at a different model and its **reasoning depth changes with nothing in the request changing**, and because effort is a **behavioral signal rather than a token budget**, nothing errors.

## Endnotes for this chapter

1. The context window is described as working memory for the model rather than storage, with the note that more context is not automatically better because accuracy and recall degrade as token count grows; everything in the request counts toward the window, including the system prompt, every message with its tool results, images and documents, the tool definitions, and the output generated for the turn, with each response reporting consumption in its usage field; cached prompt prefixes still occupy the window, since caching changes what is paid for those tokens rather than whether they count; Claude Opus 5, Claude Opus 4.8, Claude Opus 4.7, Claude Opus 4.6, Claude Sonnet 5 and Claude Sonnet 4.6 carry a 1M-token context window with up to 128k output tokens per request, while other models including Claude Sonnet 4.5 have a 200k-token window; Claude Sonnet 5, Claude Sonnet 4.6, Claude Sonnet 4.5 and Claude Haiku 4.5 have context awareness, receiving their total token budget in the system prompt of every request and a remaining-capacity update after each tool call, while Claude Opus 4.7 and later Opus models, Claude Fable 5 and Claude Mythos 5 do not receive those injected tags; input alone exceeding the window returns a 400 invalid request error on every model, while on Claude 4.5 models and newer a request whose input plus max_tokens exceeds the window is accepted and stops with a model_context_window_exceeded stop reason if generation reaches the limit. Anthropic, *Context windows* (Claude Platform Docs, accessed 2026-08-25), [https://platform.claude.com/docs/en/build-with-claude/context-windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)

2. Claude 4.6 and later models include the full 1M-token context window at standard pricing, so a 900k-token request is billed at the same per-token rate as a 9k-token request. Anthropic, *Pricing* (Claude Platform Docs, accessed 2026-08-25), [https://platform.claude.com/docs/en/about-claude/pricing](https://platform.claude.com/docs/en/about-claude/pricing)

3. Anthropic advises starting with Claude Opus 5 for complex agentic coding and enterprise work when unsure which model to use, and publishes per-million-token pricing of $10 input and $50 output for Claude Fable 5, $5 and $25 for Claude Opus 5, $2 and $10 for Claude Sonnet 5, and $1 and $5 for Claude Haiku 4.5. Anthropic, *Models overview* (Claude Platform Docs, accessed 2026-08-25), [https://platform.claude.com/docs/en/about-claude/models/overview](https://platform.claude.com/docs/en/about-claude/models/overview)

4. Two starting approaches are documented for model selection: a cost-first approach beginning with a faster, more cost-effective model such as Claude Haiku 4.5, which allows quick iteration and lower development costs and is often sufficient, and a capability-first approach that implements with the strongest starting point for the task and then optimizes to more efficient models later. Anthropic, *Choosing the right model* (Claude Platform Docs, accessed 2026-08-25), [https://platform.claude.com/docs/en/about-claude/models/choosing-a-model](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model)

5. Thinking has Claude work through a problem in its own words before answering, and the tokens spent reasoning are billed as output tokens even when the thinking text is not returned, counting toward max_tokens alongside the response text. Anthropic, *Thinking* (Claude Platform Docs, accessed 2026-08-25), [https://platform.claude.com/docs/en/build-with-claude/thinking](https://platform.claude.com/docs/en/build-with-claude/thinking)

6. On adaptive models no thinking token budget is set; two controls bound cost, with max_tokens a hard cap on total output for the request that Claude never generates past and effort acting as soft guidance on how much of that output goes to thinking, and in a tool-use loop each request has its own max_tokens so it does not bound the whole turn's spend; the per-level thinking behavior runs from always thinking with no constraint on depth at the top, through moderate thinking that may skip simple queries at medium, to minimized thinking that skips simple tasks where speed matters most at low. Anthropic, *Steering thinking* (Claude Platform Docs, accessed 2026-08-25), [https://platform.claude.com/docs/en/build-with-claude/thinking-steering-and-cost](https://platform.claude.com/docs/en/build-with-claude/thinking-steering-and-cost)

7. The effort parameter controls how many tokens Claude spends when responding, trading response thoroughness against token efficiency, and applies to all output tokens including text, tool calls and thinking. Its levels, highest to lowest, are max, xhigh, high, medium and low, and not every model supports max and xhigh. Omitting the parameter is equivalent to setting that model's own default: the page states that most models default to high while Claude Opus 5.5 and Claude Haiku 5.5 default to medium, and it gives a per-model table. The page describes effort as a behavioral signal rather than a strict token budget. (The per-model defaults are a change from this book's earlier reading of the same page in August 2026, which recorded high as the default without qualification.) Anthropic, *Effort* (Claude Platform Docs, accessed 2026-11-30), [https://platform.claude.com/docs/en/build-with-claude/effort](https://platform.claude.com/docs/en/build-with-claude/effort)

8. Task budgets declare how many tokens Claude has for a full agentic loop, including thinking, tool calls, tool results and output, with the model shown a running countdown that it uses to prioritize work and finish gracefully as the budget is consumed; they complement the effort parameter, which controls how thoroughly Claude reasons about each step, by capping the total work across the loop. Anthropic, *Task budgets* (Claude Platform Docs, accessed 2026-08-25), [https://platform.claude.com/docs/en/build-with-claude/task-budgets](https://platform.claude.com/docs/en/build-with-claude/task-budgets)

9. Manual extended thinking sets a fixed thinking token budget per request with budget_tokens; that budget is documented as deprecated, with a migration to adaptive thinking controlled by effort, and on models that support only extended thinking, including Claude Sonnet 4.5, Claude Opus 4.5 and Claude Haiku 4.5, requesting adaptive thinking returns a 400 error. Anthropic, *Extended thinking* (Claude Platform Docs, accessed 2026-08-25), [https://platform.claude.com/docs/en/build-with-claude/extended-thinking](https://platform.claude.com/docs/en/build-with-claude/extended-thinking)

10. Compaction extends effective context length by automatically summarizing older context when a conversation approaches the window limit, and also keeps the active context small because response quality degrades as a conversation grows; on later requests the API drops all content blocks prior to the compaction block; the trigger defaults to 150,000 input tokens and its value must be at least 50,000; the default summarization prompt varies by model and instructs Claude to record the state, next steps and learnings needed to continue the task in a future context window; and custom instructions supplied through the instructions parameter replace the default prompt completely rather than supplementing it. Anthropic, *Compaction* (Claude Platform Docs, accessed 2026-08-25), [https://platform.claude.com/docs/en/build-with-claude/compaction](https://platform.claude.com/docs/en/build-with-claude/compaction)

11. Context editing selectively clears content from conversation history as it grows, described as active curation on the grounds that context is a finite resource with diminishing returns and irrelevant content degrades model focus; tool result clearing invalidates cached prompt prefixes when content is cleared, and a clear_at_least parameter exists so that a minimum number of tokens is cleared each time and the cache invalidation is worthwhile. Anthropic, *Context editing* (Claude Platform Docs, accessed 2026-08-25), [https://platform.claude.com/docs/en/build-with-claude/context-editing](https://platform.claude.com/docs/en/build-with-claude/context-editing)

12. The memory tool is declared as a tool of type `memory_20250818` named `memory`, with no input schema, and supports the commands view, create, str_replace, insert, delete and rename. The documentation states that memory lives entirely in the developer's application: Claude requests file operations and the application executes them against storage it controls, returning the results as tool results, with files held under a `/memories` directory that the handler maps onto real storage. Files persist between sessions, so a later conversation that sends the same tool entry and is served by the same handler continues from the same store. On security the page states that the model usually refuses to write sensitive information and recommends validation that strips sensitive data where a stronger guarantee is wanted; it warns that every path in every command must be validated, giving a path-traversal example that climbs out of the memory directory, and it recommends capping file sizes and periodically deleting stale files. Anthropic, *Memory tool* (Claude Platform Docs, accessed 2026-11-30), [https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)

13. The deprecations page defines four lifecycle states: active, meaning fully supported and recommended for use; legacy, meaning the model will no longer receive updates and might be deprecated in future; deprecated, meaning the model is still functional but no longer recommended, with a recommended replacement provided and a retirement date assigned; and retired, meaning the model is no longer available and requests to it fail. It states that for publicly released models Anthropic gives at least 60 days' notice before retirement, and that retirements are announced on the page with customers on active deployments emailed. Its developer guidance is to migrate all usage to the recommended replacement or another active model before the retirement date and to test replacement models well before that date, and it notes that deprecated models are likely to be less reliable than active ones; after retirement the Messages API returns a not-found error. The page states that its dates apply to the Anthropic-operated platforms and that the partner-operated platforms, Amazon Bedrock and Google-managed Google Cloud, set their own retirement schedules, so a model's lifecycle status and dates can differ there. Anthropic, *Model deprecations* (Claude Platform Docs, accessed 2026-11-30), [https://platform.claude.com/docs/en/about-claude/model-deprecations](https://platform.claude.com/docs/en/about-claude/model-deprecations)
