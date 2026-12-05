
import json


def csv_to_records(text: str) -> list[dict]:
    """Преобразует CSV-текст в список словарей."""
    if not text.strip():
        return []

    lines = text.strip().splitlines()
    headers = [header.strip() for header in lines[0].split(",")]

    records = []

    for line in lines[1:]:
        values = [value.strip() for value in line.split(",")]
        record = dict(zip(headers, values))
        records.append(record)

    return records


def parse_settings(lines: list[str]) -> dict:
    """Разбирает настройки в формате упрощённого YAML."""
    settings = {}
    current_list = None

    for line in lines:
        # Удаляем комментарии и пробелы по краям.
        line = line.split("#", 1)[0].strip()

        # Пропускаем пустые строки.
        if not line:
            continue

        # Обрабатываем элементы списка.
        if line.startswith("- ") and current_list is not None:
            settings[current_list].append(line[2:].strip())
            continue

        # Разделяем ключ и значение.
        if ":" not in line:
            continue

        key, value = line.split(":", 1)
        key = key.strip()
        value = value.strip()

        # Пустое значение означает начало списка.
        if not value:
            settings[key] = []
            current_list = key
            continue

        current_list = None

        # Преобразуем значение в соответствующий тип.
        if value.lower() in ("true", "yes"):
            value = True
        elif value.lower() in ("false", "no"):
            value = False
        else:
            try:
                value = int(value)
            except ValueError:
                try:
                    value = float(value)
                except ValueError:
                    pass

        settings[key] = value

    return settings


def merge_by_key(
    rows: list[dict],
    extra: dict,
    key: str = "id"
) -> list[dict]:
    """Объединяет записи со справочными данными по указанному ключу."""
    result = []

    for row in rows:
        # Создаём копию исходной записи.
        merged = row.copy()

        # Получаем дополнительные данные по значению ключа.
        additional = extra.get(row.get(key), {})

        # При совпадении ключей приоритет остаётся за исходной записью.
        merged = {**additional, **merged}

        result.append(merged)

    return result


def records_to_json(records: list[dict]) -> str:
    """Преобразует список словарей в JSON."""
    return json.dumps(
        records,
        indent=2,
        sort_keys=True,
        ensure_ascii=False
    )
