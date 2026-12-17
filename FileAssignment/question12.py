# 12. File Merge Program

# Merge contents of 3 files into one file.



def contetn1():
    data = ""
    with open("file1.txt","w+") as f:
        content = input("Enter the content here : ")
        f.write(content)

        f.seek(0)
        data = f.read()
    return data


def contetn2():
    data = ""
    with open("file2.txt","w+") as f:
        content = input("Enter the content here : ")
        f.write(content)

        f.seek(0)
        data = f.read()
    return data


def contetn3():
    data = ""
    with open("file3.txt","w+") as f:
        content = input("Enter the content here : ")
        f.write(content)

        f.seek(0)
        data = f.read()
    return data

c1 = contetn1()
c2 = contetn2()
c3 = contetn3()
with open("MAINFile.txt","a+") as f:
    f.write(c1)
    f.write(c2)
    f.write(c3)
    f.seek(0)
    print(f.read())
