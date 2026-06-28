import sqlite3
import pandas as pd

# Load dataset
df = pd.read_csv("healthcare_dataset.csv")

# Create database
conn = sqlite3.connect("healthcare.db")

# Save dataset as SQL table
df.to_sql("patients", conn, if_exists="replace", index=False)

print("Database created successfully!")
query = """
SELECT
    Gender,
    COUNT(*) AS Total_Patients
FROM patients
GROUP BY Gender;
"""

result = pd.read_sql(query, conn)

print(result)
df["Gender"].value_counts()
pip install streamlit