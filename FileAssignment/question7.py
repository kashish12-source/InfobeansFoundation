# 7. Copy File Content

# Using file modes:

# Read one file
# Write contents into another file

with open("question7.txt","w+")as f:
    content =input("Enter the content you want to write in the main file : ")
    f.write(content)
    f.seek(0)
    data = f.read()
    print(f"Before copying content is: {data}")
    
    with open("question7copy.txt","w+") as fx:
        fx.write(data)
        fx.seek(0)
        data = fx.read()
        print(f"After copying from the parent file content is : {data}")
