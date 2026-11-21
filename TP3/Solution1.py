from pathlib import Path
import pandas as pd
DATA = Path(__file__).parent

#Step 1:  Read the file. index_col="product" makes the names the index; ["price"] keeps one column, which is a Series. 
prices = pd.read_csv(DATA / "prices.csv", index_col="product")["price"]
print(prices)

#Step 2:  Read one price by its label, and count the products. 
print("Price of a pen:", prices["pen"])
print("Number of products:", len(prices))

#Step 3:  Most expensive and cheapest product: idxmax() gives the label of the largest value.
print("Most expensive:", prices.idxmax(), prices.max())
print("Cheapest     :", prices.idxmin(), prices.min())

#Step 4: Keep only the products above the mean price. A condition inside [ ] filters the Series.  
mean = prices.mean()
print("Mean price:", round(mean,2))
print("Above the mean:", prices[prices > mean].index.tolist())

#Step 5: Maths on the whole Series, with no loop: riel (1 USD = 4,100 riel) and a 10 % discount.  
print("Pen in riel:", prices["pen"] * 4100)
print("After 10% off:", (prices * 0.9).round(2).tolist())