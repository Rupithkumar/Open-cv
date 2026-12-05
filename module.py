"""Render JSON product records from a local file or an HTTPS endpoint."""

import argparse
import json
from pathlib import Path
from urllib.request import urlopen

from tabulate import tabulate


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", nargs="?", default="https://fakestoreapi.com/products")
    args = parser.parse_args()
    try:
        if args.source.startswith("https://"):
            with urlopen(args.source, timeout=10) as response:
                records = json.load(response)
        else:
            records = json.loads(Path(args.source).read_text(encoding="utf-8"))
        if not isinstance(records, list) or not all(isinstance(r, dict) for r in records):
            raise ValueError("Expected a JSON array of product objects")
    except (OSError, ValueError) as exc:
        parser.exit(1, f"Could not load products: {exc}\n")
    keys = ["id", "title", "price", "description", "category", "image", "rating"]
    print(tabulate([[product.get(k, "") for k in keys] for product in records], headers=keys, tablefmt="grid"))


if __name__ == "__main__":
    main()
