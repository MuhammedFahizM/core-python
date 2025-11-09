""" 
                                polymorphism  
                               method overriding            """
         

# class Shape:
#     def draw(self):
#         print("Drawing shape")
# class circle(Shape):
#     def draw(self):
#         print("drawing circle") 

# class square(Shape):
#     def draw(self):
#         print("drawing square")


# circle=circle()
# circle.draw()
# square=square()
# square.draw()
            

"""                                      Operator Overloading                                         """

class vector():
    def __init__(self,x,y):
        self.x=x
        self.y=y
    def __add__(self,other):
        return vector(self.x+other.x,self.y+other.y)

v1=vector(2,3)
v2=vector(4,5)
v3=v1+v2                       #using overloaded + operator
print(v3.x,v3.y)               # adds the x part and y part and gives the output
               




























