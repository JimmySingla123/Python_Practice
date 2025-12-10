# Merge Excel Files
# Read multiple Excel files from a folder and merge them into one master Excel report.

import pandas as pd
import os

def merge_excels(folder_path, output_file):
    all_data = []  # List to store all dataframes

    for file in os.listdir(folder_path):
        if file.endswith(".xlsx"):
            file_path = os.path.join(folder_path, file)
            print(f"Reading: {file_path}")
            
            df = pd.read_excel(file_path)
            all_data.append(df)
    
    # Merge all DataFrames into one
    merged_df = pd.concat(all_data, ignore_index=True)

    # Save to new Excel file
    merged_df.to_excel(output_file, index=False)
    print(f"\nMerged Excel saved as: {output_file}")

folder_path = "excel_folder"         
output_file = "MasterReport.xlsx"   

merge_excels(folder_path, output_file)

