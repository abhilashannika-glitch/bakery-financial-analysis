# Bakery break-even analysis

Can a bakery cover a $60 market fee selling pastries at $5 each? This practice project uses fictional figures. No client work or real savings are claimed.

## Run the example

With Python 3, run `python3 analysis.py` from this folder. No packages are required. Edit the inputs in scenarios.csv to test a different assumption.

## What the numbers mean

At $2 variable cost per pastry, each sale contributes $3 toward the fee. Selling 20 covers the fee. If cost rises to $2.50, the threshold rises to 24. With only 22 sales the modeled result drops from +$6 to −$5. That makes cost per unit worth checking before booking the market.

The calculation assumes each pastry made is sold. It excludes unlisted labor, taxes, overhead and waste. This is contribution after a fee, not total business profit. If price is at or below unit cost, additional sales cannot cover a positive fee.

## Practice before showing this work

This starter was generated with ChatGPT. Keep that disclosure and describe your own changes accurately.

- Predict the result at a $4.50 price before running the script. Add your own row and check it.
- Extend the model for unsold inventory. At 25 baked and 22 sold, use 25 for ingredient costs and 22 for revenue.
- Write a short explanation of what changed and which assumptions an owner would need to verify. Label all invented costs. Never include customer records.
