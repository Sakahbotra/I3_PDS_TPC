from pathlib import Path
import pandas as pd
DATA = Path(__file__).parent

#Step 1. Read the file and print the shape of the table (rows, columns).
df = pd.read_csv(DATA / "students.csv")
print("Shape:", df.shape)

#Step 2. Preview the first 3 rows with head().  
print(df.head(3))

#Step 3. List the column names and count the students.  
print("Columns:", df.columns.tolist())
print("Students:", len(df))

#Step 4. Summarise the numeric columns age and gpa with describe().  
print(df[["age", "gpa"]].describe().round(2))

#Step 5. Which majors are there, and how many students are in each?  
print("Majors:", df["major"].unique().tolist())
print(df["major"].value_counts())