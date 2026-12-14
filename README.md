# Bakery pricing and inventory

Would selling out be better than having 15 pastries left?

With the sample demand estimates, selling 100 at $4.50 earns $190 after costs. Selling 85 at $5.50 earns $207.50. Both batches cost $260 to make and bring to market. The extra $17.50 depends on just four sales. At 81 sales the higher price falls behind.

![Interactive report preview](preview.png)

## Try it
Download the repository ZIP, unzip it and open index.html in a browser. No installation needed. Change demand to +30% and the best tested price moves to $6. Change the batch size to see the effect of running out.

## Reproduce the comparison
Run python3 report.py with Python 3.9+ to rebuild index.html from pricing.csv and template.txt. Prices are in dollars in the CSV. The terminal prints price in cents, demand, units sold, leftovers and profit in cents for five demand scenarios, from −30% to +30%. The browser recalculates in JavaScript. The preview shows the original assumptions.

Sales equal the smaller of demand and batch size. Profit equals sales revenue less the cost of every pastry baked and the fixed fee. Under these assumptions a smaller batch can save money but may leave demand unmet.

## Limits and authorship
Independent student practice project with fictional inputs. No bakery provided data or endorsed the results. A real analysis would need observed sales, stockout times, carryover value and full costs. ChatGPT assisted with the code, interface and documentation. I ran the Python scenarios and checked the premium pricing calculations by hand.
