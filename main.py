# CRUD File Handeling
from pathlib import Path
import os

def readfileandfolder():
    path = Path(".")
    items = list(path.rglob("*"))
    for i, items in enumerate(items):
        print(f"{i+1} : {items}")

def createfile():
    try:
        readfileandfolder()
        name = input("Enter Your File Name : ")
        p = Path(name)
        if not p.exists():
            with open(p,"w") as fs:
                data = input("Enter what you want to write :- ")
                fs.write(data)
            print("FILE CREATED SUCCESSFULLY")
        else:
            print("File Already Exists")

    except Exception as err :
        print(f"An Error Occured as {err}")  


def readfile():
    try:
        readfileandfolder()
        name = input("Enter Which File You Want To Open : ")
        p = Path(name)
        if p.exists() and p.is_file():
            with open(p , "r") as fs:
                data = fs.read()
                print(data)
            print(" FILE READED SUCCESSFULLY")

        else:
            print("The File Doesn't Exists :- ")    
    
    except Exception as err:
        print(f" An Error Occured as {err}")

def updatingfile():
    try:
        readfileandfolder()
        name = input("Enter File Name :- ")
        p = Path(name)
        if p.exists() and p.is_file():
            print("Press 1 For Rename File")
            print("Press 2 For Add Data In File")
            print("Press 3 For Change Data In File")

            res = int(input("Enter Your Response :- "))
            if res == 1:
                name2 = input("Tell Your New File Name :- ")
                p2 = Path(name2)
                p.rename(p2)
        
            if res == 2:
                with open(p, "w") as fs:
                    data = input("Enter New To Add :- ")
                    fs.write(data)

            if res == 3:
                with open(p, "a") as fs:
                    data = input("Enter Data To Add :- ")
                    fs.write(" " + data)      

            print("FILE UPDATED SUCCESSFULLY")
    except Exception as err:
        print(f"An Error Occured As {err}")


def deletingfile():
    try:
        readfileandfolder()
        name = input("Enter File Name To Delete :- ")
        p = Path(name)
        if p.exists() and p.is_file():
            os.remove(p)

            print("FILE DELETED SUCCESSFULLY") 

        else:
            print("No Such File Exists")    

    except Exception as err:
        print(f"An Error Occured As {err}")         


print("Press 1 for creating a file ")
print("Press 2 for reading a file ")
print("Press 3 for updating a file ")
print("Press 4 for deleting a file ")

check = input("Enter Your Response :- ")

if check == "1":
    createfile()

if check == "2":
    readfile()    

if check == "3":
    updatingfile()

if check == "4":
    deletingfile()