
from text_analyzer import (
    count_characters,
    count_words,
    count_sentences,
    find_longest_word,
    find_most_common_words,
)
from report import save_report


def main() -> None:
    """Запускает анализ текста и сохраняет отчёт."""
    print("=== TEXT ANALYZER ===")

    text = input("Введите текст для анализа: ")

    if not text.strip():
        print("Ошибка: текст не должен быть пустым.")
        return

    longest_word = find_longest_word(text)
    common_words = find_most_common_words(text)

    report_lines = [
        "=== РЕЗУЛЬТАТЫ АНАЛИЗА ===",
        f"Количество символов: {count_characters(text)}",
        f"Количество слов: {count_words(text)}",
        f"Количество предложений: {count_sentences(text)}",
        f"Самое длинное слово: {longest_word}",
        "",
        "Пять самых частых слов:",
    ]

    for word, count in common_words:
        report_lines.append(f"{word}: {count}")

    report_text = "\n".join(report_lines)

    print("\n" + report_text)

    if save_report(report_text):
        print("\nОтчёт сохранён в файл analysis_report.txt")
    else:
        print("\nНе удалось сохранить отчёт.")


if __name__ == "__main__":
    main()
