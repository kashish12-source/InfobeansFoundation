# 6. Replace Specific Word

# Using r+ mode:

# Replace every occurrence of:

# Python

# with:

# Java

from typing_extensions import ContextManager
with open("question6.txt","r+") as f:
    content = input("Enter the content here : ")
    word = input("Enter the word you want to replace in the content here : ")
    new_word = input("Enter the replaced word here : ")

    f.write(content)
    f.seek(0)
    data = f.read()
    print(f"Before replace : \n{data}")

    data = data.replace(word,new_word)


    f.seek(0)
    f.write(data)
    f.truncate()
    f.seek(0)
    
    after_replace = f.read()
    print(f"After replace : \n{after_replace}")