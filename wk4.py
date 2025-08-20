"""
Assignment: File Read & Write Challenge + Error Handling Lab
Student: Emmanuel ISHIMWE
Date: August 2025
"""

# This program reads a file entered by the user,
# handles errors if the file does not exist,
# modifies the content, and writes it to a new file.

def main():
    try:
        # Ask user for the filename to read
        filename = input("Enter the filename to read: ")

        # Open the file in read mode
        with open(filename, "r") as infile:
            content = infile.read()

        # Modify the content (example: convert to uppercase)
        modified_content = content.upper()

        # Create a new output file to store the modified version
        new_filename = "modified_" + filename
        with open(new_filename, "w") as outfile:
            outfile.write(modified_content)

        print(f"✅ File '{filename}' was successfully read.")
        print(f"✅ Modified content has been saved to '{new_filename}'.")

    except FileNotFoundError:
        print("❌ Error: File not found. Please check the filename and try again.")
    except PermissionError:
        print("❌ Error: You don’t have permission to read this file.")
    except Exception as e:
        print(f"⚠️ An unexpected error occurred: {e}")

# Run the program
if __name__ == "__main__":
    main()

