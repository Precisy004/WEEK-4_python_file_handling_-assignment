def read_and_write_file():
        """Reads an input file, modifies the content, and writes to a new file"""
input_file = input("Enter the input filename: ")
output_file = input("Enter the output filename: ")

try:
        with open(input_file, "r") as f:
            content = f.read()

        modified_content = content.upper()

        with open(output_file, "w") as f:
            f.write(modified_content)

        print(f"Success! Content from '{input_file}' was modified and saved to '{output_file}'")

except FileNotFoundError:
        print("Error: The input file does not exist.")
except Exception as e:
        print(f"An unexpected error occurred: {e}")


def error_handling_lab():
    """Asks user for a filename and handles errors if it doesn’t exist"""
    filename = input("Enter the filename you want to open: ")
    try:
        with open(filename, "r") as f:
            print("\nFile content:\n")
            print(f.read())
    except FileNotFoundError:
        print("Error: The file does not exist.")
    except PermissionError:
        print("Error: You don’t have permission to read this file.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


def main():
    error_handling_lab()


if __name__ == "__main__":
    main()



 