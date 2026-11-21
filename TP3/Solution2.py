from pathlib import Path
import pandas as pd
DATA = Path(__file__).parent

#Step 1. Read the file with the days as the index, and print the first 3 days with head().  
sales = pd.read_csv(DATA / "cafe_sales.csv", index_col="day")["cups"]
print(sales.head(3))

#Step 2. Print the total, the mean and the median number of cups.  
print("Total : ", sales.sum())
print("Mean : ", round(sales.mean(),1))
print("Median : ", sales.median())

#Step 3. Busy days: 150 cups or more. Quiet days: fewer than 100. True counts as 1, so sum() counts days. 
busy = sales[sales >= 150]
print("Busy days :", busy.index.tolist())
print("Quiet days:", (sales < 100).sum())

#Step 4. Sort from the best day to the worst and keep the top 3.  
top3 = sales.sort_values(ascending=False).head(3)
print("Top 3:", top3.to_dict())

#Step 5. Share of the week sold at the weekend: select two labels at once with a list.  
weekend = sales[["Sat", "Sun"]].sum()
print("Weekend share:", round(weekend / sales.sum() * 100, 1), "%")