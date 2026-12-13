"""Illustrative single-product economics. All money is in dollars."""
import csv
from decimal import Decimal
from math import ceil
from pathlib import Path


def evaluate(price, cost, fee, sold):
    if min(price, cost, fee, sold) < 0:
        raise ValueError("Use nonnegative inputs")
    margin = price - cost
    threshold = 0 if fee == 0 else ceil(fee / margin) if margin > 0 else None
    return threshold, margin * sold - fee


if __name__ == "__main__":
    with Path(__file__).with_name("scenarios.csv").open(newline="") as source:
        for row in csv.DictReader(source):
            units, result = evaluate(Decimal(row["price"]), Decimal(row["unit_cost"]),
                                     Decimal(row["fee"]), int(row["sold"]))
            label = units if units is not None else "unreachable"
            print(f"{row['case']} | break-even units: {label} | after fee: ${result:.2f}")
