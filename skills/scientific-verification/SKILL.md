---
name: scientific-verification
description: Use when reviewing a mathematical, numerical, or computational-science result for explicit assumptions, independent checks, and reproducible evidence.
---

1. Record the quantity and claim, conventions, domain, initial/boundary conditions, numerical tolerances, and expected known limits.
2. Select independent checks with appropriate scope. Do not use a candidate's own output as its only reference.
3. Prefer exact arithmetic for dimensions, analytic limits for scientific claims, and refinement tests for numerical order. Preserve both passing and failing results.
4. Where this repository is available, use the bounded APIs described in its README and methodology. The open demo is a test of these checkers, not a guarantee for a new scientific result.
5. Keep unexecuted or inconclusive checks distinct from verified findings. Provide artifact references and known limitations. Do not edit research originals without permission.

Output: claim, assumptions, check performed, observed result, reference/expected result, limitations, and next verification if needed.
