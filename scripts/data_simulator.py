import pandas as pd
import numpy as np
import os

# Make sure data directory exists
os.makedirs("data", exist_ok=True)

# Column names as per the dataset
columns = ['Time', 'Amount'] + [f'V{i}' for i in range(1, 29)]

# Number of synthetic rows to generate
num_rows = 5

# Generate random sample data
np.random.seed(42)  # For reproducibility
data = {
    'Time': np.random.randint(0, 172792, size=num_rows),  # Time in seconds
    'Amount': np.round(np.random.uniform(0, 1000, size=num_rows), 2)  # Transaction amount
}

# Generate V1 to V28 columns with random floats (mean=0, std=1)
for v in columns[2:]:
    data[v] = np.random.normal(0, 1, size=num_rows)

# Create DataFrame
df_new = pd.DataFrame(data, columns=columns)

# Save to CSV
output_path = "data/new_data.csv"
df_new.to_csv(output_path, index=False)

print(f"✅ Synthetic new data generated and saved to {output_path}")
print(df_new.head())