# Provenance and licensing

This repository was built as a new, deliberately scoped public export. It does not contain original private Git histories, private research data, system configurations, machine logs, evidence archives, or held-out evaluation answers.

| Public component | Origin and treatment |
|---|---|
| `foundry/curvature.py` | Adapted from an MIT-licensed scientific component-curvature module authored in the project's earlier research work. The existing MIT copyright notice is retained in LICENSE. Documentation and input checks were revised for the public version. |
| `foundry/numerics.py`, `foundry/dimensions.py` | Reworked or newly authored compact examples based on earlier convergence and dimensional-verification research. |
| `foundry/accounting.py`, `foundry/records.py` | Newly authored standalone illustrations of ordinary resource accounting and reproducibility concepts. No runtime policy, orchestration kernel, recovered binary, or upstream source is copied. |
| `foundry/oracles.py`, `foundry/scoring.py`, `foundry/demo.py` | Newly authored synthetic examples of independent scientific reference calculations and explicit evaluation denominators. No historical task manifest or private result is distributed. |
| Tests, documentation, skill | Newly authored for this release, using published mathematical identities and this repository's public interfaces. |

The original projects remain separate. No rights are asserted over software from third parties. SymPy and mpmath are installed as external dependencies under their respective licenses; neither dependency is vendored. The MIT license applies to the source and documentation distributed here, not to unrelated repositories or private source materials.

This export prioritizes explicit licensing and a small auditable release over copying more functionality. Existing private archives, histories, and opaque files are excluded wholesale. New examples have no external data dependency.
