
# ==========================================
# NODUS
# 03 - Missing Data Analysis
# ==========================================

import pandas as pd

# 1. Load dataset
df = pd.read_csv("data/synthetic/nodus_demo.csv")

# 2. Count actual missing values
print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

# 3. Count Unknown values
print("\n--- UNKNOWN VALUES ---")

for column in df.columns:

    unknown_count = (
        df[column]
        .astype(str)
        .str.strip()
        .str.lower()
        .eq("unknown")
        .sum()
    )

    if unknown_count > 0:
        print(f"{column}: {unknown_count}")

# 4. Calculate Unknown percentages
print("\n--- UNKNOWN PERCENTAGES ---")

for column in df.columns:

    unknown_count = (
        df[column]
        .astype(str)
        .str.strip()
        .str.lower()
        .eq("unknown")
        .sum()
    )

    if unknown_count > 0:

        percentage = unknown_count / len(df) * 100

        print(f"{column}: {percentage:.2f}%")

print("\nMissing data analysis completed!")

df[column].astype(str).str.strip().str.lower().eq("unknown").sum()