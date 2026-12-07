---
name: agent-cost-audit
description: >-
  Audit the cost of a working AI agent or generative pipeline. Use when someone asks to lower inference spend, find redundant model calls, compare model routing or self-hosting for their workload, or make an agent cheaper while preserving quality («удешевить пайплайн», «снизить расходы на LLM»). Do not trigger for a standalone model price lookup, a general model leaderboard, or a cloud bill unrelated to a model workflow.
version: 0.1.1
---

# Agent cost audit

Find ways to lower the cost of an accepted outcome while protecting the cases where an error matters most.

## Establish scope before accessing anything

In the user's language, ask both questions together and wait before reading the project, a saved snapshot or a provider catalog.

1. Which providers and deployments serve this pipeline today, including gateways and self-hosted models?
2. May I research other providers' public rates and task benchmarks, including open models? Which providers or regions are in or out?

Use answers already given for this audit. Ask only for missing information. If deployments are unknown, offer local discovery and confirm what you find. If outside research is declined, stay with existing deployments and workflow changes. Public research, sending workload data, paid inference and switching traffic are separate permissions.

## Map all nodes and prioritize the investigation

Trace interactive and background entry points to the actual model endpoints. Include routers, tools with model calls, parallel workers, retries, fallbacks, judges, indexing and multimodal jobs. For each node record its location, consumer, purpose, input/output, traffic, billed units, latency, baseline cost and consequence of failure. Identify work a lookup, code or a conventional model might handle.

Reconcile one representative period to the bill. Show unattributed spend separately. Screen every identified node for opportunities. For detailed pricing and replay, take all critical nodes, then the largest remaining spenders until the selected nodes cover 90% of the in-scope bill by default. Honor a different coverage target or a request for exhaustive review. Report the covered amount, tail and gaps. If billing is incomplete, label estimates and explain what would establish coverage.

## Price feasible alternatives

Set the acceptance rule, critical-slice floors, latency limits and hard requirements for each priority node. Include modality, language, tool/schema support, context, data location, license and moderation behavior. Price the baseline and the current major alternatives that meet these requirements within the authorized catalogs. Keep unknown capabilities visible as evidence gaps.

Save dated rates, source units and task benchmark provenance in the target project's audit directory. Preserve earlier snapshots. Keep credentials out and use an approved private destination for sensitive terms or deployment details. Use the snapshot format and storage rules when pricing. [Prices and snapshots](references/prices.md)

Consult the market and hosting guide only for authorized outside research or an in-scope self-hosted option. It defines which catalogs to cover and how to compare GPU capacity with the API. [Market coverage and hosting](references/market-and-hosting.md)

## Compare on matched work

Check removal, reuse, retries, context size, routing and batching against each node's consumer and constraints. Use the relevant cost calculations to rank the credible changes. [Opportunities and calculations](references/opportunities.md)

Replay the same held-out requests through both paths with the same traffic mix. Pair outcomes by request ID and inspect new errors and fixes by critical slice. Compare task acceptance, appropriate refusals and false refusals on legitimate inputs, timeouts and end-to-end p95. Report sample sizes and uncertainty. Use published metrics to shortlist candidates and workload evidence to judge quality. A failed critical threshold rules out rollout. A candidate lacking evidence belongs in a bounded pilot.

## Get approval and verify the change

Give each option an ID, node and exact change. Show monthly and per-accepted cost before and after, quality, latency, effort, dependencies and rollback. Distinguish measurements from forecasts. Reprice the combined plan to account for overlapping savings. Show the baseline when every cheaper option fails.

Ask which IDs the user approves for a pilot or implementation and wait before editing the pipeline. Apply only those items. Run existing checks and a paired replay through the normal entry point. Report actual calls, cost, acceptance, critical errors and latency. Stop or roll back the approved change if a gate fails. State what production traffic still needs to confirm.
