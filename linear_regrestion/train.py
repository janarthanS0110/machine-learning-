import pandas as pd

# Load dataset
data = pd.read_csv("Salary_Data.csv")

# Display first 5 rows
print(data.head())

# Display column names
print(data.columns)

# Display dataset information
print(data.info())