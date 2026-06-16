filename = input("Enter the filename to read: ")

try:
    with open(filename, 'r') as file:
        lines = file.readlines()
        
        if len(lines) == 0:
            print("File is empty!")
        else:
            print(f"Success! Total number of lines in file: {len(lines)}")

except FileNotFoundError:
    print("File does not exist!")
except Exception as e:
    print(f"An unexpected error occurred: {e}")
finally:
    print("Operation complete!")