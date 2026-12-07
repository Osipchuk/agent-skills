# Opportunities and calculations

For each node, start with the result its caller actually uses. Record a plausible change, a reason to keep the current path or the measurement that would decide. Spend the detailed replay budget on the priority nodes.

- **Replace or remove a call.** Try arithmetic, schema validation, lookups, parsing, an index or a conventional classifier. For scans, test the text layer, OCR or a crop, accounting for retries on difficult layouts. Preserve a fallback for ambiguous inputs.
- **Reuse completed work.** Key cached results and tool reads by access scope, input, handler/model version, schema and freshness. Invalidate after writes, coalesce concurrent misses and re-embed only changed chunks.
- **Stop repeats.** Retry only the failed step, preserve completed batch items and make side effects idempotent. Inspect SDK and application retries, repeated searches, fan-out and loops. Reserve a shared per-run budget before parallel branches start.
- **Reduce paid context and output.** Trim tool payloads and tool lists, tune retrieval depth and skip irrelevant retrieval. Summarize history when future reuse pays for it. Measure stable-prefix hits, writes and expiry. Shorter output limits can add retries or leave reasoning charges unchanged.
- **Route or reschedule.** Batch work that meets its deadline. Route easy cases before calling, or escalate after a reliable check. Include router, judge and fallback costs. For stable high volume, amortize distillation data, evaluation and retraining over accepted results.
- **Reduce evaluation cost.** Replay recorded outputs for parser tests, check objective properties in code, and sample semantic judging. Verify the final candidate on its intended model under the user's evaluation permissions.

## Compare costs on the same cohort

| Measure | Calculation |
|---|---|
| Cost per accepted outcome | All cohort costs ÷ accepted outcomes. Include failed attempts, tools, retries, fallbacks, serving and human rework. Show total spend and acceptance separately. With zero accepted, the ratio is undefined. |
| Net monthly savings | Baseline minus proposed monthly cost at the same volume and traffic mix. Include recurring overhead. Show one-time implementation cost, break-even period and a range for uncertain inputs. Reprice combined changes in sequence. |
| Cascade cost per incoming task | First attempt + decision cost + escalation probability × fallback cost. Include any human review and divide cohort spend by actual accepted outcomes before comparing paths. |

Choose task-specific quality measures such as field exact match, tool success, grounded-answer acceptance or word error rate. Inspect paired fixes and regressions, especially new false refusals or errors in critical cases. Compare end-to-end p95 and time to first output where relevant. If the owner has no tolerance yet, use the baseline as a provisional floor and report uncertainty.
