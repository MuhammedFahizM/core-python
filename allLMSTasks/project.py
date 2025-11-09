"""Task 31:-
-------------------------------File handling and Exception Handling project------------------------------------"""

def add_student():
    name = input("Enter your name :")
    mark = input("Enter your mark :")

    try :
        mark = int(mark)

        with open("Students.txt","a") as file:
            file.write(f"Name:{name},Marks:{mark}\n")
        print("Student record added succesfully.")

    except ValueError:
        print("Invalid Input.Mark should be a number!")



def view_students():
    try :
        with open("Students.txt","r") as data:
            for line in data:
                print(line.strip())

    except FileNotFoundError:
        print("The given file does not exist")


while True:
    print("1.Add student details")
    print("2.View student details")
    print("3.Exit")

    choice=input("Enter your choice(1,2,3) :")
    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        print("Exiting...")
        break
    else:
        print("Invalid choice,Try again")




































