
# ==========================================
# NODUS
# 04 - Prepare Dataset
# ==========================================

import pandas as pd

# 1. Load original dataset
df = pd.read_csv("data/synthetic/nodus_demo.csv")

print("--- ORIGINAL DATASET ---")
print(df.shape)

# 2. Create a copy
df_clean = df.copy()

# 3. Replace Unknown with NaN
df_clean = df_clean.replace(
    r"(?i)^\s*unknown\s*$",
    pd.NA,
    regex=True
)

# 4. Check missing values
print("\n--- MISSING VALUES AFTER CLEANING ---")
print(df_clean.isnull().sum())

# 5. Check dataset dimensions
print("\n--- DATASET DIMENSIONS ---")
print(df_clean.shape)

# 6. Save processed dataset
df_clean.to_csv(
    "data/processed/nodus_clean.csv",
    index=False
)

print("\nProcessed dataset successfully saved!")