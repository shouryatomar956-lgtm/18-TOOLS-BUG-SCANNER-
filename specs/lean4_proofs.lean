def safeSubtract (a b : Nat) (h : b ≤ a) : Nat :=
  a - b

theorem safeSubtract_le (a b : Nat) (h : b ≤ a) : safeSubtract a b h ≤ a := by
  unfold safeSubtract
  omega
