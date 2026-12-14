EXTENDS Naturals
VARIABLES count
Init == count = 0
Next == count' = count + 1
Inv == count >= 0
Spec == Init /\ [][Next]_count
THEOREM Spec => []Inv
