
# ==========================================
# NODUS
# 01 - Create Synthetic Dataset
# ==========================================

# 1. Import libraries
import pandas as pd
import numpy as np

# 2. Create a random number generator
rng = np.random.default_rng(42)

# 3. Define the number of artificial records
n_patients = 30

# 4. Create the synthetic dataset
data = {

    "patient_id": [
        f"SYN_{i:03d}" for i in range(1, n_patients + 1)
    ],

    "age": rng.integers(30, 90, n_patients),

    "histology": rng.choice(
        ["Squamous", "Adenocarcinoma", "Melanoma", "Other"],
        n_patients
    ),

    "tumor_size_cm": np.round(
        rng.uniform(0.5, 5.0, n_patients), 2
    ),

    "histological_grade": rng.choice(
        ["G1", "G2", "G3", "Unknown"],
        n_patients
    ),

    "lymphovascular_invasion": rng.choice(
        ["Yes", "No", "Unknown"],
        n_patients
    ),

    "suspicious_nodes_imaging": rng.choice(
        ["Yes", "No", "Unknown"],
        n_patients
    ),

    "lymph_node_metastasis": rng.choice(
        [0, 1],
        n_patients
    )
}

# 5. Convert the dictionary into a DataFrame
df = pd.DataFrame(data)

# 6. Display the first records
print("\nNODUS - Synthetic Dataset")
print(df.head())

# 7. Display basic information
print("\nDataset dimensions:")
print(df.shape)

print("\nColumn information:")
print(df.info())

# 8. Save the dataset
df.to_csv(
    "data/synthetic/nodus_demo.csv",
    index=False
)

print("\nSynthetic dataset successfully created!")

rng = np.random.default_rng(42)
df = pd.DataFrame(data)

df.to_csv("data/synthetic/nodus_demo.csv", index=False)