import os

def scan_exe_files(root_folder):

    exe_files = []

    for root, dirs, files in os.walk(root_folder):

        for file in files:

            if file.lower().endswith(".exe"):

                exe_files.append({
                    "name": file,
                    "path": os.path.join(root, file)
                })

    return exe_files