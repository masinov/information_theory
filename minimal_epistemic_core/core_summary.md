# The Minimal Structure of Appearing — Bare-Bones Structural X-Ray (v4)

A stripped-down view of the entire argument of `latex/epistemic_core.tex` (v4), with all prose and literature removed so logical joints, typing, dependencies, and formal limits can be inspected at a glance.

---

## 1. Starting Posture (What Is Set Aside)

- **Question:** What minimal formal structure must already hold for anything to *appear* (show up) at all?
- **Double bracketing (setting aside without denying):** Neither **knowing subjects** (awareness, concepts, memory, judgment) nor **external things-in-themselves** (a pre-assumed physical world of bounded objects lying behind appearing) are assumed. Both are downstream constructions.
- **Thin actualism:** *"Actual"* is deliberately thin—it simply marks that a determination holds. Everything any inquiry works with is actual; *"possible"* and *"virtual"* enter downstream only as higher-level attributes/roles of actual organized structures, never as uninstantiated ghosts at the floor.
- **Exposition vs. object:** Logical resources (identity, distinction, inference) belong strictly to our description, not to what it describes.

---

## 2. Minimal Ontology (4 Sorts + Unified Holding Domain $H$, 3 Relations)

- **Actual condition** ($a, b, q, q'$): Any actual determination, prior to bounded objects/things. Directly eligible to be a *term* of a contrast (**2B**).
- **Respect** ($\delta$): A way in which two actual conditions differ.
- **Field** ($F, R, W$): Scope of actual determinations under consideration (scope of inquiry only—not a spatial box or object).
- **Contrast** ($K$): An actual difference between two actual conditions $a, b$ within $F$ in respect $\delta$, individuated by unordered $\{a, b\}$ and $\delta$.
- **Actual holdings** ($H = \text{Conditions} \cup \text{Contrasts}$): Unified domain over which general dependence ($\prec$) is typed.

**Relations:**
1. **Bearing:** $F$ bears $K$ when $F$ contains actual conditions $a, b$ differing in $\delta$.
2. **Articulation:** $\langle a, \delta, b\rangle_F$ is the *account's* specification of $K$ (realized iff $a, b$ are actual in $F$ and differ in $\delta$). Differences created wholly or partly by articulating (e.g., left-to-right writing order) are excluded.
3. **Dependence ($x \prec y$ on $H \times H$):** Actual holding $x$ holds, at least partly, in virtue of actual holding $y$. **Receptive dependence** in registration is the specific case $q \prec K$ where a distinct actual condition $q$ holds in virtue of an actual contrast $K$.

---

## 3. Logical Spine (Step by Step, With Exact Status)

| Step | Statement | Logical Status |
|---|---|---|
| **1. (D) Differentiation** | Nothing appears within $F$ unless $F$ bears a contrast; in the elementary case, what appears is a contrast that $F$ bears. *(About appearing, not existence.)* | **Necessary floor + elementary form** |
| **2. Thin actualism** | Both terms of every contrast are actual (untensed); *"possible/virtual"* belong downstream as attributes of actual structures. | **Methodological commitment (parsimony)** |
| **3. (C) Receptive dependence** | A contrast $K$ of $F$ appears **only where** some distinct actual condition $q$—not consisting merely in the holding of $K$ itself—holds, at least partly, in virtue of $K$ (targeting the *difference* $K$ itself, not one term alone). | **Necessary condition** |
| **4. Definition (Registration)** | $K$ is *registered* where a distinct actual condition $q$—not consisting merely in the holding of $K$ itself—holds, at least partly, in virtue of $K$. *(Target $F$ and receiver $R$ are purely relational roles inside this structure.)* | **Definition** |
| **5. Link to perception** | Nothing is perceived that does not appear $\implies$ (D) and (C) are necessary conditions of perception. | **Consequence of Steps 1 + 3** *(does not need Step 6)* |
| **6. Reciprocal proposal (3A)** | *Every registration is already the elementary appearing of its contrast.* *(Substantive structural identification, not a dictionary synonym.)* | **Explicit proposal** *(argued by parsimony + continuity; does NOT follow from C)* |
| **7. Co-actual chaining (2B)** | $q$ does not appear merely by holding; because actual conditions serve directly as terms, $q$ can contrast with a co-actual $q'$ ($K_2 = \langle q, \delta', q'\rangle$), registered in turn by $q_2$—with no bearer-objects or memory. | **Structural capability** |
| **8. Complex appearing** | Richer appearing is built through organized complexes of registrations (chaining, shared dependence, and downstream ordering/organization introduced in later layers). | **Open programmatic hypothesis** *(not proved)* |

---

## 4. Five Object-Level Conditions on Dependence ($x \prec y$ on $H \times H$) & The Structural Fork

1. **Factivity (A1):** $x \prec y \implies x$ and $y$ both actually hold.
2. **Irreflexivity (A2):** $\forall x \in H,\; \neg(x \prec x)$ — nothing holds *directly* in virtue of itself. *(Still permits differentiated self-registration inside one whole/totality $W$ whenever $q \neq K$.)*
3. **Direction / Non-symmetry (A3):** $x \prec y$ does not automatically imply $y \prec x$ (well-typed on $H \times H$, including $q \prec K$ vs. $K \prec q$).
4. **Object-level distinctness (A4):** In registration $q \prec K$, $q$ cannot consist merely in the holding of $K$ itself under another label (e.g., *"$F$ is non-uniform in $\delta$"*) or in a bare propositional entailment ($K \lor P$). *(Blocks C collapsing trivially into D; enforces $q \neq K$. Independent characterizability is an informal diagnostic test only.)*
5. **Partiality (A5):** $y$ need not be the sole determinant of $x$; wider organization or other contrasts may also contribute.

**Structural Fork (4B):** Because of (A2), no domain's direct dependence on $H$ can be **both** mutual/cyclic **and** transitive. Both branches remain open:
- *Foundational branch:* Irreflexive + Transitive $\implies$ Strictly asymmetric + Acyclic (strict partial order on $H$).
- *Holistic / dialectical / linguistic branch:* Irreflexive + Mutual/Cyclic allowed + Direct dependence non-transitive (mediated self-sustaining webs without empty direct $x \prec x$).

**Not dependence:** Resemblance, undirected pairing, counterfactual covariation (preemption / common source), physical transfer, or a second condition in $R$.

---

## 5. Formally Verified Theorems (`formal/verify_contract.py`)

1. **4B Fork Exhaustive Check ($n = 1..4$, 66,066 relations):** Irreflexivity + Transitivity forces strict asymmetry and acyclicity (0 violations); Irreflexivity + Transitivity + any cycle is unsatisfiable (0 models); Irreflexivity + Mutual/Cyclic + Non-Transitivity is satisfiable; Asymmetric 3-cycles exist from $n = 3$.
2. **Homogeneous $H \times H$ Typed Models:** Non-triviality (unregistered contrasts), independence, 2B co-actual chaining (including transitive chains $q_2 \prec K_2 \prec q_1 \prec K_1$), differentiated self-registration inside $W$, holistic mutual webs ($q \prec K$ and $K \prec q$), and rejection of analytic restatements, direct self-loops, single-term dependence, and modal terms.
3. **Hole 1 Theorem H1 (Likeness Indistinguishability):** Pure Layer 1 positive registration webs are invariant under adding an unregistered contrast $\{a, b\}_\delta$, so pure Layer 1 cannot witness underlying likeness $\neg\,\text{Diff}_\delta(a, b)$ without adding either exhaustive sensitivity (Escape A) or an agreement primitive (Escape B).
4. **Hole 1 Theorem H2 (Symmetry Breaking):** Single 2-node contrasts ($|\text{Aut}| = 2$) and complete 3-node contrast triangles ($|\text{Aut}| = 6$) cannot distinguish individual terms' roles, whereas asymmetric multi-respect / registration webs have $|\text{Aut}| = 1$ (unique structural position for every condition).

---

## 6. Boundary Map (Excluded vs. Open vs. Downstream)

| Category | Items |
|---|---|
| **Categorically excluded** | Lone determination entering no contrast (by D); uninstantiated modal ghosts as primitive contrast terms; creation *ex nihilo* (nothingness is not an actual condition). |
| **Formally bounded at Layer 1** | Relative structural position achieved in asymmetric webs (H2); underlying likeness provably unregistrable by positive registration alone (H1); immanent likeness = indiscernibility relative to a given registration structure. |
| **Downstream targets (not claimed as realizations yet)** | *"Possible"* and *"virtual"* as higher-level attributes of actual structures (models, repertoires, traces); order, time, acquisition, retention, comparison (asymmetric loci + persisting re-identification); bounded *things* and external physical things-in-themselves / causation; formal mathematical/linguistic specializations; perception and the knowing subject; descriptive/future/mathematical reference. |
