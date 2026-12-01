import pickle

def store_data(obj):
    with open("car.txt",'a') as f :
        f.write(str(obj)+"\n")
        print("Data added successfully")

    
def fetch_data():
    try:
        with open("car.txt","r") as f :
            
                print (f.read())
    except EOFError as e:
        print("\nNo more data left for reading")
    except OSError as e:
        print(e)
    