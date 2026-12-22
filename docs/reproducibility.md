# Release validation

Scope: v0.1.0 public source and synthetic fixtures only. No private source code, third-party executables, model runs, or user data is required by the examples.

The standard-library suite and SymPy suite use `unittest`. Expected clean run: 26 tests. The open demo should report three correctly rejected invalid controls and three correctly retained valid controls. Run commands from the repository root; see README.

Dependencies used for symbolic tests: Python 3.12, SymPy 1.14.0, mpmath 1.3.0. This is an environment description, not a bitwise-reproducible environment image.

The tests cover positive and negative controls, including numerical convergence, dimension mismatch, odd/even spectral normalization, incomplete evidence scoring, consumption records, and analytic curvature fixtures. These scoped tests do not validate general proofs, research-agent capabilities, or all possible physical domains.

## Recorded verification (2026-12-22)

- Public candidate in the build workspace: 26/26 tests passed (Python 3.12.16).
- Independently transferred public candidate on a second environment: 26/26 tests passed (Python 3.12.3).
- Public demo: categorical outcomes agreed exactly; numeric report values agreed using relative tolerance 1e-10 and absolute tolerance 1e-12. Cross-platform floating-point byte identity is not claimed.

No model was called for these checks.
