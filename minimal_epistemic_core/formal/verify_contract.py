"""
Formal Verifier for "The Minimal Structure of Appearing" (Semantic Contract v4).

Mechanically verifies:
1. Exhaustive finite-domain verification of the 4B structural fork (n = 1..4, 66,066 relations):
   - Irreflexive + Transitive => Strictly Asymmetric + Acyclic (no cycles of any length)
   - Irreflexive + Transitive + (any cycle of length >= 2) => UNSATISFIABLE
   - Irreflexive + Non-Symmetric + Mutual (2-cycle) + Non-Transitive => SATISFIABLE
   - Irreflexive + Strictly Asymmetric + 3-cycle + Non-Transitive => SATISFIABLE
2. Homogeneous H x H typed-model checks (H = Conditions U Contrasts, Double Bracketing):
   - Invariant 1 (Non-triviality): unregistered contrast exists (A4 blocks analytic restatement)
   - Invariant 2 (Independence): unconnected actual condition exists
   - Invariant 3 (2B co-actual chaining & well-typed transitivity across q2 < K2 < q1 < K1)
   - Invariant 4 (Differentiated self-registration within a single whole/totality W, q != K)
   - Invariant 5 (Holistic/mutual 4B Branch 2 web with q < K and K < q well-typed on H x H)
   - Adversarial rejections: analytic restatement (A4), direct self-loop (A2), single-term
     dependence, and unactualized modal term (A1)
3. Hole 1 Formal Limit Theorems:
   - Theorem H1 (Likeness Indistinguishability): adding an unregistered contrast {a, b}_delta
     yields a valid Layer 1 model M2 with the exact same registered subgraph Reg(M1) == Reg(M2).
     Also verifies that Escape A (exhaustive sensitivity) and Escape B (agreement primitive)
     each reject M2.
   - Theorem H2 (Symmetry Breaking for Relative Structural Position): exact automorphism counts
     for a 2-node contrast (|Aut|=2), 3-node complete contrast triangle (|Aut|=6), and an
     asymmetric 4-node multi-respect / registration web (|Aut|=1, unique structural position).
"""

from dataclasses import dataclass
from itertools import permutations, product
from typing import Dict, FrozenSet, List, Optional, Set, Tuple


# ---------------------------------------------------------------------------
# Part 1: Exhaustive check of Irreflexivity, Transitivity, Asymmetry, Cycles
# ---------------------------------------------------------------------------

def all_relations(n: int):
    pairs = [(i, j) for i in range(n) for j in range(n)]
    for bits in product([False, True], repeat=len(pairs)):
        yield {p for p, b in zip(pairs, bits) if b}


def is_irreflexive(n: int, rel: Set[Tuple[int, int]]) -> bool:
    return all((i, i) not in rel for i in range(n))


def is_transitive(n: int, rel: Set[Tuple[int, int]]) -> bool:
    for a, b in rel:
        for c in range(n):
            if (b, c) in rel and (a, c) not in rel:
                return False
    return True


def is_strictly_asymmetric(rel: Set[Tuple[int, int]]) -> bool:
    return all((b, a) not in rel for (a, b) in rel)


def has_mutual_pair(rel: Set[Tuple[int, int]]) -> bool:
    return any((b, a) in rel and a != b for (a, b) in rel)


def has_cycle(n: int, rel: Set[Tuple[int, int]]) -> bool:
    reach = [[(i, j) in rel for j in range(n)] for i in range(n)]
    for k in range(n):
        for i in range(n):
            if reach[i][k]:
                for j in range(n):
                    if reach[k][j]:
                        reach[i][j] = True
    return any(reach[i][i] for i in range(n))


