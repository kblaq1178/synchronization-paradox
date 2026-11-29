# The Synchronization Paradox — Research Materials

**Working article:** *Can Society Protocol build a civilization that survives its own mistakes?*

This repository contains an **illustrative network-contagion experiment**, its aggregated results, and editorial figures. It is **not** a Society Protocol implementation, validation of Society Protocol, or empirical study of real societies.

## Reproduce

Requires Python 3.10+ and NetworkX.

```bash
python -m pip install -r requirements.txt
python resilience_stress_test.py
```

The script writes `resilience_stress_test.csv` in the repository root. Compare it with `data/resilience_stress_test.csv`. Output is deterministic for the documented environment and seed, though results across different dependency versions should be checked.

```bash
python verify_results.py
```

## Experiment

- 100 nodes in five labelled groups of 20; 300 undirected edges per graph.
- Five graph configurations (`design`: 10, 20, 60, 120, 240), 20 graphs per configuration.
- The last configuration is a **near-random comparator with a global ring**, not a modular graph with exactly 240 cross-community edges; its actual number of cross-group edges is recorded in `cross_edges`.
- Two five-node shock patterns: localized within one group; dispersed one per group.
- Independent attempted transmission along graph edges with probabilities 0.2, 0.3, 0.5. Once affected, a node remains affected.
- 100 stochastic trials per graph, probability and shock pattern: **60,000 trials total**, summarized into 600 rows.
- The random seed is `20261118` and is used in the script.
- `mean_failed_pct` represents mean affected nodes out of 100, hence numerically a percentage. `collapse_probability` is the proportion of trials with >50 affected nodes.

## Interpretation and limits

This toy model shows how network topology and disturbance location influence the spread of a hypothetical contagion. It does **not** demonstrate that synchronization causes failures or that any particular Society Protocol Value Function is unsafe. The comparison changes graph construction as well as the cross-group edge count; consequently it cannot isolate modularity as the sole causal variable. It does not model recovery, capacity, weighted dependencies, governance, Energy, consensus, real-world human behaviour, or the State Transition Function. The fixed transmission probabilities are assumptions, not calibrated estimates. Reported percentages are conditional on this model.

## Figures

- `figures/failure_containment_chart.png` — chart based on the saved experimental results.
- `figures/hero_concept.png` — AI-generated editorial illustration, not evidence or a depiction of deployed infrastructure.

## Primary sources

- Society Protocol whitepaper: https://societyprotocol.io/whitepaper/
- Society Protocol handbook: https://docs.societyprotocol.io/
- Society Protocol Value Functions: https://societyprotocol.io/articles/re-distribution!/
- Acemoglu et al. (2015): https://dspace.mit.edu/entities/publication/0886e62d-4696-4f05-8ed3-54b67e739cde
- Buldyrev et al. (2010): https://doi.org/10.1038/nature08932
- Ostrom (2010): https://doi.org/10.1257/aer.100.3.641
- Microsoft CrowdStrike incident (2024): https://blogs.microsoft.com/blog/2024/07/20/helping-our-customers-through-the-crowdstrike-outage/

## Publication disclosure

The experiment and accompanying code were developed with AI assistance. Human review of methodology, results, and interpretation is recommended before publication. No GitHub upload has been performed.
