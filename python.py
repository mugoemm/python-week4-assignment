# File Read & Write Challenge with Error Handling

def modify_content(content):
    """Simple function to modify file content."""
    return content.upper()  # Example: convert everything to UPPERCASE


def main():
    try:
        # Ask user for file to read
        filename = input("Enter the file name to read: ")

        # Try opening the file
        with open(filename, "r") as f:
            content = f.read()

        # Modify the content
        modified = modify_content(content)

        # Ask user for new filename to save modified content
        new_filename = input("Enter the new file name to save modified content: ")
        with open(new_filename, "w") as f:
            f.write(modified)

        print(f"✅ File modified and saved as '{new_filename}' successfully!")

    except FileNotFoundError:
        print("❌ Error: The file you entered does not exist.")
    except PermissionError:
        print("❌ Error: You don’t have permission to read/write this file.")
    except Exception as e:
        print(f"⚠️ An unexpected error occurred: {e}")


if __name__ == "__main__":
    main()

