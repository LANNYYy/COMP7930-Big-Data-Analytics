"""
COMP7930 Assignment 4 — Question 2b
Task: Compute the COVID-19 death rate (deaths / total_cases) for every country,
      rounded to 3 decimal places, sorted alphabetically by country name.

Dataset: Our World in Data — COVID-19 (owid-covid-latest.txt)
Expected CSV column order: continent, country, total_cases, total_deaths, ...

Usage:
    python q2b_country_death_rate.py --input /path/to/owid-covid-latest.txt \
                                     --output /path/to/output/
"""

import argparse
from pyspark import SparkContext


def parse_death_rate(line: str):
    """Return (country, death_rate) tuple from a CSV line."""
    parts = line.split(",")
    country = parts[1]
    total_cases = float(parts[2])
    total_deaths = float(parts[3])
    rate = total_deaths / total_cases if total_cases > 0 else 0.0
    return (country, round(rate, 3))


def main(input_path: str, output_path: str) -> None:
    sc = SparkContext("local[5]", "Country Death Rate")

    in_file = sc.textFile(input_path)

    # Map: (country, death_rate) — each country appears once, no reduce needed
    death_rate = in_file.map(parse_death_rate)

    # Sort alphabetically by country name
    death_rate = death_rate.sortByKey(ascending=True)

    death_rate.coalesce(1).saveAsTextFile(output_path)

    sc.stop()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Compute COVID-19 death rate per country.")
    parser.add_argument("--input", default="owid-covid-latest.txt", help="Path to input text file")
    parser.add_argument("--output", default="output_q2b", help="Path to output directory")
    args = parser.parse_args()

    main(args.input, args.output)
