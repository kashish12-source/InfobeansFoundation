# 8. Line Number Writer

# Using a+ mode:

# Append lines like:

# 1. Apple
# 2. Mango
# 3. Banana

# Automatically maintain numbering.


with open("question8.txt","a+") as f :
    content = input("Enter the name of the fruit here : ")
    f.seek(0)
    data = f.readlines()
    print(data)
    counter = len(data)+1
    f.write(f"{counter}. {content}\n")
    
    f.seek(0)
    
    print(f.read())


