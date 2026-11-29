
import pickle

def store_data(obj):
    with open("bill.pkl","ab")as f :
        pickle.dump(obj,f)
        print("data added successfully")
    
def fetch_data():
    try:
        with open("bill.pkl","rb") as f:
            while True:
             data = pickle.load(f)
             print(data)
    except EOFError as e:
        print("End of file now ")
        # print("="*10)
    except OSError as e:
        print(e)




