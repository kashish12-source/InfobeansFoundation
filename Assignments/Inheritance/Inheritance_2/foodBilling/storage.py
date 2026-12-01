import pickle

def store_data(obj):
    all_data=[]
    with open("food.pkl", "ab")as f:
        pickle.dump(obj,f)
        all_data.append(obj)
        print("Data added successfully")
    return all_data
def fetch_data():
    try:
        with open("food.pkl","rb") as f:
            while(True):
                data = pickle.load(f)
                print(data)
    except EOFError as e:
        print("End of file ")
    except OSError as e:
        print(e)