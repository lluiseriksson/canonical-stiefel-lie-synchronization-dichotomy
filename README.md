# The Canonical Stiefel–Lie Synchronization Dichotomy

**Nonlinear Real and Quaternionic Stiefel Benignness ($\mathrm{St}_{\mathbb{R}}$, $\mathrm{St}_{\mathbb{H}}$, $\mathrm{Sp}(d)$), Complex Stiefel Bounds, and the Exact $\mathrm{SU}(4) \to \mathrm{SU}(5)$ Center-Trap Phase Transition**

Author: **Lluis Eriksson** (Independent Researcher, Östersund, Sweden — `editor@airr.science`)  
Licenses: Manuscript (`CC-BY-4.0`), Code & Lean 4 formalization (`MIT`).

## Main Results

1. **Master Canonical-Metric Conformal-Hessian Identity (Theorem 2.3):** Along the canonical-metric vector fields $Z_X(A) = A - X A^* X \in T_X \mathrm{St}_{\mathbb{F}}(r,d)$ ($\mathbb{F} \in \{\mathbb{R}, \mathbb{C}, \mathbb{H}\}$, Dyson index $\beta \in \{1, 2, 4\}$), the ambient Frobenius-norm penalty $(r - \|M\|_F^2)$ cancels identically:
   $$\sum_\alpha \left.\frac{d^2}{dt^2}\right|_{t=0} \mathrm{Re}\operatorname{tr}\!\big(X_\alpha(t)^* Y_\alpha(t)\big) = \big(2\beta(d - r) + 4(\beta - 2)\big)\Delta + 2\beta \Delta^2 - 4\,\delta_{\beta, 2}\,\big(\mathrm{Im}\operatorname{tr} M\big)^2,$$
   where $M = X^* Y$ and $\Delta = r - \mathrm{Re}\operatorname{tr}(M) = \frac{1}{2}\|X - Y\|_F^2$.
2. **Nonlinear $\mathrm{St}_{\mathbb{R}}(r,d)$ Benignness ($r\le d-2$) and Universal $\mathrm{St}_{\mathbb{H}}(r,d)$, $\mathrm{Sp}(d)$ Synchronization (Theorem 3.1):**
   - **Real Stiefel ($\beta = 1$):** Extends McRae–Boumal (2024, linear coupling) and Markdahl–Thunberg–Gonçalves (2020, $r \le \frac{2}{3}d-1$) to **all $C^2$ strictly increasing convex nonlinear interactions $\varphi$** (including Transformer attention $e^{\gamma t}$) across all $1 \le r \le d - 2$ via a five-line canonical-metric proof with an explicit linear+quartic escape bound.
   - **Quaternionic Stiefel & Compact Symplectic Groups ($\beta = 4$):** Quaternion non-commutativity ($\sum_{e \in \{1,i,j,k\}} e u \bar{e} = 4\mathrm{Re}(u)$) annihilates $\mathrm{Im}\operatorname{tr}(M)$ identically, proving $\mu_c^{\mathrm{strict}}(\mathrm{St}_{\mathbb{H}}(r, d)) = \mu_c^{\mathrm{strict}}(\mathrm{Sp}(d)) = 0$ for **all $1 \le r \le d$** ($d \ge 1$).
3. **Complex Stiefel Cauchy–Schwarz Bound and Dense $\mathrm{U}(d)$ Lower Bound (Theorem 3.3 & Proposition 3.4):** Substituting $(\mathrm{Re}\operatorname{tr} M)^2 + (\mathrm{Im}\operatorname{tr} M)^2 \le r \|M\|_F^2$ cancels $\|M\|_F^2$ identically, proving $\mu_c^{\mathrm{strict}}(\mathrm{St}_{\mathbb{C}}(r, d)) = 0$ for **all $1 \le r \le \frac{2}{3}d$** (including $3r = 2d$); at $r=d$, the dense blow-up $C_5[K_m]$ certifies $\mu_c^{\mathrm{loc}}(\mathrm{U}(d)) \ge \frac{3}{5}$ for all $d \ge 1$.
4. **Strict-Saddle Benignness of $\mathrm{SU}(2)$, $\mathrm{SU}(3)$, and Critical Knife-Edge $\mathrm{SU}(4)$ (Theorem 4.2):**
   - **$\mathrm{SU}(3)$:** Exact Steiner-deltoid cone inequality $3 S^2 \le (3 - C)^2$ yields $T_{\mathrm{SU}(3)}(U,V) \ge \frac{2}{3}(3-C) + \frac{4}{9}(3-C)^2 > 0$, proving $\mu_c^{\mathrm{strict}}(\mathrm{SU}(3)) = 0$.
   - **$\mathrm{SU}(4)$:** Exact 9-term sum-of-squares identity proves $T_{\mathrm{SU}(4)}(U,V) \ge 0$ globally with equality iff $U^* V \in \{I_4, \pm i I_4\}$, and every $\mathbb{Z}_4$-center equilibrium is an explicit degenerate cubic saddle (requiring only $\varphi \in C^1$, $\varphi' > 0$), proving $\mu_c^{\mathrm{loc}}(\mathrm{SU}(4)) = 0$ while $\mu_c^{\mathrm{strict}}(\mathrm{SU}(4)) = 1$.
5. **The Sharp $\mathrm{SU}(4) \to \mathrm{SU}(5)$ Center-Trap Phase Transition (Theorem 5.1):** For every $d \ge 5$, every connected graph $G$ on $n \ge 2$ vertices — including the **complete graph $K_n$** — harbors $k^n - (k-1)^n - 1$ distinct strictly stable spurious local-maximum orbits in $Z(\mathrm{SU}(d)) = \mathbb{Z}_d$ ($k = \lfloor (d-1)/4 \rfloor + 1 \ge 2$) for **every** $C^2$ strictly increasing $\varphi$, proving $\mu_c^{\mathrm{loc}}(\mathrm{SU}(d)) = 1$ for all $d \ge 5$.

## Reproducibility

```bash
# 1. Zero-float AST-audited Python + SymPy suite & pytest
python -W error scripts/verify_canonical_stiefel_lie_sync.py
pytest -q

# 2. Standalone zero-Mathlib Lean 4.36.0 formalization & axiom audit
cd lean
lean -DwarningAsError=true -o CanonicalStiefelLieSync.olean CanonicalStiefelLieSync.lean
LEAN_PATH=. lean -DwarningAsError=true AuditAxioms.lean
```
