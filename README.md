
# The Synchronization Paradox — Research Materials

**Accompanying article:** *Can Society Protocol build a civilization that survives its own mistakes?*

## Research Overview

This repository contains a reproducible computational experiment investigating how network topology and disturbance distribution influence the propagation and containment of systemic failures.

The study explores the relationship between connectivity, failure containment and systemic resilience within the broader discussion of Society Protocol's proposed framework for decentralized coordination.

The repository includes the experimental source code, aggregated results, verification scripts and supporting research figures.

## Repository Contents

- `resilience_stress_test.py` — computational experiment.
- `verify_results.py` — experimental results verification.
- `requirements.txt` — Python dependencies.
- `data/resilience_stress_test.csv` — aggregated experimental results.
- `figures/failure_containment_chart.png` — visualization of experimental findings.
- `figures/hero_concept.png` — conceptual editorial illustration.

## Reproducing the Experiment

### Requirements

- Python 3.10+
- NetworkX

Install the required dependencies:

```bash
python -m pip install -r requirements.txt
```

Run the experiment:

```bash
python resilience_stress_test.py
```

The script generates `resilience_stress_test.csv` in the repository root. The generated results can be compared with the reference dataset stored in `data/resilience_stress_test.csv`.

Verify the results:

```bash
python verify_results.py
```

The experiment uses a deterministic random seed. Reproducibility across different dependency versions should be independently checked.

## Experimental Methodology

The experiment evaluates the propagation of hypothetical failures across networks with different structural configurations.

| Parameter | Configuration |
|---|---|
| Network size | 100 nodes |
| Community structure | Five labelled groups of 20 nodes |
| Edges per graph | 300 undirected edges |
| Network configurations | 5 |
| Graphs per configuration | 20 |
| Total generated graphs | 100 |
| Transmission probabilities | 0.2, 0.3, 0.5 |
| Shock patterns | Localized and dispersed |
| Initially affected nodes | 5 |
| Trials per graph, probability and shock pattern | 100 |
| Total stochastic trials | 60,000 |
| Aggregated result rows | 600 |
| Random seed | 20261118 |

### Network Configurations

Five graph configurations are evaluated using the design parameters `10`, `20`, `60`, `120` and `240`.

The final configuration represents a near-random comparator incorporating a global ring, rather than a modular graph containing exactly 240 cross-community edges.

The actual number of cross-community edges is recorded in the `cross_edges` field.

### Disturbance Patterns

Two initial disturbance patterns are examined:

- **Localized shock:** Five initially affected nodes within a single community.
- **Dispersed shock:** One initially affected node within each of the five communities.

Transmission attempts occur independently along network edges using the specified probabilities. Once affected, a node remains affected for the duration of the simulation.

### Evaluation Metrics

| Metric | Description |
|---|---|
| `cross_edges` | Actual number of edges connecting different communities |
| `mean_failed_pct` | Mean percentage of affected nodes across stochastic trials |
| `collapse_probability` | Proportion of trials in which more than 50 nodes become affected |

## Research Focus

The experiment investigates three interconnected questions:

- How does network topology influence the propagation of disturbances?
- How does the distribution of initial failures affect systemic vulnerability?
- Under what modeled conditions does a localized disturbance develop into a wider systemic failure?

These questions provide a computational perspective on failure containment and resilience in interconnected systems.

## Research Figures

### Failure Containment Analysis

![Failure containment analysis](figures/failure_containment_chart.png)

The chart is generated from the saved experimental results and illustrates the relationship between network configuration, disturbance patterns and simulated failure propagation.

### Conceptual Illustration

![The Synchronization Paradox](figures/hero_concept.png)

An AI-generated editorial illustration representing the research's central conceptual theme. It is not experimental evidence or a depiction of deployed Society Protocol infrastructure.

## Interpretation and Limitations

The experiment is an illustrative network-contagion model intended to explore how network topology and disturbance location influence hypothetical failure propagation.

It is not a Society Protocol implementation, protocol validation or empirical study of real societies.

The model does not establish that synchronization causes systemic failures or that any particular Society Protocol Value Function is unsafe.

The graph configurations differ in their construction as well as their cross-community connectivity. Consequently, the experiment cannot isolate modularity as the sole causal variable.

The model does not incorporate:

- Recovery and adaptation mechanisms.
- Capacity constraints and weighted dependencies.
- Governance and institutional decision-making.
- Society Protocol's Energy mechanism.
- Consensus mechanisms.
- The State Transition Function.
- Real-world human behaviour.

The specified transmission probabilities are modeling assumptions rather than empirically calibrated estimates. All reported results should therefore be interpreted within the conditions and assumptions of the experimental model.

## References

### Society Protocol

- [Society Protocol Whitepaper](https://societyprotocol.io/whitepaper/)
- [Society Protocol Handbook](https://docs.societyprotocol.io/)
- [Society Protocol Value Functions — Re:Distribution](https://societyprotocol.io/articles/re-distribution!/)

### Academic Literature and Supporting Sources

- Acemoglu et al. (2015). [Systemic Risk and Stability in Financial Networks](https://dspace.mit.edu/entities/publication/0886e62d-4696-4f05-8ed3-54b67e739cde).
- Buldyrev et al. (2010). [Catastrophic Cascade of Failures in Interdependent Networks](https://doi.org/10.1038/nature08932).
- Ostrom (2010). [Beyond Markets and States: Polycentric Governance of Complex Economic Systems](https://doi.org/10.1257/aer.100.3.641).
- Microsoft (2024). [Helping Our Customers Through the CrowdStrike Outage](https://blogs.microsoft.com/blog/2024/07/20/helping-our-customers-through-the-crowdstrike-outage/).

## Research Disclosure

The computational experiment, accompanying code and editorial illustrations were developed with AI assistance.

The methodology, source code, experimental parameters and aggregated results are publicly available for independent inspection, reproduction and constructive criticism.

This research is exploratory. Independent human validation and peer review are not claimed.
