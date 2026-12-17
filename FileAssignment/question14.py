# 14. Reverse File Content

# Read file and write reversed content into another file
def file_1():
        
    with open("MAINFile.txt","r")as f:
        content = f.read()
        print("data in original file")
        print(content)
        data = content[::-1]
        return data 

with open("question14.txt","w+")as f :
    data = file_1()
    f.write(data)
    f.seek(0)
    print("data in reverese")

    print(f.read())


