import os
import shutils
import time

source_folder = r"D:\EXD Work\lecture\ANewDir"

for file_name in os.listdir(source_folder):
    file_path = os.path.join(source_folder, file_name)
    
    ext = os.path.splitext(file_name)[1]
    
    # Skip files without extens
    if not ext:
        continue

    folder_name = ext[1:].upper() + "_Files"
    ext_folder = os.path.join(source_folder, folder_name)
    

    os.makedirs(ext_folder, exist_ok=True)
    
    # Move file
    shutils.move(file_path, os.path.join(ext_folder, file_name))
    print(f"Moved: {file_name} → {ext_folder}")



