class animal:
    def __init__(self,name):
        self.name=name
    def speak(self):
        print(f"{self.name} makes sound")
class dog(animal):
    def speak(self):
        print(f"{self.name} makes Woof! sound")
my_dog=dog("pet")
my_dog.speak()
