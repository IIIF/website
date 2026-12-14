#!/usr/bin/env python3
"""Convert a CSV file to a YAML data file.

Usage: python3 utils/csv2data2027.py input.csv output.yml

Requires PyYAML (pip install pyyaml).
"""
import argparse
import csv

import yaml
from datetime import datetime


def read_csv(path):
    """Return the CSV as a list of dicts, keyed by the header row."""
    # utf-8-sig copes with the byte order mark Excel adds to CSV exports
    with open(path, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def convert(rows):
    """Turn the CSV rows into the structure to write out as YAML."""
    # TODO: rename columns / group rows into sessions here
    for row in rows:
        row['Title'] = row['Title'].strip()
        row['Date'] = datetime.strptime(row['Date'], "%m/%d/%y").strftime("%Y-%m-%d")
    return rows


def write_yaml(data, path):
    with open(path, "w", encoding="utf-8") as f:
        yaml.safe_dump(data, f, allow_unicode=True, sort_keys=False)


def main():
    parser = argparse.ArgumentParser(description="Convert a CSV file to a YAML data file")
    parser.add_argument("input", help="CSV file to read")
    parser.add_argument("output", help="YAML file to write (overwritten if it exists)")
    args = parser.parse_args()

    rows = read_csv(args.input)
    write_yaml(convert(rows), args.output)
    print(f"Converted {len(rows)} rows to {args.output}")


if __name__ == "__main__":
    main()
