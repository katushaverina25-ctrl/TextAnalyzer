
from text_analyzer import (
    count_characters,
    count_words,
    count_sentences,
    find_longest_word,
    find_most_common_words,
)


def test_count_characters():
    """Проверяет подсчёт символов."""
    assert count_characters("Python") == 6
    assert count_characters("") == 0


def test_count_words():
    """Проверяет подсчёт слов."""
    assert count_words("Я изучаю Python") == 3
    assert count_words("") == 0


def test_count_sentences():
    """Проверяет подсчёт предложений."""
    assert count_sentences("Привет. Как дела. Отлично.") == 3
    assert count_sentences("") == 0


def test_find_longest_word():
    """Проверяет поиск самого длинного слова."""
    assert find_longest_word("Я изучаю программирование") == "программирование"
    assert find_longest_word("") == ""


def test_find_most_common_words():
    """Проверяет поиск часто встречающихся слов."""
    result = find_most_common_words("Python полезен. Python интересен.")

    assert result[0] == ("python", 2)
    assert len(result) <= 5


def test_find_most_common_words_limit():
    """Проверяет ограничение количества результатов."""
    result = find_most_common_words(
        "яблоко груша банан апельсин лимон",
        limit=3,
    )

    assert len(result) == 3
