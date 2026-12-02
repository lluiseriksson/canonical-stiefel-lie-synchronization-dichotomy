# The Canonical Stiefel–Lie Synchronization Dichotomy

**Complete Resolution of Simply-Connected Real and Quaternionic Stiefel Manifolds ($\mathrm{St}_{\mathbb{R}}(r,d)$, $\mathrm{St}_{\mathbb{H}}(r,d)$, $\mathrm{Sp}(d)$), Complex Stiefel Bounds, and the Exact $\mathrm{SU}(4) \to \mathrm{SU}(5)$ Center-Trap Phase Transition**

Author: **Lluis Eriksson** (Independent Researcher, Östersund, Sweden — `editor@airr.science`)  
Licenses: Manuscript (`CC-BY-4.0`), Code & Lean 4 formalization (`MIT`).

## Main Results

1. **Master Canonical-Metric Conformal-Hessian Identity (Theorem 2.1):** Along the canonical-metric vector fields $Z_X(A) = A - X A^* X \in T_X \mathrm{St}_{\mathbb{F}}(r,d)$ ($\mathbb{F} \in \{\mathbb{R}, \mathbb{C}, \mathbb{H}\}$, Dyson index $\beta \in \{1, 2, 4\}$), the ambient Frobenius-norm penalty $(r - \|M\|_F^2)$ cancels identically:
   $$\sum_\alpha \left.\frac{d^2}{dt^2}\right|_{t=0} \mathrm{Re}\operatorname{tr}\!\big(X_\alpha(t)^* Y_\alpha(t)\big) = \big(2\beta(d - r) + 4(\beta - 2)\big)\Delta + 2\beta \Delta^2 - 4\,\delta_{\beta, 2}\,\big(\mathrm{Im}\operatorname{tr} M\big)^2,$$
   where $M = X^* Y$ and $\Delta = r - \mathrm{Re}\operatorname{tr}(M) = \frac{1}{2}\|X - Y\|_F^2$.
2. **Complete Resolution of Simply-Connected Real & Quaternionic Stiefel Manifolds (Theorem 3.1):**
   - **Real Stiefel ($\beta = 1$):** Closes the entire open gap between Markdahl–Thunberg–Gonçalves (2020, $r \le \frac{2}{3}d - 1$) and the exact topological barrier $r = d - 1$ ($\mathrm{SO}(d)$, $\pi_1 = \mathbb{Z}_2$), proving $\mu_c(\mathrm{St}_{\mathbb{R}}(r, d)) = 0$ for **all $1 \le r \le d - 2$** and all $C^2$ strictly increasing convex interactions $\varphi$ (including Transformer attention $e^{\gamma t}$).
   - **Quaternionic Stiefel & Compact Symplectic Groups ($\beta = 4$):** Quaternion non-commutativity ($\sum_{e \in \{1,i,j,k\}} e u \bar{e} = 4\mathrm{Re}(u)$) annihilates $\mathrm{Im}\operatorname{tr}(M)$ identically, proving $\mu_c(\mathrm{St}_{\mathbb{H}}(r, d)) = 0$ for **all $1 \le r \le d$**, including every compact symplectic Lie group $\mathrm{Sp}(d) = \mathrm{St}_{\mathbb{H}}(d, d)$ ($d \ge 1$).
3. **Complex Stiefel Euclidean-Metric Cauchy–Schwarz Bound (Theorem 3.2):** Substituting $(\mathrm{Re}\operatorname{tr} M)^2 + (\mathrm{Im}\operatorname{tr} M)^2 \le r \|M\|_F^2$ cancels $\|M\|_F^2$ identically, proving $\mu_c(\mathrm{St}_{\mathbb{C}}(r, d)) = 0$ for **all $1 \le r \le \frac{2}{3}d$** (including the boundary $3r = 2d$, e.g., $\mathrm{St}_{\mathbb{C}}(2, 3)$).
4. **Universal Benignness of $\mathrm{SU}(2)$, $\mathrm{SU}(3)$, and Critical Knife-Edge $\mathrm{SU}(4)$ (Theorem 4.1):**
   - **$\mathrm{SU}(3)$:** Exact Steiner-deltoid cone inequality $3 S^2 \le (3 - C)^2$ yields $T_{\mathrm{SU}(3)}(U,V) \ge \frac{2}{3}(3-C) + \frac{4}{9}(3-C)^2 > 0$, proving $\mu_c(\mathrm{SU}(3)) = 0$ on every connected graph.
   - **$\mathrm{SU}(4)$:** Exact 9-term sum-of-squares Book identity proves $T_{\mathrm{SU}(4)}(U,V) \ge 0$ globally with equality iff $U^* V \in \{I_4, \pm i I_4\}$, and every $\mathbb{Z}_4$-center equilibrium is an explicit degenerate cubic saddle (never a local maximum!), so $\mathrm{SU}(4)$ admits **zero spurious local maxima** on every connected graph.
5. **The Sharp $\mathrm{SU}(4) \to \mathrm{SU}(5)$ Center-Trap Phase Transition (Theorem 5.1):** For every $d \ge 5$, every connected graph $G$ on $n \ge 2$ vertices — including the **complete graph $K_n$** — harbors exponentially many ($k^n - (k-1)^n - 1$ modulo $\mathrm{SU}(d)$, with $k = \lfloor (d-1)/4 \rfloor + 1 \ge 2$) strictly stable spurious local maxima in the center $Z(\mathrm{SU}(d)) = \mathbb{Z}_d$ for **every** $C^2$ strictly increasing $\varphi$, proving $\mu_c(\mathrm{SU}(d)) = 1$ for all $d \ge 5$ and refuting the folk heuristic that simple connectivity ($\pi_1 = 0$) ensures benign synchronization.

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
