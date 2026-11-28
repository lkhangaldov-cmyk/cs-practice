def parse_record(line: str) -> dict:
    """Разбирает строку журнала и возвращает запись в виде словаря."""
    fields = line.split(";")
    if len(fields) != 3:
        raise ValueError("В записи должно быть ровно три поля")

    city, temp_text, date = (field.strip() for field in fields)

    if not city:
        raise ValueError("Не указан город")
    if not date:
        raise ValueError("Не указана дата")

    try:
        temperature = float(temp_text)
    except ValueError:
        raise ValueError("Температура должна быть числом") from None

    return {
        "city": city,
        "temperature": temperature,
        "date": date,
    }


def read_valid(lines: list[str]) -> list[dict]:
    """Возвращает корректные записи, пропуская пустые и ошибочные строки."""
    records = []

    for line in lines:
        if not line.strip():
            continue

        try:
            records.append(parse_record(line))
        except ValueError:
            continue

    return records


def average_by_city(records: list[dict]) -> dict:
    """Вычисляет среднюю температуру для каждого города, округляя до десятых."""
    totals = {}
    counts = {}

    for record in records:
        city = record["city"]
        temperature = record["temperature"]

        totals[city] = totals.get(city, 0.0) + temperature
        counts[city] = counts.get(city, 0) + 1

    return {
        city: round(totals[city] / counts[city], 1)
        for city in totals
    }


def warmest_city(records: list[dict]) -> str:
    """Возвращает город с самой высокой средней температурой."""
    averages = average_by_city(records)

    if not averages:
        return ""

    return min(averages, key=lambda city: (-averages[city], city))