def verify_fork_theorems():
    print("=== PART 1: Exhaustive Axiom & 4B Fork Verification (n = 1..4) ===")
    for n in range(1, 5):
        total = 0
        branch1_foundational = 0
        branch1_violations = 0
        branch2_mutual = 0
        branch2_3cycle_no_2 = 0
        contradictory = 0

        for rel in all_relations(n):
            total += 1
            if not is_irreflexive(n, rel):
                continue
            tr = is_transitive(n, rel)
            asym = is_strictly_asymmetric(rel)
            mut = has_mutual_pair(rel)
            cyc = has_cycle(n, rel)

            if tr:
                branch1_foundational += 1
                if not asym or cyc:
                    branch1_violations += 1
                if cyc:
                    contradictory += 1
            else:
                if mut:
                    branch2_mutual += 1
                if cyc and asym:
                    branch2_3cycle_no_2 += 1

        assert branch1_violations == 0, f"Violation at n={n}!"
        assert contradictory == 0, f"Contradictory model found at n={n}!"
        print(
            f"n={n}: checked {total:5d} relations | "
            f"Branch 1 (irref+trans => asym+acyclic): {branch1_foundational:3d} (violations=0) | "
            f"Branch 2 (irref+mutual, non-trans): {branch2_mutual:4d} | "
            f"Irref+asym+3-cycle (non-trans): {branch2_3cycle_no_2:3d}"
        )
    print("PASS: All 4B structural fork theorems verified exhaustively on n=1..4.\n")


# ---------------------------------------------------------------------------
# Part 2: Homogeneous H x H Typed Model Validator (v4: H = Conditions U Contrasts)
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class Condition:
    id: str
    field: str
    actual: bool = True
    # If restatement_of is set, this condition consists merely in the holding of
    # the named contrast under another label (violates object-level distinctness A4).
    restatement_of: Optional[str] = None


@dataclass(frozen=True)
class Contrast:
    id: str
    term_a: str   # Condition id (Decision 2B)
    term_b: str   # Condition id
    respect: str
    field: str

    @property
    def canonical_key(self) -> Tuple[FrozenSet[str], str]:
        return (frozenset([self.term_a, self.term_b]), self.respect)


@dataclass(frozen=True)
class Dependence:
    """Homogeneous dependence x < y on H x H (H = Conditions U Contrasts)."""
    dependent: str
    ground: str
    depends_on_difference: bool = True  # Relevant when registration (Condition < Contrast)
    partial: bool = True


