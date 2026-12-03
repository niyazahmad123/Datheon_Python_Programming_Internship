
import os
import shutil

# Folder to organize
folder_path = "Organizer_Test"

# File extension categories
file_types = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".docx", ".txt", ".doc"],
    "Videos": [".mp4", ".mkv", ".mov"],
    "Audio": [".mp3", ".wav"],
    "Code": [".py", ".java", ".cpp", ".html", ".css"],
    "Others": []
}

print("=" * 45)
print("       AUTOMATED FILE ORGANIZER")
print("=" * 45)

if not os.path.isdir(folder_path):
    print("Folder not found:", folder_path)
    raise SystemExit

# Read files in the selected folder
for filename in os.listdir(folder_path):

    file_path = os.path.join(folder_path, filename)

    # Skip folders
    if os.path.isfile(file_path):

        extension = os.path.splitext(filename)[1].lower()

        destination_folder = "Others"

        # Find the matching category
        for category, extensions in file_types.items():
            if extension in extensions:
                destination_folder = category
                break

        # Create category folder if necessary
        category_path = os.path.join(
            folder_path, destination_folder
        )
        os.makedirs(category_path, exist_ok=True)

        # Avoid overwriting an existing file
        destination_path = os.path.join(
            category_path, filename
        )

        if os.path.exists(destination_path):
            print("Skipped duplicate:", filename)
            continue

        # Move file
        shutil.move(file_path, destination_path)

        print(f"Moved {filename} -> {destination_folder}")

print("\nFile organization completed!")
