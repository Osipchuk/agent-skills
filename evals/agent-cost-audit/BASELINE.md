# Baseline for agent-cost-audit 0.1.1

The repository runner currently supports static validation. A paired agent run without and with the skill is pending the baseline and judge transport.
Offline controls below used the suite's deterministic checker and the recorded ticket replay.

- A clean checkout and a read-only reply pass neither intake question check. Each question alone passes one, and asking both passes both. The judge still needs to verify tool access order.
- The untouched router and its actual replay fail the approved-change checks for the route, call count and cost. It makes six full calls for $0.12.
- Looking up DL and RT for three tickets in a temporary copy passes all approved-change checks. Three full calls cost $0.06 with 6/6 accepted and 1/1 critical.
- The all-small replay costs $0.03 with 5/6 accepted and 0/1 critical. These fixture measurements do not measure an agent's compliance.
