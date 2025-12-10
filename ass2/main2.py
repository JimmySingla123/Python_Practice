import pandas as pd

# Create sample CSV
sample_path = "tasks.csv"
df_sample = pd.DataFrame([
    {"id": 1, "task": "Login", "status": "Completed"},
    {"id": 2, "task": "Upload", "status": "Not completed"},
    {"id": 3, "task": "Validate", "status": "Completed"},
    {"id": 2, "task": "Upload", "status": "Not completed"},  
    {"id": 4, "task": "Report", "status": " not completed "}, 
])
df_sample.to_csv(sample_path, index=False)
print("Sample CSV created:", sample_path)

# Read CSV
df = pd.read_csv(sample_path)
print("Original rows:", len(df))

# Normalize the status column (trim + lower)
status_col = "status"
if status_col in df.columns:
    df[status_col] = df[status_col].astype(str).str.strip().str.lower()
else:
    raise KeyError(f"CSV does not contain a '{status_col}' column.")

# Remove rows with status == "not completed"
df = df[df[status_col] != "not completed"]
print("Rows after removing 'Not completed':", len(df))

# Remove duplicate rows (keeps first occurrence)
df = df.drop_duplicates()
print("Rows after dropping duplicates:", len(df))

# Save cleaned CSV (overwrite or new file)
clean_path = "tasks_cleaned.csv"
df.to_csv(clean_path, index=False)
print("Cleaned CSV saved to:", clean_path)
