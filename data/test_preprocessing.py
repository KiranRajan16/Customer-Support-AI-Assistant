
import os
import sys

print("Python Executable:", sys.executable)
print("Current Directory:", os.getcwd())

from modules.data_preprocessing import (
    load_dataset,
    clean_dataset
)

from modules.data_validation import validate_dataset

print("Both modules imported successfully!")

# Load dataset
df = load_dataset("data/customer_support_tickets.csv")

print("Original Shape:", df.shape)

# Clean dataset
cleaned_df = clean_dataset(df)

print("Cleaned Shape:", cleaned_df.shape)

# Validate dataset
results = validate_dataset(cleaned_df)

print("\nValidation Results:")

for check, result in results.items():
    print(f"{check}: {result}")

# Save cleaned dataset
cleaned_df.to_csv(
    "data/cleaned_customer_support_tickets.csv",
    index=False
)

print("\nPreprocessing completed successfully!")
