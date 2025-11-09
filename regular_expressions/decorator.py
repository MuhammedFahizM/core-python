"""                         simple decorator                        """


# def test_example(func):
#     def modifier():
#         print("testing to see whats happening before the function is called")
#         func()
#         print("testing to see whats happening after the function is called")
#     return modifier
# @test_example
# def something():
#     print("found the use of the decorator")

# something()


"""                      Decorator with argument                      """


# def repeat(n):
#     def decorator(func):
#         def wrapper(*args,**kwargs):
#             for i in range(n):
#                 func(*args,**kwargs)
#         return wrapper
#     return decorator
# @repeat(5)
# def greet():
#     print("Hello!")
# greet()



"""              built in decorators                      """
class Person:
    def __init__(self,name):
        self._name=name
    @property
    def name(self):
        return self._name
p= Person("Alice")
print(p.name)


# class Myclass:
#     @staticmethod
#     def static_method():
#         print("this is static method")

#     @classmethod
#     def class_method(cls):
#         print("this is a class method")







