# 10. Student Record System

# Store records like:

# 101 Rahul 85
# 102 Aman 90

# Features:

# Add student
# Search student
# Update marks
# Advanced Level

with open("question10.txt","a+") as f:
    
        print("Press 1 to ADD STUDENT \nPress 2 to SEARCH STUDENT\nPress 3 to UPDATE MARKS\n")
        choice  = int(input("Enter your choice here : "))
        match choice:
            case 1 :
                
                id = input("Enter the ID of the student here : ")
                name =input("Enter the name of the student here : ")
                marks = input("Enter the marks of the stundent here : ")


                f.write(f"{id} {name} {marks}\n")
                print("Student has been added successfully")
            case 2: 
                    f.seek(0)
                    roll = input("Enter the ID of the student: ")

                    ls = f.readlines()
                    found = False

                    for i in ls:
                        details = i.strip().split()

                        if details[0] == roll:
                            print("Student found!")
                            print(i.strip())
                            found = True
                            break

                    if not found:
                        print("Student is not present!")
            case 3:
                f.seek(0)
                roll = int(input("Enter the ID of the student here : "))
                data = f.read()
                f.seek(0)
                ls = f.readlines()

                roll = input("Enter student ID: ")
                new_data = []

                found = False

                for line in ls:
                    details = line.strip().split()

                    if details[0] == roll:
                        marks = input("Enter new marks: ")
                        details[2] = marks
                        found = True

                    new_data.append(" ".join(details) + "\n")

                    if found:
                        f.seek(0)
                        f.truncate()
                        f.writelines(new_data)
                        print("Marks updated successfully!")
                    else:
                        print("Student not found!")


