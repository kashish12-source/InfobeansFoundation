import pickle

def store_data(obj):
    with open("loan.pkl",'wb') as f:
        pickle.dump(obj,f)
        print("Data added successfully")

def fetch_data():
    try:
        with open("loan.pkl", 'rb') as f:
            while True:
                data = pickle.load(f)
                print(data)
    except EOFError as e:
        print("End of file ")
    except OSError as e :
        print(e)
