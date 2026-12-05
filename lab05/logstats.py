from collections import Counter

LEVELS = {"DEBUG", "INFO", "WARNING", "ERROR"}


def parse_event(line: str) -> dict:
    """Разбирает строку журнала и возвращает time, level и message."""
    parts = line.strip().split(maxsplit=2)

    if len(parts) != 3:
        raise ValueError("Некорректный формат строки")

    event_time, level, message = parts

    if level not in LEVELS or not message:
        raise ValueError("Некорректный уровень или пустое сообщение")

    return {
        "time": event_time,
        "level": level,
        "message": message,
    }


def count_levels(lines) -> dict:
    """Подсчитывает количество записей каждого уровня."""
    counts = {
        "BROKEN": 0,
        "DEBUG": 0,
        "ERROR": 0,
        "INFO": 0,
        "WARNING": 0,
    }

    for line in lines:
        if not line.strip():
            continue

        try:
            event = parse_event(line)
        except ValueError:
            counts["BROKEN"] += 1
        else:
            counts[event["level"]] += 1

    return counts


def top_errors(lines, n: int) -> list[list]:
    """Возвращает n наиболее частых сообщений уровня ERROR."""
    errors = Counter()

    for line in lines:
        if not line.strip():
            continue

        try:
            event = parse_event(line)
        except ValueError:
            continue

        if event["level"] == "ERROR":
            errors[event["message"]] += 1

    return [
        [message, amount]
        for message, amount in sorted(
            errors.items(),
            key=lambda item: (-item[1], item[0])
        )[:max(0, n)]
    ]


def format_report(counts: dict, errors: list[list]) -> str:
    """Формирует текстовый отчёт с уровнями по алфавиту."""
    lines = ["Отчёт по журналу", ""]

    for level in sorted(counts):
        lines.append(f"{level}: {counts[level]}")

    lines.extend(["", "Частые ошибки:"])

    for message, amount in errors:
        lines.append(f"- {message} — {amount}")

    return "\n".join(lines) + "\n"
