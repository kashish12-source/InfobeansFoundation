# 5. Cursor Position Practice

# Using tell() and seek():

# Write data to a file
# Print cursor position after each operation
# Move cursor to different locations
# Intermediate Level

with open("ques5.txt", "w+") as f:

    content = input("Enter your content here: ")

    f.write(content)
    print("After writing:", f.tell())

    f.seek(0)
    print("After seek(0):", f.tell())

    data = f.read()
    print("Data:", data)
    print("After reading:", f.tell())

    f.seek(5)
    print("After seek(5):", f.tell())

    data = f.read()
    print("Remaining data:", data)
    print("Final cursor position:", f.tell())