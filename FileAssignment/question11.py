# 11. In-place Text Editor

# Using r+:

# Modify only specific positions in file
# Example:
# Replace character at position 10

with open("question11.txt", "r+") as f:

    content = input("Enter the content here: ")

    f.write(content)

    print("Cursor position:", f.tell())

    position = int(input("Enter the position you want to replace: "))

    if 1 <= position <= len(content):

        char = input("Enter the replacement character: ")

        f.seek(position - 1)

        f.write(char)

        print("Character replaced successfully!")

    else:
        print("Invalid position!")

