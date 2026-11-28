import sys

from stats import average_by_city, read_valid, warmest_city


def main():
    lines = sys.stdin.read().splitlines()

    records = read_valid(lines)
    non_empty_count = sum(1 for line in lines if line.strip())
    invalid_count = non_empty_count - len(records)

    averages = average_by_city(records)
    city = warmest_city(records)

    print(len(records))
    print(invalid_count)
    print(f"{averages[city]:.1f}" if city else "0.0")


if __name__ == "__main__":
    main()
