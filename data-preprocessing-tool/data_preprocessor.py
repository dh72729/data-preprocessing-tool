# ---------------------------------------------------------------
# 📊 Data Preprocessing Tool — Learn by Doing
# ---------------------------------------------------------------
# This script lets you load any CSV file, pick a numeric column,
# and choose whether to "normalize" (0–1 range) or "standardize"
# (mean 0, std 1) your data.
#
# 🧠 Key takeaway:
#  - Normalization rescales data between 0 and 1.
#  - Standardization rescales data around 0 with a spread of 1.
# ---------------------------------------------------------------

import pandas as pd   # pandas = for working with tables (CSV files)
import numpy as np    # numpy = for doing math (mean, std, etc.)

# ---------------------------------------------------------------
# 1️⃣ Ask the user for inputs
# ---------------------------------------------------------------
# Here you provide the file path to your dataset and the name of
# the column you want to work with.
file_path = input("Enter your CSV file path (example: starbucks_customers.csv): ")
column_name = input("Enter the column name you want to transform (example: spent or age): ")

# ---------------------------------------------------------------
# 2️⃣ Load the CSV file
# ---------------------------------------------------------------
# pd.read_csv() reads your file into a DataFrame (a table-like structure)
df = pd.read_csv(file_path)

# Before doing anything, let's make sure that the column exists.
if column_name not in df.columns:
    print(f"❌ Column '{column_name}' not found in this dataset.")
    print("Available columns are:", list(df.columns))
    exit()

# ---------------------------------------------------------------
# 3️⃣ Ask user which transformation to perform
# ---------------------------------------------------------------
choice = input("Would you like to 'normalize' or 'standardize' this column? ").lower()

# ---------------------------------------------------------------
# 4️⃣ Perform the transformation
# ---------------------------------------------------------------
if choice == "normalize":
    # -----------------------------------------------------------
    # 🔹 NORMALIZATION
    # Formula: (x - min) / (max - min)
    # This rescales all values so the smallest = 0, largest = 1.
    # Used when you want data to fit into a fixed 0–1 range.
    # -----------------------------------------------------------
    min_val = np.min(df[column_name])
    max_val = np.max(df[column_name])
    value_range = max_val - min_val

    df[f'{column_name}_normalized'] = (df[column_name] - min_val) / value_range

    print(f"✅ '{column_name}' has been normalized.")
    print("Example of transformed values:")
    print(df[[column_name, f'{column_name}_normalized']].head())

elif choice == "standardize":
    # -----------------------------------------------------------
    # 🔹 STANDARDIZATION
    # Formula: (x - mean) / std
    # This centers data around 0 and measures how far each value
    # is from the average in terms of standard deviations.
    # -----------------------------------------------------------
    mean_val = np.mean(df[column_name])
    std_val = np.std(df[column_name])

    df[f'{column_name}_standardized'] = (df[column_name] - mean_val) / std_val

    print(f"✅ '{column_name}' has been standardized.")
    print("Example of transformed values:")
    print(df[[column_name, f'{column_name}_standardized']].head())

else:
    print("❌ Invalid choice. Please type 'normalize' or 'standardize'.")
    exit()

# ---------------------------------------------------------------
# 5️⃣ Save your results
# ---------------------------------------------------------------
# The new column is added to your DataFrame.
# Here we export the transformed data to a new CSV file.
output_file = "transformed_output.csv"
df.to_csv(output_file, index=False)

print(f"\n💾 Done! File saved as '{output_file}' in the current directory.")

# ---------------------------------------------------------------
# 🧠 Quick Reflection:
#  - Use normalization when you care about absolute ranges (0–1).
#  - Use standardization when comparing how far data points are
#    from the mean (z-scores).
#  - Always check data visually after transforming!
# ---------------------------------------------------------------
