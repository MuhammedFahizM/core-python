from abc import ABC,abstractmethod
class Vehicle (ABC):
    @abstractmethod
    def start(self):
        pass

    @abstractmethod
    def stop(self):
        pass

class car(Vehicle):
    def start(self):
        print("Car is starting....")

    def stop(self):
        print("Car is stopping....")

class bike(Vehicle):
    def start(self):
        print("bike is starting....")

    def stop(self):
        print("bike is stopping....")


car=car()
car.start()
car.stop()
bike=bike()
bike.start()
bike.start()

































