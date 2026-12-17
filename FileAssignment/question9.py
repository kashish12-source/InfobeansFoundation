
# 9. Mini Notepad

# Create menu:

# 1. Write File
# 2. Append File
# 3. Read File
# 4. Exit

# Use proper file modes for each option.
with open("question9.txt","a+") as f:
        
    while(True):
        print("Press 1 to write in a file \nPress 2 to Append in a file\nPress 3 to Read from a file \nPress 4 to exit a file ")
        choice = int(input("Enter your choice here : "))
        match choice:
            case 1:
                content = input("Enter your content here : ")
                f.seek(0)
                f.write(content)
                print("Your content has been written successfully")
            case 2:
                content = input("Enter your content here : ")
                
                f.write(f" {content}")
                print("Your content has been appended successfully")
            case 3:
                f.seek(0)
                data = f.read()
                print(data)
            case 4:
                break
       
                