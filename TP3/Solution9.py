from pathlib import Path
import pandas as pd
DATA = Path(__file__).parent

#Step 1. Read students.csv and compute the mean GPA of each major.  
df = pd.read_csv(DATA / "students.csv")
print(df.groupby("major")["gpa"].mean().round(2))

#Step 2. Build a summary table with agg(). Each new column is written name=(column, function).  
summary = df.groupby("major").agg(
    students = ("name", "count"),
    mean_gpa = ("gpa", "mean"),
    max_gpa = ("gpa", "max"),
    mean_age = ("age", "mean")
).round(2)
print(summary)

#Step 3. Group by two columns, then unstack() turns the genders into columns.  
print(df.groupby(["major", "gender"])["gpa"].mean().round(2).unstack())

#Step 4. Find the best student of each major. idxmax() gives the row label of the best GPA in each group. 
best_rows = df.groupby("major")["gpa"].idxmax()
print(df.loc[best_rows, ["major", "name", "gpa"]])