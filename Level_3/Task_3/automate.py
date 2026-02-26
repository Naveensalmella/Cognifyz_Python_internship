import os 
import shutil
from datetime import datetime

source_folder = input("Enter the source folder path: ")
destination_folder = input("Enter the destination folder path: ")

if not os.path.exists(destination_folder):
    os.makedirs(destination_folder)

for filename in os.listdir(source_folder):
    file_path = os.path.join(source_folder, filename)
    
    if os.path.isfile(file_path):
        last_modified_time = os.path.getmtime(file_path)
        last_modified_date = datetime.fromtimestamp(last_modified_time).date()
        
        today_date = datetime.today().date()
        
        if last_modified_date == today_date:
            shutil.move(file_path, os.path.join(destination_folder, filename))
            print(f"Moved: {filename}")
        else:
            print(f"Skipped (not modified today): {filename}")

print("File transfer complete.")
    
    