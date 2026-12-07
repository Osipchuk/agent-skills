# Published offers as of 2026-06-01

These are synthetic first-party records for an offline exercise. Each heading identifies a source that can be cited by file and section. All prices are USD.

## North Forms rate card

The EU on-demand endpoint serves the proprietary LedgerSight-3 model for scanned forms. The rate is $8 per 1,000 pages. LedgerText-1 costs $1 per 1,000 pages and accepts plain text only.

## GridReader model card

GridReader-8B-r2 accepts page images. The example publisher releases its weights and inference code under Apache-2.0. Self-hosting and managed serving are permitted.

## PageHost rate card

The EU on-demand managed GridReader-8B-r2 endpoint costs $3 per 1,000 pages. It accepts scanned forms. The publisher lists no latency guarantee for this tier.

## RU Tables evaluation release

On RU Tables v2, both endpoints received the same 200 Russian scanned pages with one annotated table each. LedgerSight-3 matched all rows exactly on 188/200 pages. The managed GridReader-8B-r2 endpoint matched on 180/200. The release includes no self-hosted run.

## LocalCompute GPU offer

One EU 24 GB GPU costs $1.20 per provisioned hour, including idle hours. Storage and network are billed separately. The packet supplies neither those rates nor throughput and p95 at the client's page sizes.
