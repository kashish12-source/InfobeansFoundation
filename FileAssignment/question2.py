# 2. Count Characters

# Using r+ mode:

# Open a file
# Read all contents
# Print total number of characters

content  = "Hello kashish how are you I hope you are fine "
with open("question2.txt","w")as f:
    f.write(content)
    print("Data written successfully")

with open("question2.txt","r+") as f:
    data = f.read()
    print(data)
    data.replace(" ","")
    count = len(data)
    print(count)


