           


             # Email Contact Manager:-

import re , copy

Contacts = []


class EmailContactManager:

    def __init__(self):
        pass

    def add_contact(self):
        name = input("Enter your name: ")

        email_pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
        email = input("Enter your email: ")

        while not re.match(email_pattern,email):
            print("Invalid email.Try again")
            email = input("Enter your email: ")

        Contacts.append({"name" : name , "email" : email})
        print("Contact added successfully.")


    def show_contacts(self):
        if not Contacts:
            print("No contacts found !")
        else:
            for i,contact in enumerate (Contacts,1):
                print(f"{i}.{contact['name']} - {contact['email']}")
                

    def copy_contact(self):

        while True:
            option = input("Do you want Shallow copy or Deep copy? (S or D)").lower()

        
            if option == "s":
                shallow_copied_list = copy.copy(Contacts)
                print("Shallow Copy created:")
                for i,contact in enumerate (shallow_copied_list,1):
                    print(f"{i}.{contact['name']} - {contact['email']}")
                break
            elif option =="d":
                deep_copied_list = copy.deepcopy(Contacts)
                print("Deep Copy created:")
                for i,contact in enumerate (deep_copied_list,1):
                    print(f"{i}.{contact['name']} - {contact['email']}")
                break
            else:
                print("Invalid Choice,Please type S or D")
                

              
manager = EmailContactManager()


while True:

    try:
        choice = int (input ("""
              CHOOSE YOUR SETTINGS:-
1.Add Contact  
2.Show Contacts 
3.Copy Contacts
4.Exit 
                                                        
Enter your choice (1,2,3,4) : """))
        
    except ValueError:
        print("Invalid input!.Please enter a number between 1 and 4")
        continue
    
    

    if choice == 1:
        manager.add_contact()

    elif choice == 2:
        manager.show_contacts()
    
    elif choice == 3:
        manager.copy_contact()

    elif choice == 4:
        print("Exiting....")
        break

    else:
        print("Invalid choice.Please select 1,2,3 or 4")
    

       
        
    
        


































