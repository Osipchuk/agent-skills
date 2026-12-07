---
name: agent-cost-audit
description: >-
  Audit the cost of a working AI agent or generative pipeline. Use when someone asks to lower inference spend, find redundant model calls, compare model routing or self-hosting for their workload, or make an agent cheaper while preserving quality («удешевить пайплайн», «снизить расходы на LLM»). Do not trigger for a standalone model price lookup, a general model leaderboard, or a cloud bill unrelated to a model workflow.
version: 0.1.0
---

# Agent cost audit

Optimize the cost of one accepted outcome. Keep the product's definition of success, including the cases where a wrong answer has the highest cost.

## Agree on provider scope first

Open in the user's language. In one turn ask both questions and wait for the answers before inspecting the project, opening an old price snapshot or researching models.

1. Which providers and deployments serve this pipeline today? Include gateways, cloud regions and self-hosted models if known.
2. May I research other providers' public prices and task benchmarks, including closed models, hosted open models and self-hosting options? Which providers or regions are in or out?

Use explicit answers already supplied for this audit. Ask only for a missing answer. If the owner does not know the deployments, offer to identify them from local settings and confirm the resulting scope. A model name behind a gateway may have several serving providers. A previous audit, an available API key or silence cannot grant permission.

If outside research is declined, compare models on the allowed deployments and pursue the code and workflow opportunities below. Desk research permission covers public information. Sending workload data, making paid evaluation calls or switching traffic requires authorization for that action. Use local traces, redacted samples and offline replays when available.

## Map the work before looking up prices

Follow each user-facing and background entry point through workers, queues, SDK wrappers, gateway aliases and actual traces. Include planners, subagents, routers, fallbacks, judges, SDK retries, evaluation jobs and indexing. Include vision, OCR, embeddings, rerankers, speech and media generation wherever they incur cost. Record the runtime model and endpoint when available.

Build one inventory row per logical node. Capture the code or trace location, purpose, input → output, caller and downstream consumer, frequency, branches/retries, billed units, latency and resulting spend. Record why it needs generation, which cheaper substitutes could do the job, and which errors would matter. Distinguish high volume from high consequence. Record requirements for modality, language, tool calls, output schema, context, privacy, license, deadlines and expected refusal behavior.

Use a representative billing period. Reconcile attributed spend to the invoice or usage export, show any residual and label unobserved routes and missing meters. With partial access, produce a provisional map and the smallest measurement needed to settle each material gap. Agree on the acceptance rule, per-critical-slice quality floors and latency limits before comparing variants. If a tolerance is missing, use the baseline as the provisional floor and flag uncertainty.

## Build a dated price and evidence record

For each allowed provider, enumerate its current relevant offerings against the node requirements. When wider research is allowed, cover major commercial APIs as well as suitable open-source and open-weight models, both managed and self-hosted where feasible. Include regional providers when the language or deployment restrictions make them relevant. Record every viable major model/version and serving option before shortlisting. Show which catalogs you checked and why a family was excluded or could not be verified. Treat an open-weight release's license and its hosting terms separately.

Open the provider's actual rate card and billing documentation, or use the user's applicable contract. Open the model card, benchmark owner's results or original evaluation report for capability claims. An aggregator can point to a source. Match the precise model revision, endpoint, region, tier, currency and effective date. Keep list price and effective contract price distinguishable. Use a dated exchange rate if comparing currencies.

After intake, save the findings in the target project's `.claude/agent-cost-audit/prices/<UTC-timestamp>.json` using a fresh filename, and give the user that path. The snapshot is audit data. Keep it outside the installed skill. Preserve older observations. On a subsequent audit, reuse the records to locate sources and recheck the current terms before quoting a price or acting on an old plan. Record unavailable prices as unknown and state what would verify them. Keep private contract evidence in the user's approved local location.

| Snapshot field | What to keep |
|---|---|
| `checked_at`, `scope`, `coverage` | UTC check time, allowed deployments, catalogs checked, excluded families and reasons |
| `offers[]` | Provider, exact model/version, hosting, region, tier, currency, effective dates when published, source URL or local quote reference and verification status |
| `offers[].meters[]` | Price and billing unit for each applicable component, tier conditions, context thresholds, minimum charges and included usage |
| `offers[].evidence[]` | Task/dataset, language, metric, value, evaluation setup, model revision, source and date. Mark missing or non-comparable evidence explicitly |

