#!/usr/bin/env python3
"""Convert CSV data into JSON format."""
import csv
import json


def convert_csv_to_json(csv_filename):
    """Read rows from a CSV file using DictReader and write them to data.json."""
    try:
        with open(csv_filename, "r", encoding="utf-8", newline="") as csv_file:
            reader = csv.DictReader(csv_file)
            rows = list(reader)

        with open("data.json", "w", encoding="utf-8") as json_file:
            json.dump(rows, json_file, indent=4)

        return True
    except Exception:
        return False
