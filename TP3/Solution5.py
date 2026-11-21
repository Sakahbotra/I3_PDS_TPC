from pathlib import Path
import pandas as pd
DATA = Path(__file__).parent

#Step 1. Read students.csv and keep the students with a GPA of 3.7 or more.
df = pd.read_csv(DATA / "students.csv")
print(df[df["gpa"] >= 3.7][["name", "gpa"]])

#Step 2. Combine two conditions with & (and). Put each condition in parentheses.  
cs_young = df[(df["major"] == "CS") & (df["age"] < 22)]
print(cs_young[["name", "major", "age"]])

#Step 3. Students from Siem Reap or Kampot: isin() checks each value against a list.  
south = df[df["city"].isin(["Siem Reap", "Kampot"])]
print("Siemp Reap or Kampot:", south["name"].tolist())

#Step 4. The 3 best students: sort by GPA from high to low and keep the first 3 rows.  
print(df.sort_values("gpa", ascending=False).head(3)[["name", "gpa"]])

#Step 5. Sort by two columns: major from A to Z, then GPA from high to low inside each major.  
ranked = df.sort_values(["major", "gpa"], ascending=[True, False])
print(ranked["name"].tolist())