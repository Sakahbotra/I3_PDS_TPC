from pathlib import Path
import pandas as pd
DATA = Path(__file__).parent

#Step 1. Read the file and count the duplicated rows. 
reg = pd.read_csv(DATA / "registrations.csv")
print("Duplicated rows:", reg.duplicated().sum())

#Step 2. Clean the text: str.strip() removes the spaces around a text, str.title() gives Each Word A Capital Letter. Count the duplicates again. 
reg["name"] = reg["name"].str.strip().str.title()
reg["city"] = reg["city"].str.strip().str.title()
print("Duplicated rows:", reg.duplicated().sum())

#Step 3. Remove the duplicates and number the rows again from 0. 
reg = reg.drop_duplicates().reset_index(drop=True)
print(reg)

#Step 4. The fee column holds text such as $25. See what sum() does with text, then remove the $ and convert the column to numbers with astype(int). 
print("Sum as text  :", reg["fee"].sum())
reg["fee"] = reg["fee"].str.replace("$","").astype(int)
print("Sum as number:", reg["fee"].sum())