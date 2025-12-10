# Excel Comparison (XLSX)
# Read two Excel sheets and identify which items are missing when comparing both sheets.

import pandas as pd

# Read the Excel files
df1 = pd.read_excel("file1.xlsx")
df2 = pd.read_excel("file2.xlsx")

# Choose the column to compare
column = "Item"   

# Extract the lists
list1 = set(df1[column].dropna())
list2 = set(df2[column].dropna())

# Items missing from file2 (present in file1 but not file2)
missing_in_file2 = list1 - list2

# Items missing from file1 (present in file2 but not file1)
missing_in_file1 = list2 - list1

# Show results
print("Items missing in file2:", missing_in_file2)
print("Items missing in file1:", missing_in_file1)