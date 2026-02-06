import re

def extract_data(file_path):
    try:
        with open(file_path, "r") as file:
            text = file.read()

        emails = re.findall(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", text)
        phones = re.findall(r"\b\d{10}\b|\+\d{1,3}-\d{10}", text)

        print("\nEmails Found:")
        for email in emails:
            print(email)

        print("\nPhone Numbers Found:")
        for phone in phones:
            print(phone)

    except FileNotFoundError:
        print("Text file not found.")


def main():
    file_path = input("Enter text file path: ").strip()
    extract_data(file_path)


if __name__ == "__main__":
    main()
