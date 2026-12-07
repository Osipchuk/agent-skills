# Price observations

Open the provider's rate card and billing terms, the applicable contract, or the user's authorized offline copy. For quality evidence open the model card, benchmark owner's results or original evaluation report. Record the source version and observation date. On the next audit recheck those sources before quoting current prices. Keep an unavailable rate unknown and say what would verify it.

## Store the snapshot

Use `.claude/agent-cost-audit/prices/YYYYMMDDTHHMMSSZ.json` in the target project. For example, `20261207T132409Z.json` is the snapshot for 13:24:09 UTC. Create a fresh file. If it already exists, append a numeric suffix before `.json`. Keep the full ISO 8601 timestamp inside the file.

In a Git checkout, use `git check-ignore -- <intended-file>` to check the destination and `git ls-files -- .claude/agent-cost-audit` to detect tracked audit data. If the directory is unprotected and the owner has not already decided, offer once to add `/.claude/agent-cost-audit/` to the project's `.gitignore`. Edit it only on approval. Record the owner's explicit choice in the snapshot as `gitignore_offer` (`accepted` or `declined`) and honor it on later audits unless the owner revisits it. An ignore rule applies to untracked files. Tell the owner about any tracked audit data and leave its history and index alone.

The default snapshot can contain public rates and anonymized requirements. Keep private contract prices, internal endpoint names, customer identifiers and deployment topology in a directory approved for private local data, outside version control. If no such destination is approved, save only the public portion and use a neutral label for the private evidence. Never record API keys, tokens, credentials, secret-bearing URLs, raw prompts or contract documents in a snapshot. Report the saved path.

| Field | Contents |
|---|---|
| `checked_at`, `scope`, `coverage` | UTC observation time, safe description of authorized options, catalogs examined, excluded families and unresolved sources |
| `offers[]` | Provider, exact model revision, hosting, region, tier, currency, effective dates when available, source link or safe local reference, verification status |
| `offers[].meters[]` | Amount, billing unit and unit size, discounts, minimums, included usage and context or volume thresholds |
| `offers[].evidence[]` | Task, dataset and language, metric and value, evaluation setup, model revision, date and primary source. Mark evidence missing or incomparable where applicable |

Keep list prices distinct from effective contract rates. Use a dated exchange rate when converting currencies. Meter input, cache reads and writes, output, reasoning, tool fees and modality-specific units as billed. Split overlapping counters such as cached input included in total input. Apply batch or commitment discounts only to eligible traffic.
