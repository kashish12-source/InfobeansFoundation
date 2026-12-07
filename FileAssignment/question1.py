
message = "Hello World"

# Step 1: Create the file
with open("question1.txt", "w") as f:
    f.write(message)

# Step 2: Read and modify using r+
with open("question1.txt", "r+") as f:
    data = f.read()

    print("Original data:", data)

    modified_data = data.replace("Hello", "Hi")

    # Move cursor to the beginning
    f.seek(0)

    # Write modified content
    f.write(modified_data)

    # Remove any leftover characters
    f.truncate()

print("Modification completed!")

# Step 3: Verify
with open("question1.txt", "r") as f:
    print("Updated data:", f.read())
