from pathlib import Path
import pandas as pd

#Step 1. In sales_utils.py, write load_sales(), which reads a CSV file and adds revenue = quantity × unit price, and total_by_product(), the revenue per product, best first. 
def load_sales(path):
    df = pd.read_csv(path)
    df["revenue"] = df["quantity"] * df["unit_price"]
    return df

def total_by_product(df):
    totals = df.groupby("product")["revenue"].sum()
    return totals.sort_values(ascending=False)

#Step 2. Still in sales_utils.py, add best_seller() and a self-test. The self-test runs when you run sales_utils.py itself, but not when you import it.
def best_seller(df):
    return total_by_product(df).index[0]

if __name__ == "__main__": #run only here not import
    demo = load_sales(Path(__file__).parent / "sales.csv")
    print("Self-test, best seller:", best_seller(demo))

