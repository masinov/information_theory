# Semantic Contract — The Minimal Structure of Appearing (Frozen v4)

This document is the single semantic source of truth for *The Minimal Structure of Appearing: Differentiation, Receptive Dependence, and Registration* (`latex/epistemic_core.tex`). Every definition, claim, and prose section must conform to this contract and pass all six invariants in Section 5.

**Language Principle:** Prefer plain, non-pedantic language when possible, never sacrifice precision or unambiguity for it, and define any sharp technical term cleanly on first use.

---

## 0. Philosophical Posture: Double Bracketing & Downstream Targets

The core **brackets** (sets aside without denying) **both** classical starting points:
1. **No pre-formed knowing subject** (no conscious ego, concepts, memory, language, or representations).
2. **No pre-assumed things-in-themselves** (no assumption of a mind-independent external physical world of bounded objects lying *behind* appearing from which appearances causally emerge).

Both *subjecthood* and *thinghood*—including the distinction between what appears and an independent reality behind it—are **downstream constructions**, not premises of the core. Accordingly, the paper does **not** claim premature worked realizations in physics, mathematics, or human perception; those domains are marked explicitly as **downstream targets** to be reached only after the necessary bridges (individuation, order, retention, thinghood, subjectivity) are built. Formal consistency and non-emptiness are established directly at the abstract level (`formal/verify_contract.py`), without borrowing empirical apparatus.

---

## 1. Primitive Sorts and Typed Grammar (Unified Ontology — Decision 2B)

| Sort | Symbol | Elucidation |
|---|---|---|
| **Condition** *(actual determination / term)* | $a, b, q, q'$ | Any actual determination, prior to bounded objects or enduring bearers. Every actual condition is directly eligible to serve as a **term** of a contrast. *"Actual"* is deliberately thin (carries no realist thing-in-itself freight): it simply marks that a determination holds. *"Possible"* and *"virtual"* enter downstream only as higher-level attributes/roles of actual organized structures. |
| **Respect** | $\delta, \delta'$ | A dimension or way in which two actual conditions differ. |
| **Field** | $F, R, W$ | The scope of actual determinations under consideration (introduced explicitly in §2—never used undefined in Abstract/§1, and never replaced with *"thing"*). Marks scope of inquiry only. |
| **Contrast** | $K, K'$ | An actual difference between two actual conditions $a, b$ within a field $F$ in a respect $\delta$, individuated by the unordered pair $\{a, b\}$ and $\delta$. |
| **Actual Holding** | $H$ | The unified domain of all actual holdings, $H = \text{Conditions} \cup \text{Contrasts}$, over which the general dependence relation $\prec$ is typed. |

### Relations and Typing

1. **Bearing (`bears`):** A field $F$ *bears* a contrast $K$ whenever $F$ contains two actual conditions $a, b$ that differ in respect $\delta$.
   - *Uniform scopes:* Within a completely uniform scope $F$, no contrast is borne and nothing appears within $F$; a uniform determination enters a contrast only within a wider scope containing another actual determination differing from it.
   - *Totality:* If $F$ is the totality of what is actual, nothing lies beside it; whatever appears of the totality involves contrasts internal to it. An utterly uniform totality may exist without anything of it appearing.
2. **Articulation (`specifies` / `realizes`):** An *articulation* $\langle a, \delta, b\rangle_F$ is an account's specification naming two terms and a respect within $F$. It is *realized* iff $a$ and $b$ are actual conditions in $F$ differing in $\delta$. Order of writing, labels, and grouping belong strictly to the articulation.
   - *Target-attribution (Methodological Scope):* Differences that hold, wholly or partly, because of the account's act of articulating them (such as notational left-to-right order) belong to the articulation and are excluded. Selecting a respect $\delta$ is permitted provided $a$ and $b$ differ in $\delta$ independently of that selection.
3. **Dependence (`holds, at least partly, in virtue of`, written $x \prec y$):** A homogeneous binary explanatory or constitutive relation on all actual holdings ($H \times H$, where $H = \text{Conditions} \cup \text{Contrasts}$). Because $\prec$ ranges over all actual holdings (e.g., a condition depending on a contrast $q \prec K$, a contrast depending on its terms or another condition $K \prec q$, or chained dependences $q_2 \prec K_2 \prec q_1 \prec K_1$), non-symmetry, irreflexivity, mutual dependence, and transitivity are all cleanly well-typed. **Receptive dependence** in registration is the specific case where a distinct actual condition $q$ holds in virtue of an actual contrast $K$ ($q \prec K$).

