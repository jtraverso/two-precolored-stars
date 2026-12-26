import Orders

namespace TwoStars.Supplement

/-- Join two families omitting the entry 0 ↦ 0 by the identity join.
The desired outer order (true,1) exchanges 0 and 1. -/
theorem sharp_join : ∀ s : Bool, ∀ k : I,
    (act (s,k) 0 ≠ 0 ∧ ∃ b : Bool, ∃ j : I,
      act (b,j) 0 ≠ 0 ∧ ∀ i : I, act (b,j) (act (s,k) i) = act (true,1) i) ↔
    ((s = false ∧ k = 1) ∨ (s = true ∧ k = 2)) := by decide +kernel

/-- Per-color multiplicities on the left and right cut. The missing
original contributes the multiset prefix, and an added two-port
component contributes the same multiset extra on both sides. -/
abbrev Counts := Fin 4 → Nat

def target (l r pre : Counts) := ∀ c, l c = r c + pre c
def distinct (l : Counts) := ∀ c, l c ≤ 1

theorem pad_iff (l r pre extra : Counts) :
    target (fun c => l c + extra c) (fun c => r c + pre c + extra c) (fun _ => 0)
      ↔ target l r pre := by
  simp [target]

theorem restrict_lift (l r pre extra : Counts)
    (matched : target (fun c => l c + extra c) (fun c => r c + pre c + extra c) (fun _ => 0))
    (unique : distinct (fun c => l c + extra c)) : target l r pre ∧ distinct l := by
  refine ⟨(pad_iff l r pre extra).mp matched, ?_⟩
  intro c
  exact Nat.le_trans (Nat.le_add_right _ _) (unique c)

end TwoStars.Supplement
#print axioms TwoStars.Supplement.sharp_join
#print axioms TwoStars.Supplement.pad_iff
#print axioms TwoStars.Supplement.restrict_lift
