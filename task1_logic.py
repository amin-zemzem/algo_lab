def logical_and(a: bool, b: bool) -> bool:
    """Операция И"""
    return a and b

def logical_or(a: bool, b: bool) -> bool:
    """Операция ИЛИ"""
    return a or b

def logical_not(a: bool) -> bool:
    """Операция НЕ"""
    return not a

def implication(a: bool, b: bool) -> bool:
    """Импликация: a → b"""
    return (not a) or b

def equivalence(a: bool, b: bool) -> bool:
    """Эквивалентность: a ↔ b"""
    return a == b

# Проверим работу функций:
if __name__ == "__main__":
    print("A  B  AND  OR  ->  <->")
    for A in [False, True]:
        for B in [False, True]:
            print(f"{A:5} {B:5} {logical_and(A,B):5} {logical_or(A,B):5} {implication(A,B):5} {equivalence(A,B):5}")
