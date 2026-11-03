#!/usr/bin/env python3.13

"""
Usage:
./csv_to_json.py [source.csv] [dest.jsonl]

For example, from util/:
./csv_to_json.py ../content/facts.csv ../scouts_quiz/data/facts.jsonl
"""

import sys
import csv
import jsonlines


def sanitize(args: list) -> bool:
    """Checks command line arguments:
      - have enough arguments
      - source: exist, is a .csv, readable
      - destination: name has .json, target folder exists (optional)
    """
    nargs = len(args)
    if nargs != 3:
        print("Unexpected argument count:", nargs)
        return False
    source  = args[1]
    dest = args[2]
    if source[-4:] != ".csv":
        print("Source is not a .csv file.")
        return False
    if dest[-6:] != ".jsonl":
        print("Destination is not a .jsonl file.")
        return False
    return True


def main(args: list):
    if not sanitize(args):
        return "Sanitization error."
    source, dest = args[1], args[2]
    with open(source, mode='r', newline='', encoding='utf-8') as csvfile, jsonlines.open(dest, mode='w') as writer:
        for row in csv.DictReader(csvfile):
            writer.write(row)


if __name__ == '__main__':
    main(sys.argv) # ./csv_to_json.py ../content/facts.csv ../scouts_quiz/data/facts.jsonl