class CoreModel:
    def __init__(self, name: str, require_transitive: bool = False):
        self.name = name
        self.require_transitive = require_transitive
        self.conditions: Dict[str, Condition] = {}
        self.contrasts: Dict[str, Contrast] = {}
        self.dependences: List[Dependence] = []

    def add_condition(self, c: Condition):
        assert c.id not in self.contrasts, f"ID collision between Condition and Contrast: {c.id}"
        self.conditions[c.id] = c

    def add_contrast(self, k: Contrast):
        assert k.id not in self.conditions, f"ID collision between Contrast and Condition: {k.id}"
        self.contrasts[k.id] = k

    def add_dependence(self, d: Dependence):
        self.dependences.append(d)

    def all_holdings(self) -> Set[str]:
        return set(self.conditions.keys()) | set(self.contrasts.keys())

    def holding_is_actual(self, hid: str) -> bool:
        if hid in self.conditions:
            return self.conditions[hid].actual
        if hid in self.contrasts:
            k = self.contrasts[hid]
            return (
                k.term_a in self.conditions
                and k.term_b in self.conditions
                and self.conditions[k.term_a].actual
                and self.conditions[k.term_b].actual
            )
        return False

    def validate(self) -> Tuple[bool, List[str]]:
        errors: List[str] = []
        H = self.all_holdings()

        # Validate contrasts: terms must be distinct actual Conditions
        for k in self.contrasts.values():
            if k.term_a not in self.conditions or k.term_b not in self.conditions:
                errors.append(f"Type error in {k.id}: terms must be known Conditions.")
                continue
            ca, cb = self.conditions[k.term_a], self.conditions[k.term_b]
            if not (ca.actual and cb.actual):
                errors.append(f"(A1) Actuality error in {k.id}: both terms must be actual.")
            if k.term_a == k.term_b:
                errors.append(f"Contrast error in {k.id}: a condition cannot differ from itself.")

        dep_pairs: Set[Tuple[str, str]] = set()

        # Validate dependences on H x H (A1-A5)
        for d in self.dependences:
            if d.dependent not in H:
                errors.append(f"Type error: dependent {d.dependent} not in H.")
                continue
            if d.ground not in H:
                errors.append(f"Type error: ground {d.ground} not in H.")
                continue

            dep_pairs.add((d.dependent, d.ground))

            # (A1) Factivity
            if not (self.holding_is_actual(d.dependent) and self.holding_is_actual(d.ground)):
                errors.append(f"(A1) Factivity violation in {d.dependent} < {d.ground}.")

            # (A2) Irreflexivity on H
            if d.dependent == d.ground:
                errors.append(f"(A2) Irreflexivity violation: {d.dependent} depends directly on itself.")

            # Registration-specific constraints (Condition < Contrast)
            if d.dependent in self.conditions and d.ground in self.contrasts:
                q = self.conditions[d.dependent]
                k = self.contrasts[d.ground]
                # (A4) Object-level distinctness
                if q.restatement_of == k.id:
                    errors.append(
                        f"(A4) Distinctness violation: {q.id} consists merely in the holding of {k.id}."
                    )
                # (C) Contrast-dependence
                if not d.depends_on_difference:
                    errors.append(
                        f"(C) Contrast-dependence violation: {q.id} depends on one term alone, not on {k.id}."
                    )

        # If foundational branch (transitive) is requested, verify transitivity & acyclicity
        if self.require_transitive:
            for x, y in dep_pairs:
                for y2, z in dep_pairs:
                    if y == y2 and (x, z) not in dep_pairs:
                        errors.append(f"(4B-Branch1) Transitivity violation: {x}<{y} and {y}<{z} without {x}<{z}.")

        return (len(errors) == 0, errors)

    def registrations(self) -> Set[Tuple[str, str]]:
        """All valid registration pairs (q, K) where q in Conditions, K in Contrasts."""
        ok, _ = self.validate()
        if not ok:
            return set()
        return {
            (d.dependent, d.ground)
            for d in self.dependences
            if d.dependent in self.conditions and d.ground in self.contrasts
        }

    def registered_contrasts(self) -> Set[str]:
        return {k for (_, k) in self.registrations()}

    def unregistered_contrasts(self) -> Set[str]:
        return set(self.contrasts.keys()) - self.registered_contrasts()

    def registered_subgraph_signature(self) -> Tuple[FrozenSet[str], FrozenSet[Tuple[str, str]]]:
        """Observable registration structure: all Conditions and all registered (q, K) pairs."""
        return (frozenset(self.conditions.keys()), frozenset(self.registrations()))


