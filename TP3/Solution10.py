from pathlib import Path
import pandas as pd
DATA = Path(__file__).parent

#Step 1. Read students.csv and scores.csv. Student 109 is not in df, and some students of df have no scores. 
df = pd.read_csv(DATA / "students.csv")
scores = pd.read_csv(DATA / "scores.csv")

#Step 2. Join the two tables on id. An inner join keeps only the ids found in both tables.  
merged = pd.merge(df[["id", "name"]], scores, on = "id", how = "inner")
merged["total"] = merged["python"] + merged["stats"]
print(merged.sort_values("total", ascending = False))

#Step 3. A left join keeps every student of df. Students without scores get NaN.  
left = pd.merge(df[["id", "name"]], scores, on = "id", how = "left")
print("No scores yet:", left[left["python"].isna()]["name"].tolist())

#Step 4. Read new_students.csv and add the two new students under the table with concat.  
new = pd.read_csv(DATA / "new_students.csv")
everyone = pd.concat([df, new], ignore_index=True)
print("Shape after concat:", everyone.shape)
print(everyone.tail(3))