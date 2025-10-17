from itertools import product

def logical_and(a, b): return a and b
def implication(a, b): return (not a) or b

def analyze_formula(vars, expr):
    results = []
    for values in product([False, True], repeat=len(vars)):
        env = dict(zip(vars, values))
        results.append(expr(env))
    if all(results):
        return "Тавтология"
    elif not any(results):
        return "Противоречие"
    else:
        return "Выполнимо (не тавтология и не противоречие)"

# описание выражения
def expr(env):
    A, B, C = env["A"], env["B"], env["C"]
    return implication(A, logical_and(B, C))

# список переменных
vars = ["A", "B", "C"]


# проверка
print("Результат анализа формулы A -> (B and C):")
print(analyze_formula(vars, expr))
