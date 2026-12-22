# Scientific verification: scope matters

1. Declare the physical or mathematical quantity, conventions, domain, approximations, and numerical tolerances before inspecting results.
2. Identify an independently justified check: analytic limit, units, conservation law, reference solution, or formal proof. Do not equate an isolated test with a universal theorem.
3. Run the check on the candidate and on a deliberately invalid control. Verify it fails appropriately.
4. Preserve the inputs, outcome, checker version, scope, and relevant dependencies. Hashes establish byte identity, not semantic validity.
5. Separate failed checks, unexecuted checks, and unresolved claims. Never promote an ambiguous or unexecuted check to success.

## Numerical convergence

For sufficiently resolved meshes in a truncation-error regime, an order-p scheme can exhibit error proportional to h^p. The toolkit estimates the slope in log(error) versus log(h) and checks adjacent orders as well. It rejects zero errors, repeated/nonpositive mesh widths, mismatched shapes, and nonfinite numeric inputs. A finite set of positive slopes cannot establish a general convergence theorem.

## Dimensions

SI exponents are ordered (kg, m, s, A, K, mol, cd). Exponents are exact rationals. The routines check dimensions only: numerical conversion factors, offset units, tensor semantics, frame assumptions, and physical meaning remain the user's responsibility.

## Component curvature

The Lorentzian examples use (-,+,+,+), c=1, and R^a_bcd = partial_c Gamma^a_db - partial_d Gamma^a_cb + Gamma^a_ce Gamma^e_db - Gamma^a_de Gamma^e_cb. Ricci is R_bd = R^a_bad. For flat FLRW with a(t)=exp(Ht), R=12 H^2; for a=t^p, R=6(2p^2-p)/t^2 on t>0. The sphere fixture uses a Riemannian two-dimensional metric. Coordinate charts must be invertible on the stated domain; the component code does not prove global chart validity. Only trusted, in-process SymPy matrices and expressions are accepted; never parse untrusted strings as symbolic code.

The direct Ricci and Riemann-contraction checks share a Christoffel implementation and therefore are not fully independent. Analytic expected values and coordinate-transformation checks provide complementary evidence, but cannot catch every shared bug.

## Independent numeric oracles

The synthetic periodogram uses the rectangular-window DFT of real, uniformly sampled data with no detrending and a one-sided density in 1/Hz times signal squared. Interior positive-frequency bins get factor two; DC and the even-length Nyquist bin do not. Integrated density (sum times fs/N) equals the time-domain mean square, up to roundoff. This relation alone checks total power, not spectral shape, so tests also check known Fourier modes. Polynomial integration uses a closed antiderivative on a finite oriented interval; cancellation/overflow for extreme inputs is outside its validated domain.

## Resource and record accounting

Reported measured usage is not an estimate of total research cost if measurements are missing. Estimated and unknown observations are deliberately separate. A within-limit result refers only to recorded observations; this module is neither a billing interface nor an enforcement layer.
