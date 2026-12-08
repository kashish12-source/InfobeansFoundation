
# Using w+ mode:

# Create a file named notes.txt
# Write 5 lines into it
# Read and display all lines
content = '''hello I am kashish vishnoi.
Daughter of Mr Dharmendra vishnoi
Daughter of Mrs. Laxmi Vishnoi.
My brother's name is Krish Vishnoi and Paras Vishnoi
My branch is : CSE'''


with open("notes.txt","w+") as f:
    f.write(content)
    f.seek(0)
    data = f.read()
    print(data)
