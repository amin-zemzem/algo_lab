from itertools import product

def logical_and(a, b): return a and b
def implication(a, b): return (not a) or b

# список переменных
variables = ["A", "B", "C"]

print("A  B  C  |  A -> (B and C)")
print("---------------------------")

# product([False, True], repeat=3) даёт все комбинации 0/1 для A,B,C
for A, B, C in product([False, True], repeat=3):
    expr_value = implication(A, logical_and(B, C))
    print(f"{int(A)}  {int(B)}  {int(C)}  |      {int(expr_value)}")
