from pathlib import Path


def save_report(
    report_text: str,
    filename: str = "analysis_report.txt",
) -> bool:
    """Сохраняет результаты анализа в текстовый файл.

    Args:
        report_text: Текст отчёта.
        filename: Имя файла для сохранения.

    Returns:
        True, если файл сохранён успешно, иначе False.
    """
    report_path = Path(filename)

    try:
        report_path.write_text(report_text, encoding="utf-8")
        return True
    except OSError as error:
        print(f"Ошибка при сохранении отчёта: {error}")
        return False