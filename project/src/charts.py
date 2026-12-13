import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from load_data import ROOT

names = {"Africa": "Африка", "Americas": "Америка", "Asia": "Азия",
         "Europe": "Европа", "Oceania": "Океания"}
colors = ["#ae4a2d", "#6656ac", "#008477", "#2268ab", "#ad7400"]


def save(fig, ax, filename, title, xlabel, ylabel):
    ax.set_title(title, loc="left", pad=15, weight="bold", color="#16324b")
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    ax.set_axisbelow(True)
    ax.grid(axis="y", alpha=0.2)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    fig.savefig(ROOT / "charts" / filename, dpi=160, bbox_inches="tight")
    plt.close(fig)


def draw(rows, series):
    (ROOT / "charts").mkdir(exist_ok=True)
    years = sorted(series)
    last = years[-1]
    fig, ax = plt.subplots(figsize=(9, 5))
    for name, color in zip(names, colors):
        values = [series[y][name] for y in years]
        ax.plot(years, values, "o-", label=names[name], color=color, markersize=4)
    ax.set_xticks(years)
    ax.legend(ncol=3, frameon=False, loc="lower right")
    save(fig, ax, "trend.png", "Ожидаемая продолжительность жизни при рождении",
         "Год", "Среднее по странам, лет")

    fig, ax = plt.subplots(figsize=(8, 4))
    growth = [series[last][k] - series[years[0]][k] for k in names]
    bars = ax.bar(list(names.values()), growth, color=colors, width=0.65)
    ax.set_ylim(0, max(growth) * 1.15)
    for bar, value in zip(bars, growth):
        ax.text(bar.get_x() + bar.get_width()/2, value + 0.4, f"{value:.2f}", ha="center")
    save(fig, ax, "growth.png", f"Прирост ожидаемой продолжительности жизни за {years[0]}–{last} гг.",
         "Континент", "Изменение среднего, лет")

    recent = [row for row in rows if row["year"] == last]
    fig, ax = plt.subplots(figsize=(8, 4))
    bounds = range(35, 86, 5)
    counts, edges, bars = ax.hist([row["lifeExp"] for row in recent], bins=bounds,
                                 color="#008477", edgecolor="white")
    ax.set_xticks(bounds)
    ax.set_ylim(0, max(counts) + 5)
    ax.bar_label(bars, padding=3)
    save(fig, ax, "hist.png", f"Распределение стран в {last} году",
         "Ожидаемая продолжительность жизни, лет", "Число стран")

    fig, ax = plt.subplots(figsize=(8, 5))
    for name, color in zip(names, colors):
        group = [row for row in recent if row["continent"] == name]
        x = [row["gdpPercap"] for row in group]
        y = [row["lifeExp"] for row in group]
        ax.scatter(x, y, color=color, label=names[name], alpha=0.8)
    ax.legend(frameon=False, loc="lower right")
    save(fig, ax, "scatter.png", f"ВВП на душу населения и продолжительность жизни в {last} году",
         "ВВП на человека, долл. США", "Ожидаемая продолжительность жизни, лет")
