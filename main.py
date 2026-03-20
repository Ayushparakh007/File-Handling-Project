from pathlib import Path

def readfilelandfolder():
    path=Path('') # this will give the current directory
    items =list(path.rglob('*')) # this will give all the files and folders in the current directory or in my file handling project
    for i,item in enumerate(items): # this will give the index and the item in the list
        print(f"{i+1}:{item}") # this will print the index and the item

def readfile():
    try:
        readfilelandfolder()
    
        name=input("enter the name of the file you want to read: ")
        path=Path(name)
        if path.exists() and path.is_file(): # this will check if the file exists and it is a file
            with open(path,'r') as file:
                data=file.read()
                print(data)
        else:
            print("file does not exist") 

    except Exception as err:
        print(f"An error occurred as {err}")


def createfile():
    try:
        readfilelandfolder()
        name=input("enter the name of the file you want to create: ")
        path=Path(name)
        if path.exists():
            print("File already exists!")
            print("1. Overwrite")
            print("2. Append")

            response = int(input("Enter choice: "))

            if response == 1:
                with open(path, 'w') as file:
                    data = input("Enter data: ")
                    file.write(data)
                    print("File overwritten successfully")

            elif response == 2:
                with open(path, 'a') as file:
                    data = input("Enter data: ")
                    file.write(data)

        else:
            with open(path, 'w') as file:
                data = input("Enter data: ")
                file.write(data)
                print("File created successfully")
    
    except Exception as err:
        print(f"An error occured as {err}")

def updatefile():
    try:
        readfilelandfolder()
        name=input("enter the name of the file you want to update: ")
        path=Path(name)
        if path.exists() and path.is_file(): # this will check if the file exists and it is a file
            with open(path,'a') as file: # this will open the file in append mode
                data=input("enter the data you want to write in the file: ")
                file.write(data)
                print("file updated successfully")
        else:
            print("file does not exist")
    
    except Exception as err:
        print(f"An error occurred as {err}")
def deletefile():
    try:
        readfilelandfolder()
        name=input("enter the name of the file you want to delete: ")
        path=Path(name)
        if path.exists() and path.is_file(): # this will check if the file exists and it is a file
            path.unlink() # this will delete the file
            print("file deleted successfully")
        else:
            print("file does not exist")
    
    except Exception as err:
        print(f"An error occurred as {err}")


print("press 1 for create a new file")
print("press 2 for read a file")
print("press 3 for update a file")
print("press 4 for delete a file")
option = int(input("enter your option: "))

if option == 1:
    createfile()
elif option == 2:
    readfile()
elif option == 3:
    updatefile()
elif option == 4:
    deletefile()

    