"""Print the bundled employee records as a table."""

import argparse
from pathlib import Path

import pandas as pd
from tabulate import tabulate


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path, nargs="?", default=Path(__file__).with_name("data.json"))
    args = parser.parse_args()
    print(tabulate(pd.read_json(args.file), headers="keys", showindex=False, tablefmt="grid"))


if __name__ == "__main__":
    main()
