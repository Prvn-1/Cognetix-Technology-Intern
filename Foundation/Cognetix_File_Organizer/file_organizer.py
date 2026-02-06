import os
import shutil


def organize_files(folder_path):
    if not os.path.exists(folder_path):
        print("Invalid folder path.")
        return

    files = os.listdir(folder_path)

    if not files:
        print("Folder is empty.")
        return

    for file in files:
        file_path = os.path.join(folder_path, file)

        # Skip directories
        if os.path.isdir(file_path):
            continue

        # Get file extension
        _, extension = os.path.splitext(file)
        extension = extension.lower()

        if extension == "":
            continue

        folder_name = extension[1:].upper() + "_Files"
        destination_folder = os.path.join(folder_path, folder_name)

        if not os.path.exists(destination_folder):
            os.makedirs(destination_folder)

        destination_path = os.path.join(destination_folder, file)

        # Avoid overwriting files
        if not os.path.exists(destination_path):
            shutil.move(file_path, destination_path)

    print("Files organized successfully.")


def main():
    print("=== File Organizer Script ===")
    folder_path = input("Enter the folder path to organize: ").strip()
    organize_files(folder_path)


if __name__ == "__main__":
    main()
