from z3 import Int, Solver, sat


def verify_non_negative_balance() -> str:
    balance = Int("balance")
    withdrawal = Int("withdrawal")
    solver = Solver()
    solver.add(balance == 100)
    solver.add(withdrawal >= 0)
    solver.add(withdrawal <= balance)
    solver.add(balance - withdrawal < 0)
    if solver.check() == sat:
        return "COUNTEREXAMPLE_FOUND"
    return "VERIFIED"


if __name__ == "__main__":
    print(verify_non_negative_balance())
  
