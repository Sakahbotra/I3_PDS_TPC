from pathlib import Path
import pandas as pd
DATA = Path(__file__).parent

#Step 1. Read students.csv and add the GPA as a percentage of 4.0, rounded to 1 decimal.  
import numpy as np

df = pd.read_csv(DATA / "students.csv")
df["gpa_percentage"] = (df["gpa"] / 4.0 * 100).round(1)

#Step 2. Add a letter grade with a nested np.where(condition, if_true, if_false): A when GPA ≥ 3.7, B when GPA ≥ 3.3, otherwise C.
df["grade"] = np.where(df["gpa"] >= 3.7, "A", 
                       np.where(df["gpa"] >= 3.3, "B", 
                                "C"))

#Step 3. Write a function for the age group and run it on every age with apply().  
def age_group(age):
    if age <20:
        return "teen"
    elif age <=21:
        return "20-21"
    else:
        return "22+"

df["age_group"] = df["age"].apply(age_group)

#Step 4. Build a student code such as CS-101 by joining text. The number must become text first, with astype(str). 
df["code"] = df["major"] + "-" + df["id"].astype(str)

#Step 5. Print the name and the four new columns.  
print(df[["name", "gpa_percentage", "grade", "age_group", "code"]])