### Well-Typed Co-Actual Chaining (Decision 2B)

A single condition $q$ holding in virtue of $K$ is not itself a contrast and does not appear merely by holding. Because actual conditions are directly eligible to serve as terms of contrasts, $q$ can enter a further contrast $K_2 = \langle q, \delta', q'\rangle_{F'}$ directly with another co-actual condition $q'$ differing from it in $\delta'$, which a further distinct condition $q_2$ may register in turn ($q_2 \prec K_2$)—requiring no memory, temporal succession, or pre-bounded bearer objects.

---

## 2. Axioms of Dependence ($x \prec y$ on $H \times H$)

Dependence ("holds, at least partly, in virtue of") is taken as an elucidated primitive on $H \times H$ governed by five object-level conditions plus one explicit structural fork:

- **(A1) Factivity:** If $x \prec y$, then both $x$ and $y$ actually hold (untensed).
- **(A2) Irreflexivity (No Direct Self-Dependence):** Nothing holds *directly* in virtue of itself ($\forall x \in H,\; \neg(x \prec x)$).
  - *Differentiated self-registration:* Irreflexivity does **not** forbid a single whole or totality $W$ from occupying both target and receiver roles in the same instance, provided $q$ and $K$ are distinct determinations inside $W$ ($q \neq K$).
- **(A3) Non-symmetry (Direction):** That $x \prec y$ does not automatically entail $y \prec x$ (in particular, $q \prec K$ does not automatically entail $K \prec q$).
- **(A4) Object-Level Distinctness (Anti-Triviality for Registration):** In a registration $q \prec K$, $q$ must be a genuinely **distinct actual condition**—one that does not consist merely in the holding of $K$ itself under another label (such as *"$F$ is non-uniform in $\delta$"* or *"$F$ bears $K$"*), nor in a bare propositional entailment ($K \lor P$). *(Independent characterizability serves only as an informal diagnostic test in exposition, not an epistemic requirement baked into the object-level relation.)* Without (A4), the two relational roles of (D) and (C) collapse into one and every contrast automatically registers itself inside its own field.
  - *Note:* For the registration case $q \prec K$, (A4) enforces $q \neq K$; across general holdings in $H \times H$, (A2) independently excludes direct self-dependence ($q \prec q$, $K \prec K$).
- **(A5) Partiality:** $x \prec y$ does not require $y$ to be the sole determinant of $x$; wider organization or other contrasts may also contribute.
- **Explicit Structural Fork (Decision 4B — Foundational vs. Holistic Domains):**
  Because of (A2), no domain's direct dependence relation on $H$ can be **both** mutual/cyclic **and** transitive. The core leaves open which branch a given domain realizes:
  1. *Foundational / Acyclic branch:* strictly asymmetric and transitive (strict partial order on $H$, no cycles of any length).
  2. *Holistic / Dialectical / Linguistic / Rhizomatic branch:* mutual and cyclic co-determination permitted ($x \prec y \land y \prec x$, or closed reciprocal webs in $H$), with direct dependence non-transitive (mediated self-determination through an other never collapses into direct $x \prec x$).
- **Roles:** In $q \prec K$, the scope bearing $K$ ($F$) occupies the *target* role and the scope including $q$ ($R$) occupies the *receiver* role. Target and receiver are purely relational roles inside the structure of appearing—never two presupposed substances.

---

## 3. Core Theses, Definition, and Central Proposal (Decisions D2 & 3A)

The ambiguous idioms *"just where"* and *"nothing over and above"* are permanently retired.

1. **Thesis (D) — Differentiation (Necessary Floor & Elementary Form — Decision D2):**
   - *Opening plain-English form (before `field` is defined):* Nothing appears without a difference between actual conditions, and in the elementary case what appears is such a difference.
   - *Technical form (in §2, after `field` is defined):*
     > *Nothing appears within $F$ unless $F$ bears a contrast; in the elementary case, what appears is a contrast that $F$ bears.*
   - Concerns what *appears*, not what *exists* apart from appearing; entails that whatever enters no actual contrast does not appear.
2. **Thesis (C) — Receptive Dependence (Strictly Necessary Condition — "only where"):**
   > *A contrast $K$ of $F$ appears **only where** some distinct actual condition $q$---not consisting merely in the holding of $K$ itself---holds, at least partly, in virtue of $K$.*
   - Depends on the *difference* $K$ itself, not on one term taken alone.
   - Requires no resemblance, pairing, transfer, counterfactual alternatives, or order of occurrences.
3. **Definition — Registration:**
   > *A contrast $K$ is **registered** where a distinct actual condition $q$---not consisting merely in the holding of $K$ itself---holds, at least partly, in virtue of $K$.*
4. **Central Proposal — Registration as Elementary Appearing (Explicit Reciprocal, Argued Separately):**
   > *Registration is the elementary form of appearing: every registration is already the elementary appearing of its registered contrast, while richer appearing is built through organized complexes of registrations.*
   - **Substantive identification, not verbal synonym:** *"Appearing"* names the pre-epistemic phenomenon to be accounted for; *"registration"* specifies the minimal relational structure proposed to constitute it at the ground floor.
   - **Justification:** Parsimony (once subjects, concepts, memory, things-in-themselves, and modal alternatives are bracketed, nothing further remains at the floor to separate elementary appearing from registration) and continuity (avoiding an unexplained primitive epistemic relation later).
   - **Link to perception:** Because nothing is perceived that does not appear, (D) and (C) alone already yield necessary conditions for perception.

---

## 4. Scope Boundaries & Downstream Targets

| Phenomenon | Status in the Minimal Structure |
|---|---|
| **Lone determination entering no contrast** | **Categorically excluded** by (D)—cannot appear even through organization. |
| **Uninstantiated modal ghosts / absolute modal polarity** | **Categorically outside** the core; *"possible"* and *"virtual"* enter downstream only as higher-level attributes of actual structures. |
| **Creation *ex nihilo*** (*being vs. non-being*) | **Outside registration** (nothingness is not an actual condition). |
| **Relative structural identity (*which-way*)** | **Achievable in asymmetric Layer 1 webs** (trivial automorphism group); directional grading within one respect requires order (Layer 2). |
| **Underlying likeness vs. immanent indiscernibility** | **Underlying likeness provably unregistrable in pure Layer 1** (`verify_contract.py` Theorem H1); immanent criterion-relative likeness is indiscernibility relative to a given registration structure. |
| **Order, acquisition, retention, comparison** | **Absent from registration**; downstream Layer 2 targets requiring asymmetric loci + persistence/re-identification. |
| **Thinghood, external physical domains, causation** | **Downstream targets** (bracketed here; not claimed as worked realizations until bridges are built). |
| **Knowing subjects, perception, concepts, judgment** | **Downstream targets** (what a subject adds to registration). |
| **Descriptive, future, or mathematical reference** | **Open question**. |

---

## 5. Six Semantic Invariants (Mandatory Verification Gate)

1. **Non-triviality:** Unregistered contrasts are formally possible (A4 blocks collapsing C into D).
2. **Independence:** Unconnected actual conditions are formally possible.
3. **Type soundness:** Contrasts relate two actual `Condition`s in a `Respect`; general dependence $\prec$ is homogeneously typed on $H \times H$ ($H = \text{Conditions} \cup \text{Contrasts}$); registration is the restriction $q \prec K$ with $q$ distinct; chaining uses no hidden bearer-objects.
4. **Quantifier integrity:** (D) and (C) state necessary conditions (*unless* / *only where*); the reciprocal is explicitly argued as a separate substantive Proposal (zero `"just where"`, zero `"nothing over and above"`).
5. **Axiom & Layer 1 limit consistency:** (A1)–(A5), the 4B fork, likeness indistinguishability (H1), and symmetry breaking (H2) are verified mechanically by `formal/verify_contract.py`.
6. **Bracketing & scope integrity:** Zero undefined technical terms before introduction (including glossing *"brackets"*); zero exposition-vs.-object leaks in A4; zero presupposed *thingness*, *things-in-themselves*, or *knowing subjects*; zero premature worked realizations claiming bridges not yet built.
