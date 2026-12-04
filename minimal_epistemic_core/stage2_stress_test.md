# Formal & Stress-Test Verification Report — The Minimal Structure of Appearing (v4)

**Contract tested:** `minimal_epistemic_core/semantic_contract.md` (v4)
**Formal verifier:** `minimal_epistemic_core/formal/verify_contract.py` (all checks passed)

---

## 1. Exhaustive 4B Structural Fork Verification (`n = 1..4`, 66,066 relations)

- **Branch 1 (Foundational / Acyclic):** Every irreflexive and transitive relation on a finite domain is strictly asymmetric and acyclic (0 violations across $n = 1..4$: 1, 3, 19, 219 models).
- **Incompatibility Theorem:** Irreflexivity + Transitivity + any cycle of length $\ge 2$ has **0 models** (unsatisfiable).
- **Branch 2 (Holistic / Dialectical / Mutual):** Irreflexive, non-symmetric, non-transitive relations with mutual pairs (2-cycles) exist from $n \ge 2$ (1, 37, 3367 models for $n = 2..4$).
- **Asymmetric 3-Cycles:** Irreflexive, strictly asymmetric relations can still contain 3-step cycles when transitivity is absent (2 models at $n = 3$, 186 models at $n = 4$)—verifying §4's claim that a bare asymmetric relation among loci falls short of a full strict order.

---

## 2. Homogeneous $H \times H$ Abstract Typed-Model & Adversarial Checks

Consistent with double bracketing (setting aside both knowing subjects and external things-in-themselves), non-vacuity and type soundness are verified directly on abstract models over $H = \text{Conditions} \cup \text{Contrasts}$ without borrowing physical apparatus:

- **Invariant 1 (Non-triviality):** Model `M1` verifies an actual contrast $K_1$ holding completely unregistered.
- **Invariant 2 (Independence):** Model `M2` verifies an actual condition $q_{\text{free}}$ registering no contrast.
- **Invariant 3 (2B Co-Actual Chaining & $H \times H$ Transitivity):** Model `M3` verifies a transitive chain $q_2 \prec K_2 \prec q_1 \prec K_1$ cleanly typed over $H \times H$ without bearer-objects or memory.
- **Differentiated Self-Registration:** Model `M4` verifies a single whole/totality $W$ registering an internal contrast $K_{\text{internal}}$ via a distinct internal determination $q_{\text{distinct}} \neq K_{\text{internal}}$.
- **4B Branch 2 (Homogeneous Mutual Dependence):** Model `M5` verifies simultaneous $q \prec K$ and $K \prec q$ (non-transitive direct dependence on $H \times H$) with zero self-loops.
- **Adversarial Rejections (all 4 rejected cleanly):**
  - Analytic restatement (*"$W$ is non-uniform in $\delta$"*): rejected by **(A4)**.
  - Direct self-loop on $H$ ($K_1 \prec K_1$): rejected by **(A2)**.
  - Single-term dependence (unaffected by second term): rejected by contrast-dependence in **(C)**.
  - Unactualized modal term: rejected by actuality / **(A1)**.

---

## 3. Hole 1 Formal Limit Theorems (Boundary Between Layer 1 and Layer 2)

- **Theorem H1 (Likeness Indistinguishability):** Verified mechanically on `M1` ($a, b$ alike in $\delta_1$) vs. `M2` ($a, b$ differ in $\delta_1$, unregistered). Both models are valid Layer 1 structures with **identical** registered subgraphs (`Reg(M1) == Reg(M2)`), proving pure Layer 1 positive registration cannot witness underlying likeness $\neg\,\text{Diff}_{\delta_1}(a, b)$. Verified that **Escape A** (exhaustive sensitivity for $\delta_1$) and **Escape B** (direct agreement primitive) each accept `M1` and reject `M2`.
- **Theorem H2 (Symmetry Breaking for Relative Structural Position):** Exact automorphism counts verified:
  - Single 2-node contrast $\{a, b\}_{\delta_1}$: $|\text{Aut}| = 2$ ($a \leftrightarrow b$ indistinguishable).
  - Complete 3-node contrast triangle in $\delta_1$: $|\text{Aut}| = 6$ (all permutations indistinguishable).
  - Asymmetric 4-node multi-respect / registration web: $|\text{Aut}| = 1$ (trivial automorphism group $\implies$ every actual condition occupies a unique structural position using Layer 1 alone).
