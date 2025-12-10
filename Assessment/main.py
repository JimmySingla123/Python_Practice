import os
from datetime import datetime

automation_name = input("Enter automation name: ")
main_folder = automation_name  
os.makedirs(main_folder, exist_ok=True)
print(f"Main folder created: {main_folder}")

# Create a TXT file
txt_path = os.path.join(main_folder, "sample.txt")
with open(txt_path, "w") as txt_file:
    txt_file.write("This is a text file.\n")

# Create a CSV file
csv_path = os.path.join(main_folder, "sample.csv")
with open(csv_path, "w") as csv_file:
    csv_file.write("Name,Marks\n")
    csv_file.write("Jimmy,90")

today = datetime.today().strftime("%d-%m-%Y")
print(today)
date_folder = os.path.join(main_folder, today)

os.makedirs(date_folder, exist_ok=True)
print(f"Date folder created: {date_folder}")

print("====filenames===>>",os.listdir(main_folder))

for file_name in os.listdir(main_folder):
    file_path = os.path.join(main_folder, file_name)

    # Skip subfolders
    if os.path.isdir(file_path):
        print("file not found")
        continue

    # Skip .txt files
    if file_name.endswith(".txt"):
        continue

    # Split filename and extension
    name, ext = os.path.splitext(file_name)
    new_name = name + "_renamed" + ext
    print("-newname==>",new_name)

    new_path = os.path.join(main_folder, new_name)
    print("==newpath==", new_path)
    os.rename(file_path, new_path)
    print(f"Renamed: {file_name} → {new_name}")
