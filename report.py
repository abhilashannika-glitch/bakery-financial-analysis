"""Generate a standalone interactive report."""
import csv
import json
from pathlib import Path

root = Path(__file__).resolve().parent

def compare(prices, batch=100, cost=200, fee=6000, change=0):
    # Money in cents. Round demand half up to whole pastries.
    for price, base in prices:
        demand = (base * (100 + change) + 50) // 100
        sold = min(batch, demand)
        yield price, demand, sold, batch - sold, price * sold - batch * cost - fee

if __name__ == '__main__':
    from decimal import Decimal
    with (root / 'pricing.csv').open() as f:
        prices = [(int(Decimal(r['price']) * 100), int(r['estimated_demand']))
                  for r in csv.DictReader(f)]
    best = [max(compare(prices, change=x), key=lambda r:r[-1])
            for x in (-30,-15,0,15,30)]
    for row in best:
        print(row)
    template = (root / 'template.txt').read_text()
    (root / 'index.html').write_text(template.replace('DATA_HERE', json.dumps(prices)))
