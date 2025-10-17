def build_bad_char_table(pattern: str):
    """
    Создаёт таблицу смещений для символов шаблона.
    """
    table = {}
    m = len(pattern)
    for i, ch in enumerate(pattern):
        table[ch] = m - 1 - i
    return table

def simplified_boyer_moore(text: str, pattern: str, case_sensitive: bool = True):
    """
    Возвращает список индексов всех вхождений pattern в text.
    """
    if not pattern:
        return list(range(len(text) + 1))
    
    if not case_sensitive:
        text = text.lower()
        pattern = pattern.lower()

    n, m = len(text), len(pattern)
    bad = build_bad_char_table(pattern)
    result = []
    i = 0

    while i <= n - m:
        j = m - 1
        while j >= 0 and pattern[j] == text[i + j]:
            j -= 1
        if j < 0:
            result.append(i)
            i += 1  # сдвигаемся на 1 после успешного совпадения
        else:
            shift = bad.get(text[i + j], m)
            i += max(1, shift - (m - 1 - j))
    return result



# --- Пример использования ---
if __name__ == "__main__":
    text = "This is an example. Example: exAmple with spaces."
    pattern = "Example"

    print("Текст:", text)
    print("Шаблон:", pattern)
    print("Поиск с учётом регистра:", simplified_boyer_moore(text, pattern, case_sensitive=True))
    print("Поиск без учёта регистра:", simplified_boyer_moore(text, pattern, case_sensitive=False))
