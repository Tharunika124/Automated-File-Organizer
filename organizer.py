import os
import shutil

# Folder paths
SOURCE_FOLDER = "test_files"
DESTINATION_FOLDER = "Organized_Files"

# File categories
FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".docx", ".txt", ".doc"],
    "Audio": [".mp3", ".wav"],
    "Videos": [".mp4", ".mkv", ".avi"]
}


def organize_files():

    print("\n===== AUTOMATED FILE ORGANIZER =====")

    # Check whether source folder exists
    if not os.path.exists(SOURCE_FOLDER):
        print("Error: Source folder not found!")
        return

    # Create destination folder
    os.makedirs(DESTINATION_FOLDER, exist_ok=True)

    total_files = 0

    # Read all files in the source folder
    for filename in os.listdir(SOURCE_FOLDER):

        source_path = os.path.join(SOURCE_FOLDER, filename)

        # Skip folders
        if not os.path.isfile(source_path):
            continue

        # Get file extension
        extension = os.path.splitext(filename)[1].lower()

        # Identify file category
        category = "Others"

        for folder, extensions in FILE_TYPES.items():
            if extension in extensions:
                category = folder
                break

        # Create category folder
        category_path = os.path.join(
            DESTINATION_FOLDER, category
        )
        os.makedirs(category_path, exist_ok=True)

        # Set destination path
        destination_path = os.path.join(
            category_path, filename
        )

        # Avoid overwriting existing files
        if os.path.exists(destination_path):
            print(f"Skipped {filename}: Already exists.")
            continue

        # Move the file safely
        try:
            shutil.move(source_path, destination_path)
            print(f"Moved {filename} to {category}")
            total_files += 1

        except OSError as error:
            print(f"Could not move {filename}: {error}")

    # Display summary
    print("\n===== ORGANIZATION SUMMARY =====")
    print("Total files organized:", total_files)
    print("Organization completed!")


# Run the program
organize_files()