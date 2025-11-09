        # DEfault constructor:-


# class student:
#     def __init__(self):
#         print("a new student object is created!")
# s1=student()          # automatically calls the contructor




             # Parameterized constructor:-

# class student:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
#     def student_details(self):
#         print(f"{self.name} is a student and of {self.age} years old")
# about_you=student("faslu",22)
# about_you.student_details()

         # Constructor overloading:-
class student:
    def __init__(self,name="unknown",age=0):
        self.name=name
        self.age=age
    def student_details(self):
        print(f"{self.name} is a student and of {self.age} years old")
about_you=student("faslu",22)
about_you2=student()
about_you.student_details()
about_you2.student_details()



        












