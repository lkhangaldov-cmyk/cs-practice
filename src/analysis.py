from charts import draw
import numpy as np
from load_data import ROOT, load_data


def mean(values):
    return sum(values) / len(values)


def group_means(rows, key):
    groups = {}
    for row in rows:
        name = row[key]
        if name not in groups:
            groups[name] = []
        groups[name].append(row["lifeExp"])

    result = {}
    for name in sorted(groups):
        result[name] = mean(groups[name])
    return result


def by_continent(rows, year):
    selected = [row for row in rows if row["year"] == year]
    return group_means(selected, "continent")


def answers(rows):
    years = group_means(rows, "year")
    first = min(years)
    last = max(years)
    start = by_continent(rows, first)
    end = by_continent(rows, last)
    growth = {}
    for name in end:
        growth[name] = end[name] - start[name]

    leader = max(end, key=end.get)
    fastest = max(growth, key=growth.get)
    values = [row["lifeExp"] for row in rows]
    # Оценка ВВП страны в миллиардах долларов
    gdp = [row["pop"] * row["gdpPercap"] / 10**9 for row in rows]
    lines = [
        f"Строк без заголовка: {len(rows)}",
        f"Средняя ожидаемая продолжительность жизни: {mean(values):.2f} года",
        f"Средний ВВП по строкам: {mean(gdp):.2f} млрд долларов",
        "Средние по странам, лет:",
    ]
    for year in years:
        lines.append(f"{year}: {years[year]:.2f}")
    lines.append(f"Континент | {first} | {last} | прирост (лет)")
    for name in end:
        lines.append(f"{name} | {start[name]:.2f} | {end[name]:.2f} | {growth[name]:.2f}")
    lines.append(f"Лидер в {last}: {leader}, {end[leader]:.2f} года")
    lines.append(f"Максимальный рост: {fastest}, {growth[fastest]:.2f} года")
    for year, data in [(first, start), (last, end)]:
        gap = data["Europe"] - data["Asia"]
        lines.append(f"Европа минус Азия в {year}: {gap:.2f} года")
    return lines


def numpy_answers(rows):
    values = np.array([row["lifeExp"] for row in rows])
    mask = values > values.mean()
    above_average = values[mask]
    table = np.array([[row["lifeExp"], row["gdpPercap"]] for row in rows])
    return [
        "\nNumPy",
        f"Форма массива: {values.shape}",
        f"Форма маски: {mask.shape}",
        f"Среднее: {values.mean():.2f}, максимум: {values.max():.2f}",
        f"Строк выше среднего: {len(above_average)}",
        f"Форма таблицы: {table.shape}",
        "Первые три строки (lifeExp, gdpPercap):",
        str(table[:3, :2]),
    ]


def main():
    rows = load_data()
    text = "\n".join(answers(rows) + numpy_answers(rows))
    print(text)
    series = {}
    for row in rows:
        year = row["year"]
        if year not in series:
            series[year] = by_continent(rows, year)
    draw(rows, series)
    (ROOT / "results").mkdir(exist_ok=True)
    (ROOT / "results/answers.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
