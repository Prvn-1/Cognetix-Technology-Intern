import os

def rename_files(folder_path, base_name):
    if not os.path.exists(folder_path):
        print("Folder not found.")
        return

    files = os.listdir(folder_path)
    count = 1

    for file in files:
        old_path = os.path.join(folder_path, file)

        if os.path.isfile(old_path):
            extension = os.path.splitext(file)[1]
            new_name = f"{base_name}_{count}{extension}"
            new_path = os.path.join(folder_path, new_name)

            os.rename(old_path, new_path)
            count += 1

    print("Files renamed successfully.")


def main():
    folder = input("Enter folder path: ").strip()
    base_name = input("Enter base name for files: ").strip()

    if not folder or not base_name:
        print("Invalid input.")
        return

    rename_files(folder, base_name)


if __name__ == "__main__":
    main()
