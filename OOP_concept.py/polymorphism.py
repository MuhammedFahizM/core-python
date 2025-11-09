class person:
    def property(self):
        print("i am person")
class student(person):
    def property(self):
        print("i am student")
class teacher(person):
    def property(self):
        print("i am teacher")
people=[person(),student(),teacher()]
for person in people:
    person.property()




