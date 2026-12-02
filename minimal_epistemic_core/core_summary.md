# A Minimal Epistemic Core — Bare-Bones Structural X-Ray (v3)

A stripped-down view of the entire argument of `latex/epistemic_core.tex` (v3), with all prose and literature removed so logical joints, dependencies, and status levels can be inspected at a glance.

---

## 1. Starting Posture (What Is Bracketed)

- **Question:** What minimal formal structure must already hold for anything to *appear* (show up) at all?
- **Double bracketing:** Neither **knowing subjects** (awareness, concepts, memory, judgment) nor **external things-in-themselves** (a pre-assumed physical world of bounded objects lying behind appearing) are assumed. Both are downstream constructions.
- **Actualism without heavy metaphysics:** *"Actual"* is deliberately thin—it simply marks that a determination holds. Everything any inquiry works with is actual; *"possible"* and *"virtual"* enter downstream only as higher-level attributes/roles of actual organized structures, never as uninstantiated ghosts at the floor.
- **Exposition vs. object:** Logical resources (identity, distinction, inference) belong strictly to our description, not to what it describes.

---

## 2. Minimal Ontology (4 Sorts, 3 Relations)

- **Actual condition** ($a, b, q, q'$): Any actual determination, prior to bounded objects/things. Directly eligible to be a *term* of a contrast (**2B**).
- **Respect** ($\delta$): A way in which two actual conditions differ.
- **Field** ($F, R, W$): Scope of actual determinations under consideration (scope of inquiry only—not a spatial box or object).
- **Contrast** ($K$): An actual difference between two actual conditions $a, b$ within $F$ in respect $\delta$, individuated by unordered $\{a, b\}$ and $\delta$.

**Relations:**
1. **Bearing:** $F$ bears $K$ when $F$ contains actual conditions $a, b$ differing in $\delta$.
2. **Articulation:** $\langle a, \delta, b\rangle_F$ is the *account's* specification of $K$ (realized iff $a, b$ are actual in $F$ and differ in $\delta$). Differences created wholly or partly by articulating (e.g., left-to-right writing order) are excluded.
3. **Receptive dependence ($q \prec K$):** Actual condition $q$ holds, at least partly, in virtue of actual contrast $K$.

---

## 3. Logical Spine (Step by Step, With Exact Status)

| Step | Statement | Logical Status |
|---|---|---|
| **1. (D) Differentiation** | Nothing appears within $F$ unless $F$ bears a contrast; in the elementary case, what appears is a contrast that $F$ bears. *(About appearing, not existence.)* | **Necessary floor + elementary form** |
| **2. Actualism** | Both terms of every contrast are actual (untensed); *"possible/virtual"* belong downstream as attributes of actual structures. | **Methodological commitment (parsimony)** |
| **3. (C) Receptive dependence** | A contrast $K$ of $F$ appears **only where** some distinct actual condition $q$—not consisting merely in the holding of $K$ itself—holds, at least partly, in virtue of $K$ (targeting the *difference* $K$ itself, not one term alone). | **Necessary condition** |
| **4. Definition (Registration)** | $K$ is *registered* where a distinct actual condition $q$—not consisting merely in the holding of $K$ itself—holds, at least partly, in virtue of $K$. *(Target $F$ and receiver $R$ are purely relational roles inside this structure.)* | **Definition** |
| **5. Link to perception** | Nothing is perceived that does not appear $\implies$ (D) and (C) are necessary conditions of perception. | **Consequence of Steps 1 + 3** *(does not need Step 6)* |
| **6. Reciprocal proposal (3A)** | *Every registration is already the elementary appearing of its contrast.* *(Substantive structural identification, not a dictionary synonym.)* | **Explicit proposal** *(argued by parsimony + continuity; does NOT follow from C)* |
| **7. Co-actual chaining (2B)** | $q$ does not appear merely by holding; because actual conditions serve directly as terms, $q$ can contrast with a co-actual $q'$ ($K_2 = \langle q, \delta', q'\rangle$), registered in turn by $q_2$—with no bearer-objects or memory. | **Structural capability** |
| **8. Complex appearing** | Richer appearing is built through organized complexes of registrations (chaining, shared dependence, and any downstream ordering/organization introduced in later layers). | **Open programmatic hypothesis** *(not proved)* |

---

## 4. Five Object-Level Conditions on Dependence ($q \prec K$) & The Structural Fork

1. **Factivity (A1):** $q \prec K \implies q$ and $K$ both actually hold.
2. **Irreflexivity (A2):** $\neg(x \prec x)$ — nothing holds *directly* in virtue of itself. *(Still permits differentiated self-registration inside one whole/totality $W$ whenever $q \neq K$.)*
3. **Direction / Non-symmetry (A3):** $q \prec K$ does not automatically imply $K \prec q$. *(Distinguishes dependence from resemblance and undirected pairing.)*
4. **Object-level distinctness (A4):** $q$ cannot consist merely in the holding of $K$ itself under another label (e.g., *"$F$ is non-uniform in $\delta$"*) or in a bare propositional entailment ($K \lor P$). *(Blocks C collapsing trivially into D; entails A2 for registration. Independent characterizability is an informal diagnostic test only.)*
5. **Partiality (A5):** $K$ need not be the sole determinant of $q$; wider organization or other contrasts may also contribute.

**Structural Fork (4B):** Because of (A2), no domain's direct dependence can be **both** mutual/cyclic **and** transitive. Both branches remain open:
- *Foundational branch:* Irreflexive + Transitive $\implies$ Strictly asymmetric + Acyclic (strict partial order).
- *Holistic / dialectical / linguistic branch:* Irreflexive + Mutual/Cyclic allowed + Direct dependence non-transitive (mediated self-sustaining webs without empty direct $x \prec x$).

**Not dependence:** Resemblance, undirected pairing, counterfactual covariation (preemption / common source), physical transfer, or a second condition in $R$.

**Formal non-vacuity:** Consistency and satisfiability under both branches of the fork are established directly at the abstract level (`formal/verify_contract.py`), without claiming premature empirical or perceptual realizations.

---

## 5. Boundary Map (Excluded vs. Open vs. Downstream)

| Category | Items |
|---|---|
| **Categorically excluded** | Lone determination entering no contrast (by D); uninstantiated modal ghosts as primitive contrast terms; creation *ex nihilo* (nothingness is not an actual condition). |
| **Absent from single registration; open for organization** | Relative *which-way* (against actual variety elsewhere); *likeness* (two terms not differing in $\delta$). |
| **Downstream targets (not claimed as realizations yet)** | *"Possible"* and *"virtual"* as higher-level attributes of actual structures (models, repertoires, traces); order, time, acquisition, retention, comparison (asymmetric loci + persisting re-identification); bounded *things* and external physical things-in-themselves / causation; formal mathematical/linguistic specializations; perception and the knowing subject; descriptive/future/mathematical reference. |
