import pandas as pd

# 1. Load processed dataset
df = pd.read_csv("data/processed/nodus_clean.csv")

# 2. Calculate missing values
missing = pd.DataFrame({
    "missing_count": df.isnull().sum(),
    "missing_percentage": df.isnull().mean() * 100
})

# 3. Display results
print("--- MISSING DATA ANALYSIS ---")
print(missing)

# 4. Identify rows with missing values
print("\n--- ROWS WITH MISSING VALUES ---")

rows_with_missing = df[df.isnull().any(axis=1)]

print(rows_with_missing)

# 5. Count affected patients
print("\n--- AFFECTED PATIENTS ---")
print(len(rows_with_missing), "out of", len(df))