def run_abstract_model_tests():
    print("=== PART 2: Homogeneous H x H Abstract Model & Adversarial Tests ===")

    # 1. Non-triviality: Unregistered contrast exists
    m1 = CoreModel("M1_Unregistered_Contrast")
    m1.add_condition(Condition("a", "F"))
    m1.add_condition(Condition("b", "F"))
    m1.add_contrast(Contrast("K1", "a", "b", "d1", "F"))
    ok, errs = m1.validate()
    assert ok and m1.unregistered_contrasts() == {"K1"}, f"M1 failed: {errs}"
    print("PASS [Invariant 1 - Non-triviality]: Unregistered contrast K1 holds cleanly.")

    # 2. Independence: Unconnected condition alongside an unrelated contrast
    m2 = CoreModel("M2_Independence")
    m2.add_condition(Condition("a", "F"))
    m2.add_condition(Condition("b", "F"))
    m2.add_condition(Condition("q_free", "R"))
    m2.add_contrast(Contrast("K1", "a", "b", "d1", "F"))
    ok, errs = m2.validate()
    assert ok and m2.registered_contrasts() == set(), f"M2 failed: {errs}"
    print("PASS [Invariant 2 - Independence]: Unconnected condition q_free registers nothing.")

    # 3. 2B Co-actual chaining + well-typed transitivity on H x H (q2 < K2 < q1 < K1)
    m3 = CoreModel("M3_Chaining_And_Transitivity_On_H", require_transitive=True)
    for cid, fld in [("a", "F1"), ("b", "F1"), ("q1", "F2"), ("q1_alt", "F2"), ("q2", "F3")]:
        m3.add_condition(Condition(cid, fld))
    m3.add_contrast(Contrast("K1", "a", "b", "d1", "F1"))
    m3.add_contrast(Contrast("K2", "q1", "q1_alt", "d2", "F2"))
    # Direct links: q1 < K1, K2 < q1 (contrast depends partly on its term q1), q2 < K2
    # Transitive closure links on H x H: K2 < K1, q2 < q1, q2 < K1
    for dep, grd in [
        ("q1", "K1"),
        ("K2", "q1"),
        ("q2", "K2"),
        ("K2", "K1"),
        ("q2", "q1"),
        ("q2", "K1"),
    ]:
        m3.add_dependence(Dependence(dep, grd))
    ok, errs = m3.validate()
    assert ok and ("q1", "K1") in m3.registrations() and ("q2", "K2") in m3.registrations(), f"M3 failed: {errs}"
    print("PASS [Invariant 3 - 2B Chaining & H x H Transitivity]: Transitive chain q2 < K2 < q1 < K1 validated.")

    # 4. Differentiated self-registration within a single whole/totality W (q != K)
    m4 = CoreModel("M4_Differentiated_Self_Registration_W")
    for cid in ("a", "b", "q_distinct"):
        m4.add_condition(Condition(cid, "W"))
    m4.add_contrast(Contrast("K_internal", "a", "b", "d1", "W"))
    m4.add_dependence(Dependence("q_distinct", "K_internal"))
    ok, errs = m4.validate()
    assert ok and m4.registered_contrasts() == {"K_internal"}, f"M4 failed: {errs}"
    print("PASS [Differentiated Self-Registration]: Whole W registers internal K_internal via distinct q_distinct.")

    # 5. Holistic / Mutual 4B Branch 2 web with direct q < K AND K < q (well-typed on H x H!)
    m5 = CoreModel("M5_Holistic_Mutual_On_H", require_transitive=False)
    for cid in ("a", "b", "q"):
        m5.add_condition(Condition(cid, "W"))
    m5.add_contrast(Contrast("K", "a", "b", "d1", "W"))
    m5.add_dependence(Dependence("q", "K"))
    m5.add_dependence(Dependence("K", "q"))  # Homogeneous H x H allows K < q cleanly!
    ok, errs = m5.validate()
    assert ok and ("q", "K") in m5.registrations(), f"M5 failed: {errs}"
    print("PASS [4B Branch 2 - Homogeneous Mutual Dependence]: q < K and K < q both well-typed on H x H.")

    # 6. Adversarial A: Analytic restatement ("W is non-uniform in d1") rejected by A4
    m_adv_a = CoreModel("Adv_A_Restatement")
    m_adv_a.add_condition(Condition("a", "W"))
    m_adv_a.add_condition(Condition("b", "W"))
    m_adv_a.add_contrast(Contrast("K1", "a", "b", "d1", "W"))
    m_adv_a.add_condition(Condition("q_nonuniform", "W", restatement_of="K1"))
    m_adv_a.add_dependence(Dependence("q_nonuniform", "K1"))
    ok, errs = m_adv_a.validate()
    assert not ok and any("(A4)" in e for e in errs)
    print(f"PASS [Adversarial A - Restatement Blocked]: {errs[0]}")

    # 7. Adversarial B: Direct self-loop on H (K1 < K1 and q < q) rejected by A2
    m_adv_b = CoreModel("Adv_B_SelfLoop")
    m_adv_b.add_condition(Condition("a", "W"))
    m_adv_b.add_condition(Condition("b", "W"))
    m_adv_b.add_contrast(Contrast("K1", "a", "b", "d1", "W"))
    m_adv_b.add_dependence(Dependence("K1", "K1"))
    ok, errs = m_adv_b.validate()
    assert not ok and any("(A2)" in e for e in errs)
    print(f"PASS [Adversarial B - Direct Self-Loop Blocked]: {errs[0]}")

    # 8. Adversarial C: Single-term dependence rejected by (C)
    m_adv_c = CoreModel("Adv_C_SingleTerm")
    m_adv_c.add_condition(Condition("a", "F"))
    m_adv_c.add_condition(Condition("b", "F"))
    m_adv_c.add_contrast(Contrast("K1", "a", "b", "d1", "F"))
    m_adv_c.add_condition(Condition("q_one_term", "R"))
    m_adv_c.add_dependence(Dependence("q_one_term", "K1", depends_on_difference=False))
    ok, errs = m_adv_c.validate()
    assert not ok and any("Contrast-dependence" in e for e in errs)
    print(f"PASS [Adversarial C - Single-Term Blocked]: {errs[0]}")

    # 9. Adversarial D: Unactualized modal term rejected by A1
    m_adv_d = CoreModel("Adv_D_ModalTerm")
    m_adv_d.add_condition(Condition("a_actual", "F", actual=True))
    m_adv_d.add_condition(Condition("b_ghost", "F", actual=False))
    m_adv_d.add_contrast(Contrast("K_modal", "a_actual", "b_ghost", "d1", "F"))
    ok, errs = m_adv_d.validate()
    assert not ok and any("(A1)" in e for e in errs)
    print(f"PASS [Adversarial D - Modal Term Blocked]: {errs[0]}\n")


