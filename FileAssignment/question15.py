# 15. Word Frequency Counter

# Count frequency of each word in a text file.

# Example:

# Python -> 5
# Java ->2

with open("question15.txt","w+")as f :
    content = input("Enter the content here :")
    dic = {}
    f.write(content)
    f.seek(0)
    data = f.read()
    # data = f.readlines()
    words = data.split()

    for i in words:
        if i not in dic:
            dic[i] = len(i)
    print(dic)
