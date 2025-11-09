"""                                 Contact manager using OOP concept:-
 -------------------------------------------------------------------------------------------------------------------"""



class Contact:
    def __init__(self,name,phone_no,email,address):
        self.name=name
        self.phone_no=phone_no
        self.email=email
        self.address=address
        
    def display(self):
        return f" Contact info:- Name:{self.name},Phone_No:{self.phone_no},Email:{self.email},Address:{self.address}"
        
class ContactManager:
    def __init__(self):
        self.contacts=[]

    def add_contact(self,name,phone_no,email,address):
        new_contact = Contact(name,phone_no,email,address)
        self.contacts.append(new_contact)

    def view_contact(self):
        for contact in self.contacts:
            print(contact.display()) 

    def search_contact(self,name):
        found = False
        for contact in self.contacts:
            if contact.name == name:
                print("Contact details found")
                print(contact.display())
                found = True
                break
        if not found:
            print("No contact found")

manager = ContactManager()

manager.add_contact("Fahiz",9876543210,"abcd@gmail.com","Flat_B123")

manager.add_contact("Roshan",9087654321,"efgh@gmail.com","Flat_B163")

manager.view_contact()

manager.search_contact("Ali")










































