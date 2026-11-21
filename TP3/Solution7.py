from pathlib import Path
import pandas as pd
DATA = Path(__file__).parent

#Step 1. Read the file and count the missing values in each column.  
survey = pd.read_csv(DATA / "survey.csv")
print("Missing per cloumn:", survey.isna().sum().to_dict())

#Step 2. Which students have at least one hole? How many rows would dropna() keep?  
holes = survey[survey.isna().any(axis=1)]
print("Rows with holes:", holes["name"].tolist())
print("dropna() keeps", len(survey.dropna()), "of", len(survey), "rows")

#Step 3. Fill the missing ages with the median age.  
survey["age"] = survey["age"].fillna(survey["age"].median())

#Step 4. Fill the missing GPA with the mean (2 decimals), and the missing city with the most frequent city, mode()[0].
survey["gpa"] = survey["gpa"].fillna(round(survey["gpa"].mean(),2))
survey["city"] = survey["city"].fillna(survey["city"].mode()[0])

#Step 5. Print the clean table and check that no hole is left.  
print(survey)
print("Missing values left:", survey.isna().sum().sum())