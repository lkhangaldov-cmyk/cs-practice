import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def load_data():
    rows = []
    with open(ROOT / "data/source.csv", encoding="utf-8", newline="") as file:
        for row in csv.DictReader(file):
            row["year"] = int(row["year"])
            row["lifeExp"] = float(row["lifeExp"])
            row["pop"] = int(row["pop"])
            row["gdpPercap"] = float(row["gdpPercap"])
            rows.append(row)
    return rows
