import pickle

def store_data(data):
    with open("employee.pkl",'wb') as f:

        pickle.dump(data,f)
        print("Data added successfully")

def fetch_data():
    all_employees = []
    try: 
        with open("employee.pkl" , "rb") as f:
            while True:
                data = pickle.load(f)
                all_employees.extend(data)
                print(data)
    except EOFError as e:
        print("End of file .........")
    except OSError as e :
        print(e)
    return all_employees