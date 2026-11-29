import pickle

def store_data(obj):
    with open("deliveryData.pkl" , "ab")as f :
        pickle.dump(obj, f)
        print("Data added successfully")


def fetch_data():
    try:
       
        with open("deliveryData.pkl","rb") as f :
            while True:
                data = pickle.load(f)
                print(data)
    except EOFError as e:
        print(e)
    except OSError as e :
        print(e)

    
