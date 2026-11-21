from pathlib import Path
import pandas as pd
DATA = Path(__file__).parent

#Step 1. Read students.csv. One column gives a Series; a list of columns gives a DataFrame.  
df = pd.read_csv(DATA / "students.csv")
print(df["name"].tolist())

#Step 2. With .loc[rows, columns], select the rows 0 to 2 and the columns name and major.  
print(df.loc[0:2, ["name", "major"]])

#Step 3. With .iloc, select the last 2 rows and the first 3 columns, by position.  
print(df.iloc[-2:, :3])

#Step 4. Put a condition inside .loc to get the GPA of Malis as one number.  
gpa = df.loc[df["name"] == "Malis", "gpa"].item()
print("GPA of Malis:", gpa)

#Step 5. Make the names the index with set_index(), then read one cell by its labels.  
by_name = df.set_index("name")
print("Rith lives in", by_name.loc["Rith", "city"])