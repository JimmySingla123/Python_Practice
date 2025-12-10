import pandas as pd
import re

# 1) Create sample CSV
sample_path = "pan_list.csv"
df_sample = pd.DataFrame([
    {"PAN": "ABCDE1234F"},
    {"PAN": "AB12E3456F"},
    {"PAN": "POIUY5432T"},
    {"PAN": "AAAAA1111a"},  
    {"PAN": "XYZAB1234K"}, 
])
df_sample.to_csv(sample_path, index=False)
print("Sample CSV created:", sample_path)

def validate_pan(csv_file):
    # Load the CSV file
    df = pd.read_csv(csv_file)

    # PAN Regex Pattern
    pan_pattern = r'^[A-Z]{5}[0-9]{4}[A-Z]$'

    print("Valid PAN Numbers:")
    for pan in df['PAN']:
        if re.match(pan_pattern, str(pan)):
            print(pan)

# Run
validate_pan("pan_list.csv")