# ---------------------------------------------------------------------------
# Part 3: Hole 1 Formal Theorems (Likeness Indistinguishability & Symmetry Breaking)
# ---------------------------------------------------------------------------

def verify_hole1_likeness_theorem():
    print("=== PART 3A: Hole 1 Theorem H1 (Likeness Indistinguishability) ===")
    # M1: a and b are ALIKE in d1 (no {a, b}_d1), both differ from c in d1, both registered
    def build_base(add_unregistered_ab: bool) -> CoreModel:
        m = CoreModel("M2_differ" if add_unregistered_ab else "M1_alike")
        for cid in ("a", "b", "c", "q_ac", "q_bc"):
            m.add_condition(Condition(cid, "F"))
        m.add_contrast(Contrast("K_ac", "a", "c", "d1", "F"))
        m.add_contrast(Contrast("K_bc", "b", "c", "d1", "F"))
        m.add_dependence(Dependence("q_ac", "K_ac"))
        m.add_dependence(Dependence("q_bc", "K_bc"))
        if add_unregistered_ab:
            m.add_contrast(Contrast("K_ab", "a", "b", "d1", "F"))
        return m

    m1 = build_base(add_unregistered_ab=False)
    m2 = build_base(add_unregistered_ab=True)
    ok1, _ = m1.validate()
    ok2, _ = m2.validate()
    assert ok1 and ok2
    assert m1.registered_subgraph_signature() == m2.registered_subgraph_signature()
    assert "K_ab" not in m1.contrasts and "K_ab" in m2.contrasts
    print("PASS [Theorem H1]: M1 (a,b alike in d1) and M2 (a,b differ in d1, unregistered) are both valid")
    print("                   and have IDENTICAL registered subgraphs:", m1.registered_subgraph_signature()[1])

    # Verify Escape A (exhaustive sensitivity for d1) breaks M2 while keeping M1 valid
    def satisfies_escape_a(m: CoreModel, respect: str) -> bool:
        reg_k = m.registered_contrasts()
        return all(k.id in reg_k for k in m.contrasts.values() if k.respect == respect)

    assert satisfies_escape_a(m1, "d1") and not satisfies_escape_a(m2, "d1")
    print("PASS [Escape A]: Exhaustive sensitivity for d1 accepts M1 and rejects M2.")

    # Verify Escape B (agreement primitive holding iff {a,b}_d1 absent) breaks M2 while keeping M1 valid
    def agreement_factive(m: CoreModel, x: str, y: str, respect: str) -> bool:
        target = (frozenset([x, y]), respect)
        return all(k.canonical_key != target for k in m.contrasts.values())

    assert agreement_factive(m1, "a", "b", "d1") and not agreement_factive(m2, "a", "b", "d1")
    print("PASS [Escape B]: Direct agreement primitive accepts M1 and rejects M2.\n")