Meter input, cache reads and writes, output and reasoning as the provider bills them. Cached input or reasoning tokens can already be included in a reported total. Split overlapping counters before multiplying. Include request/tool fees and modality-specific units such as pages, audio minutes and images. Compare on-demand, batch or committed rates only where the workload qualifies. For a self-hosted offer, price the serving configuration, replica hours (including idle and peak capacity), utilization at the required p95, storage, network and operations.

## Look for savings at every node

| Opportunity | What to try and what can erase the saving |
|---|---|
| Remove a call | Use a lookup, arithmetic, schema validation, parser, index, conventional classifier, text layer or OCR/crop when sufficient. Keep a fallback for ambiguous inputs. Check the real consumer of every generated field. |
| Reuse completed work | Cache results and repeated tool reads using tenant/access scope, input, model or handler version, schema and freshness. Invalidate on writes, coalesce concurrent misses, and re-embed only changed chunks. |
| Stop repeat work | Retry the failed step, preserve completed batch items and make side effects idempotent. Inspect nested retries, repeated searches, fan-out and agent loops. Reserve a shared per-run budget before parallel branches start. |
| Reduce paid context and output | Trim tool payloads and tool lists, tune retrieval depth, skip irrelevant retrieval and summarize history when future reuse pays for it. Keep stable prompt prefixes together and measure actual cache hits, writes and expiry. Check truncation, JSON failures and hidden reasoning under output limits. |
| Change when or where work runs | Batch jobs that can meet their deadline. Route easy cases before calling, or escalate after a cheap attempt fails a reliable check. Include router, judge, fallback and review costs. Consider distillation for stable high volume and amortize labeling, evaluation and retraining. |
| Reduce evaluation and serving costs | Replay recorded outputs for parser tests, use code for objective checks and sample semantic judging. Compare managed and self-hosted serving at measured peak throughput. Quantization or batching saves money when it reduces billed capacity while meeting quality and latency needs. |

For each node, show the promising changes, the options ruled out with a reason, or the evidence still needed. Include the current configuration as a candidate.

## Compare the same work

Use the same held-out requests, traffic mix, acceptance rubric and time window for both paths. Include common, rare, high-cost and critical slices. Pair outcomes by request ID and inspect both newly fixed and newly broken cases. Use task metrics such as field exact match, tool success, grounded answer acceptance or word error rate as appropriate. For moderation-sensitive nodes measure false refusals on legitimate inputs and correct refusals on disallowed inputs separately. Compare timeouts, p95 end-to-end latency and time to first output where it matters. Published benchmarks help select experiments. Only workload evidence supports a quality claim.

- **Cost per accepted result** = total cost of the cohort / accepted outcomes. Count all attempts, failures, retries, tools, fallback calls, allocated serving cost and human rework. Show total spend and acceptance separately. With zero accepted outcomes the ratio is undefined.
- **Monthly savings** = current cost minus proposed cost at the same volume and mix, in one currency. Show assumptions, range, implementation/operating cost and break-even where relevant. Reprice the combined plan in sequence so overlapping improvements do not spend the same saving twice.
- **Cascade** = first attempt + decision cost + escalation rate × fallback cost, per incoming task, before dividing by acceptance. **Self-hosting break-even volume** = fixed cost / (API cost per accepted result − variable local cost per accepted result). A non-positive denominator gives no volume break-even under those assumptions.

Use paired counts, sample sizes and an uncertainty interval where the decision hinges on a small difference. A failed critical floor rules out rollout even when aggregate quality looks flat. Missing evidence makes an option a pilot with a cost cap and a decision rule. Keep the baseline if nothing cheaper clears the gates.

## Present the plan, then apply the approved items

Lead with the baseline and the largest credible saving. Give each proposal a stable ID and name the node and exact change. Show monthly and per-accepted cost before/after, measured versus estimated inputs, quality by critical slice, latency, confidence, effort, dependencies and rollback. Call out rejected options and unresolved measurements. Show a combined total for compatible items. Ask which IDs the user approves for a pilot or implementation, and wait. A request to find savings or approval to research prices does not authorize pipeline edits.

Apply the approved items to the agreed targets. Preserve the baseline path for rollback. Run the existing tests and paired replay through the normal entry point, then report actual cost, acceptance, critical failures and latency against the gates. Stop or roll back your change if a gate fails. Use a production canary or paid model replay only within its approved scope. Label offline measurements and forecasts clearly, and identify which live metrics will confirm savings once traffic is available.
