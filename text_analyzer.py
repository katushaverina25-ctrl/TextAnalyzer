from collections import Counter
def count_characters(text: str) -> int:
    """Подсчитывает количество символов в тексте."""
    return len(text)
def count_words(text: str) -> int:
    """Подсчитывает количество слов в тексте."""
    return len(text.split())
def count_sentences(text: str) -> int:
    """Подсчитывает количество предложений в тексте."""
    sentences = [
        sentence
        for sentence in text.split(".")
        if sentence.strip()
    ]
    return len(sentences)
def find_longest_word(text: str) -> str:
    """Находит самое длинное слово в тексте."""
    words = [
        word.strip(".,!?;:()\"'")
        for word in text.split()
    ]

    words = [word for word in words if word]

    if not words:
        return ""

    return max(words, key=len)
def find_most_common_words(text: str, limit: int = 5) -> list[tuple[str, int]]:
    """Находит наиболее часто встречающиеся слова."""
    words = [
        word.lower().strip(".,!?;:()\"'")
        for word in text.split()
    ]

    words = [word for word in words if word]

    counter = Counter(words)

    return counter.most_common(limit)