import os
import shutil

source_folder = input("Enter the folder path: ")

if not os.path.exists(source_folder):
    print("Folder does not exist!")
    exit()

file_types = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".docx", ".txt"],
    "Videos": [".mp4", ".mkv", ".avi"],
    "Music": [".mp3", ".wav"],
    "Archives": [".zip", ".rar"],
}

for filename in os.listdir(source_folder):
    file_path = os.path.join(source_folder, filename)

    if os.path.isfile(file_path):
        extension = os.path.splitext(filename)[1].lower()

        moved = False

        for folder, extensions in file_types.items():
            if extension in extensions:
                destination = os.path.join(source_folder, folder)
                os.makedirs(destination, exist_ok=True)
                shutil.move(file_path, os.path.join(destination, filename))
                print(f"Moved {filename} to {folder}")
                moved = True
                break

        if not moved:
            destination = os.path.join(source_folder, "Others")
            os.makedirs(destination, exist_ok=True)
            shutil.move(file_path, os.path.join(destination, filename))
            print(f"Moved {filename} to Others")

print("File organization completed!")
