# Public evaluation protocol

The included fixtures are open, synthetic and deterministic. A positive label means a known invalid candidate; a positive prediction means the specified checker rejects it. The two valid/invalid categories must not be confused with model confidence.

- Numerical: compare a fourth-order RK method and a first-order method mislabelled as fourth-order.
- Dimensional: correct rate/rate versus dimensionally incorrect rate/time normalization.
- Spectral: correct odd-length last-bin weighting versus a factor-of-two error.

The reference set is frozen by the source of `foundry.demo`. Tests deliberately check correct cases and incorrect variants. Additional unit tests cover malformed records, nonfinite data, missing and abstained predictions, shape mismatches, and analytical symbolic curvature.

Confusion matrices are only valid for the declared reference set. Unknown case IDs are rejected for separate adjudication. Missing and abstained cases are counted separately; reporting only classified cases can hide inadequate coverage.

For a future controlled agent evaluation, prespecify reference tasks and outcomes, keep held-out reference answers outside worker context, use fresh comparable sessions and equivalent tools/budget, and independently verify repairs and collateral regressions. Use task bundles as the independent analysis units, not repeated defect opportunities within one bundle. Report unresolved and unexpected findings explicitly.

The repository does not distribute a held-out task bank, execute model calls, or establish a measured treatment effect.
