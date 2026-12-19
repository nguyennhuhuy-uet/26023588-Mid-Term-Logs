def uses_only(word: str, available: str) -> bool:
    allowed= set(available.lower())
    return all(ch in allowed for ch in word.lower())

def uses_all(word: str, required: str) -> bool:
    word_chars= set(word.lower())
    return all(ch in word_chars for ch in required.lower())

word = input()
letters = input()
print(uses_only(word, letters))
print(uses_all(word, letters))