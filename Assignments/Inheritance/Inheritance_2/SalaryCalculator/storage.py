import json 
import os 

def store_data(obj):
    data = []
    if os.path.exists("tax.json") and os.path.getsize("tax.json") > 0:
        with open("tax.json", "r") as f:
            data = json.load(f)

    data.append(obj.add_to_file())   # 4 spaces — runs every time!

    with open("tax.json", "w") as f:
        json.dump(data, f, indent=4)
        print("Data added successfully")
    
def fetch_data():
    try:
        with open("tax.json","r") as f :
            data = json.load(f)
            print(data)
            return data 
    except OSError as e:
        print(e)