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
