# Market coverage and self-hosting

## When wider research is authorized

Use a finite list of provider catalogs for this audit. Include the current provider, major commercial APIs serving the required modality and region, and relevant managed open models. Consider regional providers for language or residency needs. Include self-hosting when allowed and feasible. Record the catalogs and the cutoff date. A new reseller is worth adding when its region, terms, performance or price could change the decision.

Filter published, current offerings by the node's hard requirements before collecting detailed prices. Keep a dated row for every qualifying major model/version in those catalogs. Group identical serving terms and record material differences by region, endpoint and tier. Keep open-source licenses, open-weight terms and third-party hosting terms distinct.

Stop when each priority node has its baseline and either a priced candidate or a documented exclusion or evidence gap for each relevant serving option. Record the remaining coverage instead of repeatedly expanding the provider list. Compare benchmarks only when the task, language, metric and setup are comparable. Workload replay decides whether a candidate passes.

## When a self-hosted deployment is in scope

Price a concrete configuration at the required context lengths, throughput and p95. Count peak replicas, idle hours, GPU rental or depreciation, storage, network and operations. Quantization or batching saves money when it reduces billed capacity while meeting quality and latency requirements.

Monthly break-even volume = monthly fixed cost ÷ (API cost per accepted result − variable local cost per accepted result). A positive denominator and enough serving capacity are prerequisites. Recalculate for additional replicas or a change in hardware tier. Without local measurements, show the missing throughput, utilization and quality measurements and propose a bounded pilot.
