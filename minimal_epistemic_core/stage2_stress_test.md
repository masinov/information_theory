# Stage 2 Stress Test Report — Semantic Contract (v1)

**Contract tested:** `minimal_epistemic_core/semantic_contract.md`
**Formal verifier:** `minimal_epistemic_core/formal/verify_contract.py` (all checks passed)

---

## 1. Formal Axiom & Structural Fork Results (`verify_contract.py`)

Exhaustive search over all binary relations on finite domains of size $n = 1, 2, 3, 4$ ($66{,}066$ total relations checked):

- **Branch 1 (Foundational / Acyclic):** Every irreflexive and transitive relation is strictly asymmetric and acyclic (0 violations across all sizes: 1, 3, 19, 219 models for $n = 1..4$).
- **Incompatibility Theorem:** Irreflexivity + Transitivity + any cycle of length $\ge 2$ has **0 models** (unsatisfiable).
- **Branch 2 (Holistic / Dialectical / Mutual):** Irreflexive, non-symmetric, non-transitive relations with mutual pairs (2-cycles) exist from $n \ge 2$ (1, 37, 3367 models for $n = 2..4$); strictly asymmetric 3-cycles exist from $n \ge 3$ (2, 186 models for $n = 3..4$).

---

## 2. Concrete Realization & Adversarial Stress Tests

### Case 1 (Causal, Minimal, Zero Pre-Bounded Objects/Memory): Bimetallic Thermocouple (Seebeck Effect)
- **Setup:** Two wires of different metals joined into a closed loop; two local thermal conditions $a$ and $b$ at the two junctions differ in temperature ($\delta_1$). An electrical current condition $q_1$ holds in the loop.
- **Checks:**
  - *Contrast-dependence:* Passes. If both junctions sit at the same temperature (however hot), no current flows; $q_1$ holds strictly in virtue of the difference $K_1$, not either junction's temperature alone.
  - *No memory / no hidden "tilted":* Passes. Steady-state current holds co-actually without reference to any earlier state.
  - *No pre-bounded macroscopic objects:* Passes. Terms $a, b$ are local thermal determinations at the junctions.
  - *(A4) Non-pleonasm:* Passes. Electrical current is independently characterizable from temperature difference.
  - *(A5) Partiality:* Passes. Current also depends on the closed bimetallic loop's conductivity and material properties.

### Case 2 (Constitutive, Non-Pleonastic, Pseudo-Reflexive): Euclidean Triangle Median
- **Setup:** Inside a Euclidean triangle $W$, two adjacent sides $AC$ and $BC$ differ in length ($K = \langle a, \text{length}, b\rangle_W$). The median $m$ from apex $C$ to the midpoint $M$ of base $AB$ meets $AB$ obliquely ($q$: forming an acute angle on one side and an obtuse angle on the other).
- **Algebraic verification:** With $A=(-d,0)$, $B=(d,0)$, $M=(0,0)$, $C=(x,y)$ ($d>0, y\neq 0$), we have $b^2 - a^2 = 4dx$ and $MC \cdot AB = 2dx$. Thus $MC \not\perp AB \iff x \neq 0 \iff a \neq b$.
- **Checks:**
  - *Non-causal & non-temporal:* Passes. Zero causation, transfer, or time.
  - *Contrast-dependence:* Passes. Equal scaling of both sides leaves $m \perp AB$; obliqueness holds strictly in virtue of $a \neq b$.
  - *(A4) Non-pleonasm:* Passes. Angular obliqueness of median to base is independently characterizable from side-length difference, and does *not* hold automatically of any two unequal line segments not joined in a triangle. Does **not** collapse (C) into (D).
  - *No hidden modal/memory wording:* Phrased positively ("meets the base at an acute angle on one side and an obtuse angle on the other"), referencing only co-actual segments in $W$.
  - *Pseudo-reflexivity & 4B compatibility:* Passes. Both $K$ and $q$ belong to $W$ with $q \neq K$; valid under either an asymmetric grounding reading or a mutual geometric co-determination reading (4B).

### Case 3 (Well-Typed 2B Chaining — Zero Memory, Zero Pre-Formed Bearers)
- **Setup:** Extending Case 1: local current condition $q_1$ (in wire 1) sits co-actually beside a distinct current condition $q_1'$ (stillness in an adjacent reference wire 2). By Decision 2B, $q_1$ and $q_1'$ directly form a new contrast $K_2 = \langle q_1, \text{current}, q_1'\rangle$. A local magnetic torque condition $q_2$ (on a compass needle between the wires) holds in virtue of $K_2$ ($q_2 \prec K_2$).
- **Checks:** Passes with zero type coercion, zero memory/time, and zero pre-formed bearer objects.

### Case 4 (Holistic / Mutual Co-Determination under 4B)
- **Setup:** A closed structural web (e.g., minimal Saussurean phonological/functional system) in which determination $c$ holds partly in virtue of contrast $K_{ab}$ while $a$ holds partly in virtue of contrast $K_{cd}$, with non-transitive direct dependence.
- **Checks:** Passes (A1)–(A5) with zero self-loops, confirming the core does not secretly presuppose foundationalism.

### Case 5 (Adversarial Collapse Attempts — All Rejected)
1. **Pleonastic restatement** ($q = \text{"}W\text{ is non-uniform in }\delta\text{"}$): Rejected by **(A4)**.
2. **Bare propositional entailment** ($q = \text{"}K \lor P\text{"}$): Rejected by **(A4)**.
3. **Direct self-registration** ($x \prec x$): Rejected by **(A2)** and **(A4)**.
4. **Single-term dependence** (thermal radiation of hot junction $a$ alone, invariant to $b$): Rejected by contrast-dependence in **(C)**.
5. **Modal alternative** (actual $a$ vs. unactualized $b$): Rejected by actualism / **(A1)**.

---

## Verdict

All six semantic invariants pass both formally (`verify_contract.py`) and conceptually. Ready to proceed to **Stage 3 (Argumentative Spine)**.