def count_automorphisms(nodes: List[str], contrast_edges: Set[Tuple[FrozenSet[str], str]], reg_edges: Set[Tuple[str, FrozenSet[str], str]]) -> int:
    """Count structure-preserving bijections on nodes (preserving contrasts and registrations)."""
    count = 0
    for perm in permutations(nodes):
        mapping = dict(zip(nodes, perm))
        mapped_c = {(frozenset(mapping[x] for x in pair), r) for (pair, r) in contrast_edges}
        if mapped_c != contrast_edges:
            continue
        mapped_r = {(mapping[q], frozenset(mapping[x] for x in pair), r) for (q, pair, r) in reg_edges}
        if mapped_r == reg_edges:
            count += 1
    return count


def verify_hole1_symmetry_breaking():
    print("=== PART 3B: Hole 1 Theorem H2 (Symmetry Breaking in Co-Actual Webs) ===")

    # 1. Single 2-node contrast {a, b}_d1 -> symmetric (|Aut| = 2)
    aut_2 = count_automorphisms(["a", "b"], {(frozenset(["a", "b"]), "d1")}, set())
    assert aut_2 == 2
    print(f"PASS [2-node single contrast]: |Aut| = {aut_2} (a <-> b indistinguishable).")

    # 2. 3-node complete contrast triangle in d1 -> fully symmetric (|Aut| = 6)
    tri_edges = {
        (frozenset(["a", "b"]), "d1"),
        (frozenset(["b", "c"]), "d1"),
        (frozenset(["a", "c"]), "d1"),
    }
    aut_3 = count_automorphisms(["a", "b", "c"], tri_edges, set())
    assert aut_3 == 6
    print(f"PASS [3-node contrast triangle]: |Aut| = {aut_3} (all permutations indistinguishable).")

    # 3. Asymmetric 4-node multi-respect / registration web -> trivial automorphism group (|Aut| = 1)
    # Contrasts: {a,b}_d1, {a,c}_d1, {a,d}_d2, {b,c}_d2; Registration: d < {a,b}_d1, c < {a,d}_d2
    asym_c = {
        (frozenset(["a", "b"]), "d1"),
        (frozenset(["a", "c"]), "d1"),
        (frozenset(["a", "d"]), "d2"),
        (frozenset(["b", "c"]), "d2"),
    }
    asym_r = {
        ("d", frozenset(["a", "b"]), "d1"),
        ("c", frozenset(["a", "d"]), "d2"),
    }
    aut_4 = count_automorphisms(["a", "b", "c", "d"], asym_c, asym_r)
    assert aut_4 == 1
    print(f"PASS [Asymmetric 4-node Layer 1 web]: |Aut| = {aut_4} (every condition has a unique structural position!).\n")


if __name__ == "__main__":
    verify_fork_theorems()
    run_abstract_model_tests()
    verify_hole1_likeness_theorem()
    verify_hole1_symmetry_breaking()
    print("ALL v4 FORMAL CHECKS PASSED.")
