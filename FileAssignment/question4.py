# 4. Append User Input

# Using a+ mode:

# Ask user for a sentence
# Append it to a file
# Display complete file content

content = input("Enter the content you want to add in your file here : \n")

if len(content) > 0:
    with open("ques4.txt","a+") as f:
        
        f.write(content + "\n")
        f.seek(0)
        print(f.read())

else:
    print("Enter he content to be written in the file ")
