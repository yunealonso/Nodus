
# ==========================================
# NODUS
# 02 - Exploratory Data Analysis
# ==========================================

import pandas as pd

# 1. Load the synthetic dataset
df = pd.read_csv("data/synthetic/nodus_demo.csv")

# 2. Display the first five records
print("\n--- FIRST FIVE RECORDS ---")
print(df.head())

# 3. Dataset dimensions
print("\n--- DATASET DIMENSIONS ---")
print(f"Rows: {df.shape[0]}")
print(f"Columns: {df.shape[1]}")

# 4. Column names
print("\n--- COLUMN NAMES ---")
print(df.columns.tolist())

# 5. Data types and missing values
print("\n--- DATASET INFORMATION ---")
df.info()

# 6. Statistical summary
print("\n--- NUMERICAL SUMMARY ---")
print(df.describe())

# 7. Missing values
print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

# 8. Histological distribution
print("\n--- HISTOLOGICAL DISTRIBUTION ---")
print(df["histology"].value_counts())

# 9. Target distribution
print("\n--- TARGET DISTRIBUTION ---")
print(df["lymph_node_metastasis"].value_counts())

# 10. Target percentages
print("\n--- TARGET PERCENTAGES ---")
print(
    df["lymph_node_metastasis"]
    .value_counts(normalize=True) * 100
)

print("\nEDA completed successfully!")