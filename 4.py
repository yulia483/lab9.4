def group_anagrams(words: list[str]) -> list[list[str]]:
    # Словарь для группировки: ключ — кортеж отсортированных букв, значение — список исходных слов
    anagrams: dict[tuple[str, ...], list[str]] = {}

    for word in words:
        # Сортируем буквы слова и превращаем в кортеж (список нельзя сделать ключом словаря, так как он изменяемый)
        key = tuple(sorted(word.lower()))