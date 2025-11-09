class phone:
    def __init__(self,brand,_password):
        self.brand=brand
        self._password=_password             #underscore refers that it is a protected value,that is encapsulation hides complexity
    def unlock(self,password):
        if password==self._password:
            print(f"{self.brand} unlocked")
        else:
            print("incorrect password!")

my_phone=phone("iphone","1234")
my_phone.unlock("1234")
# my_phone.unlock("0000")
        