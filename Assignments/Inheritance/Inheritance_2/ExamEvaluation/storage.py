import pickle

def store_data(obj):
    with open("Examstorage.txt",'ab') as f :
        pickle.dump(obj,f)
        print("Data stored successfully")

def fetch_data():
    try:
        with open("Examstorage.txt",'rb') as f:
            while True:
                data = pickle.load(f)
                print(data)
    except EOFError as e:
        print("No more data is left ")
    except OSError as e:
        print(e )

