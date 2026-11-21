from pathlib import Path
import pandas as pd
DATA = Path(__file__).parent

#Step 1. Read students.csv and create an output folder next to your script for the files you save.
df = pd.read_csv(DATA / "students.csv")
out_dir = DATA / "Create New File"
out_dir.mkdir(exist_ok=True)

#Step 2. Save the table to CSV without the index, read it back, and check that nothing changed.  
df.to_csv(out_dir / "students_copy.csv", index=False) #ignore 1,2,3
back = pd.read_csv(out_dir / "students_copy.csv")
print("CSV identical    :", back.equals(df))

#Step 3. Save an Excel file with two sheets. sheet_name=None reads every sheet into a dictionary.  
by_major = df.groupby("major")["gpa"].mean().round(2)
with pd.ExcelWriter(out_dir / "students.xlsx") as writer:
    df.to_excel(writer, sheet_name="all", index=False)
    by_major.to_excel(writer, sheet_name="by_major")
    #copy and save

sheets = pd.read_excel(out_dir / "students.xlsx", sheet_name=None)
print("Sheets       :", list(sheets))
print("Excel identical:", sheets["all"].equals(df))

#Step 4. Save the honours students (GPA ≥ 3.7) as JSON, one record per student.  
honours = df[df["gpa"] >= 3.7]
honours.to_json(out_dir / "honours.json", orient="records", indent=2)
print("From JSON:", pd.read_json(out_dir / "honours.json")["name"].tolist())

#Step 5. Save the CSV again, this time with the index, and look at the columns you get back.  
df.to_csv(out_dir / "with_index.csv") #count 0,1,2,...
print(pd.read_csv(out_dir / "with_index.csv").columns.tolist()[:3])