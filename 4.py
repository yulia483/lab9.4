def group_anagrams(words: list[str]) -> list[list[str]]:
    # Словарь для группировки: ключ — кортеж отсортированных букв, значение — список исходных слов
    anagrams: dict[tuple[str, ...], list[str]] = {}

    for word in words:
        # Сортируем буквы слова и превращаем в кортеж (список нельзя сделать ключом словаря, так как он изменяемый)
        key = tuple(sorted(word.lower()))
        # Если ключа ещё нет, setdefault создаст пустой список, а append добавит туда слово
        anagrams.setdefault(key, []).append(word)

    return list(anagrams.values())

words_list = ["сон", "нос", "кот", "ток", "кто", "питон"]
print("Группы анаграмм:", group_anagrams(words_list))