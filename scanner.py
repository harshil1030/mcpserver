import os
from datetime import datetime

# CHANGE THIS TO YOUR FOLDER
ROOT_FOLDER = r"D:\apps"

exe_files = []

for root, dirs, files in os.walk(ROOT_FOLDER):
    for file in files:
        if file.lower().endswith('.exe'):
            full_path = os.path.join(root, file)

            size_mb = os.path.getsize(full_path) / (1024 * 1024)
            modified_time = os.path.getmtime(full_path)

            exe_files.append({
                "name": file,
                "path": full_path,
                "size_mb": round(size_mb, 2),
                "modified": datetime.fromtimestamp(modified_time)
            })

print("\nEXE FILES FOUND:\n")

for exe in exe_files:
    print(f"Name      : {exe['name']}")
    print(f"Path      : {exe['path']}")
    print(f"Size (MB) : {exe['size_mb']}")
    print(f"Modified  : {exe['modified']}")
    print("-" * 60)

print(f"\nTotal EXE Files Found: {len(exe_files)}")