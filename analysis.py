import pandas as pd

# Load dataset
df = pd.read_csv("healthcare_dataset.csv")

# First 5 rows
print(df.head())

print("\n==============================")
print("Dataset Information")
print("==============================")

print(df.info())

print("\n==============================")
print("Column Names")
print("==============================")

print(df.columns)

print("\n==============================")
print("Dataset Shape")
print("==============================")

print(df.shape)
print("\nTotal Patients:", len(df))

print("Average Age:", df["Age"].mean())

print("Youngest Patient:", df["Age"].min())

print("Oldest Patient:", df["Age"].max())
df["Age"].mean()
df["Gender"]
print("\n==============================")
print("Missing Values")
print("==============================")

print(df.isnull().sum())
print("\n==============================")
print("Gender Distribution")
print("==============================")

print(df["Gender"].value_counts())
print("\n==============================")
print("Medical Conditions")
print("==============================")

print(df["Medical Condition"].value_counts())
print("\n==============================")
print("Blood Type")
print("==============================")

print(df["Blood Type"].value_counts())
import matplotlib.pyplot as plt
gender_counts = df["Gender"].value_counts()

gender_counts.plot(kind="bar")

condition_counts = df["Medical Condition"].value_counts()

condition_counts.plot(
    kind="bar",
    figsize=(10,5)
)

condition_counts = df["Medical Condition"].value_counts()

condition_counts.plot(
    kind="bar",
    figsize=(10,5)
)


print("\n" + "="*50)
print("DUPLICATE RECORDS")
print("="*50)

duplicates = df.duplicated().sum()

print(f"Duplicate Records: {duplicates}")
print("\n" + "="*50)
print("MISSING VALUES")
print("="*50)

print(df.isnull().sum())
print("\n" + "="*50)
print("SUMMARY STATISTICS")
print("="*50)

print(df.describe())
plt.figure(figsize=(10,5))

df["Billing Amount"].plot(kind="hist", bins=30)

plt.title("Billing Amount Distribution")

plt.xlabel("Billing Amount")

plt.show()
blood = df["Blood Type"].value_counts()

blood.plot(
    kind="pie",
    autopct="%1.1f%%"
)

plt.ylabel("")

plt.title("Blood Group Distribution")

plt.show()