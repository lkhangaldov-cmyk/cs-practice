from pathlib import Path

from logstats import count_levels, format_report, top_errors


def main():
    filename = input().strip()
    log_path = Path(filename)

    # Относительный путь ищем рядом с main.py.
    if not log_path.is_absolute():
        log_path = Path(__file__).parent / log_path

    # Первый проход: подсчёт количества записей каждого уровня.
    with open(log_path, "r", encoding="utf-8") as log:
        counts = count_levels(log)

    total = sum(counts[level] for level in ("DEBUG", "INFO", "WARNING", "ERROR"))
    error_count = counts["ERROR"]
    broken_count = counts["BROKEN"]

    print(total)
    print(error_count)
    print(broken_count)

    # Второй проход: поиск трёх наиболее частых сообщений ERROR.
    with open(log_path, "r", encoding="utf-8") as log:
        errors = top_errors(log, 3)

    report = format_report(counts, errors)
    report_path = Path(__file__).with_name("report.txt")

    with open(report_path, "w", encoding="utf-8") as report_file:
        report_file.write(report)


if __name__ == "__main__":
    main()
