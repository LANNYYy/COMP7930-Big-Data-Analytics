"""
COMP7930 Assignment 4 — Question 2a
Task: Count the number of records per continent where total deaths > 10,000,
      sorted alphabetically by continent name.

Dataset: Our World in Data — COVID-19 (owid-covid-latest.txt)
Expected CSV column order: continent, country, total_cases, total_deaths, ...

Usage:
    python q2a_continent_death_count.py --input /path/to/owid-covid-latest.txt \
                                        --output /path/to/output/

Or set INPUT_PATH / OUTPUT_PATH directly below for local testing.
"""

import argparse
from pyspark import SparkContext


def main(input_path: str, output_path: str) -> None:
    sc = SparkContext("local[5]", "Continent Death Count")

    in_file = sc.textFile(input_path)

    # Filter: keep rows where total_deaths (column index 3) > 10,000
    death = in_file.filter(lambda line: int(line.split(",")[3]) > 10_000)

    # Map: emit (continent, 1) for each record
    kv = death.map(lambda line: (line.split(",")[0], 1))

    # Reduce: sum counts per continent
    death_counts = kv.reduceByKey(lambda a, b: a + b)

    # Sort alphabetically by continent name
    death_counts = death_counts.sortByKey(ascending=True)

    death_counts.coalesce(1).saveAsTextFile(output_path)

    sc.stop()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Count high-mortality events by continent.")
    parser.add_argument("--input", default="owid-covid-latest.txt", help="Path to input text file")
    parser.add_argument("--output", default="output_q2a", help="Path to output directory")
    args = parser.parse_args()

    main(args.input, args.output)
