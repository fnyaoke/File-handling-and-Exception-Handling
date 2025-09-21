# Create and write to a files
with open("input.txt", "w") as f:
    f.write("Hello, this is my first file.\n")
    f.write("Python makes file handling simple!\n")
    f.write("This file will be modified later.\n")

print("File 'input.txt' has been created with sample content.")

with open("edited.txt", "w") as f:
    f.write("This file holds edited content.\n")
    f.write("Python makes file handling simple!\n")
    f.write("This file will be continue to be modified.\n")

print("File 'edited.txt' has been created with sample content.")


#Modify content
def modify_content(content):
    """
    Simple modification function.
    You can customize this. For now, we'll convert text to uppercase.
    """
    return content.upper()

def file_read_write():
    try:
        # Ask the user for input file
        input_file = input("Enter the filename to read from: ")

        # Open and read file
        with open(input_file, "r") as f:
            content = f.read()

        # Modify the content
        modified_content = modify_content(content)

        # Ask for output file
        output_file = input("Enter the filename to write the modified content to: ")

        # Write to new file
        with open(output_file, "w") as f:
            f.write(modified_content)

        print(f" Modified content has been written to '{output_file}'")

    except FileNotFoundError:
        print("Error: The file you entered does not exist.")
    except PermissionError:
        print("Error: You do not have permission to read/write this file.")
    except Exception as e:
        print(f" An unexpected error occurred: {e}")


# Run the program
if __name__ == "__main__":
    file_read_write()