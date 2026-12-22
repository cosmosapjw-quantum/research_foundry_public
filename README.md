# Research Foundry Public

A small, offline research toolkit for scientific verification and reproducible evaluation, maintained by Jiwon Park. The project is a release-cleared subset and reimplementation of earlier research-software work; it is **not** a complete research agent.

A model, human, or conventional program can propose a solution. These tools help distinguish a checked result from an assertion, within an explicitly declared scope.

## What is available

| Component | Scope |
|---|---|
| `foundry.numerics` | Convergence order against exact solutions; scalar and flat-vector error norms |
| `foundry.dimensions` | Exact SI dimension-vector arithmetic |
| `foundry.curvature` | Symbolic component curvature, with fixed conventions and analytic fixtures |
| `foundry.oracles` | Synthetic polynomial-integral and spectral-energy controls |
| `foundry.accounting` | Measured, estimated, and unknown resource accounting |
| `foundry.records` | Bounded, content-addressed result records |
| `foundry.scoring` | Confusion matrix with explicit missing and abstained cases |
| `skills/scientific-verification/SKILL.md` | Portable scientific verification workflow |

These interfaces are deliberately limited: there is no autonomous model dispatch, account access, execution policy, or pre-trained model. No evaluation of an LLM is implied by passing the tests.

## Reproduce the public examples

Python 3.12 was used for release validation. The non-symbolic tools use the Python standard library.

```bash
python -m unittest discover -s tests -p test_foundry.py -v
python -m foundry.demo
```

For the symbolic tests, install the pinned runtime dependencies in a virtual environment:

```bash
python -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
```

The demo contains three known-good controls and three deliberately wrong variants. The expected result is TP=3, TN=3, FP=0, FN=0 with no abstentions or missing cases. This is a deterministic open fixture sanity check, not a hidden benchmark, an estimate of scientific false-positive rates, or evidence that a harness improves LLM performance. See [the evaluation protocol](docs/evaluation.md).

## Research context

The earlier [Physmath research and coding harnesses](https://github.com/cosmosapjw-quantum/Physmath-harness-marketplace) and [REIN research preview](https://github.com/cosmosapjw-quantum/rein_preview) describe related research infrastructure and methodological questions. This repository releases only bounded, general-purpose verification examples and stable interfaces that can be evaluated independently.

See [provenance and licensing](PROVENANCE.md), [scientific conventions and limitations](docs/methodology.md), and [release validation](docs/reproducibility.md).

MIT licensed; see LICENSE. Methodological documentation and release packaging were prepared with AI assistance from the author's research work. This is research software and is not a peer-reviewed efficacy report.
