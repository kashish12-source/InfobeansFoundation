import json
import  os
def store_data(obj):
    data = []
    if os.path.exists("users.json") and os.path.getsize("users.json") >0:
        with open("users.json", "r") as f:
            data = json.load(f)
    data.append(obj.to_dict())
    with open("users.json","w") as f :
        json.dump(data,f,indent = 4)
        print("User Registered successfully")

def fetch_data():
    try:
        with open("users.json","r")as f:
            return json.load(f)
    except EOFError as e:
        print("Data ended here")
    except OSError as e:
        print(e)

def store_expense(obj):
    data = []
    if os.path.exists("expense.json") and os.path.getsize("expense.json") >0:
        with open("expense.json", "r") as f:
            data = json.load(f)
    data.append(obj)
    with open("expense.json","w") as f :
        json.dump(data,f,indent = 4)
        print("Expense Added successfully")

def fetch_expense():
    try:
        with open("expense.json","r")as f:
            return json.load(f)
    except EOFError as e:
        print("Data ended here")
    except OSError as e:
        print(e)

def save_all_expense(data):
    with open("expense.json","w") as f:
        json.dump(data,f,indent = 4)
        