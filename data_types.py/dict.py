
# dict1={
#     "name":"fahiz",
#     "age":22,
#     "place":"Malappuram",
#     "place":"Malappuram"          #not allow repetation
# }

# print(dict1)


                       #Creating dictionaries
# empty_dict={}
# empty_dict=dict()               this is dict constructor



                   # dict constructor
# data=dict(name="fahiz",age=22,place="malappuram")         #there are small changes in syntax for a dict constructor
# print(data)                     #outputs the value as a dictionary

                
                # Nested dictionaries

# classroom={

# "student1":{"name":"anudev","marks":55},
# "student2":{"name":"badri","marks":100}

# }
# print(classroom)


#Note:-
# Nested dicts are like a list of lists,but with labels!



        #    Accessing and modifying dicts:-

# data=dict(name="fahiz",age=22,place="malappuram")  
# print(data["name"])


# classroom={

# "student1":{"name":"anudev","marks":55},
# "student2":{"name":"badri","marks":100}

# }

# print(classroom["student1"].keys())   # use for loop for accessing name in dict in dict 


                 # adding key values:-
# data=dict(name="fahiz",age=22,place="malappuram")  
# data["job"]="python developer"         
# print(data)

               #modyfying values:-
# data=dict(name="fahiz",age=22,place="malappuram")  
# data["age"]=60
# print(data) 


             #Removing items
# data=dict(name="fahiz",age=22,place="malappuram")  
# data.popitem()               #removes the last item
# print(data)

# data.pop("age")              #removes the specified item
# print(data)

# del data["name"]               # pop() act as a function,where as del is a keyword
# print(data)

# data.clear()       # clears the entire the dict
# print(data)         # output={}



            # Dictionary methods:-
# data=dict(name="fahiz",age=22,place="malappuram")  
# print(data.keys())                 #gives the keys used in the dict,ie,dict_keys(['name', 'age', 'place'])

# print(data.values())                  #gives the values used in the dict,ie,dict_values(['fahiz', 22, 'malappuram'])

# print(data.items())                    #gives the key:value pair in a list of tuples

          # using get methods:-
# data=dict(name="fahiz",age=22,place="malappuram")  
# print(data.get("age"))
# print(data.get("job","not available"))

           #updating a dict:-
# data=dict(name="fahiz",age=22,place="malappuram") 
# data.update({"job":"python developer","place":"calicut"})    # can add and update data using update()function
# print(data)

           #membership operator:-   
data=dict(name="fahiz",age=22,place="malappuram")  
# print("name" in data)
# print("job" in data)
print("job" not in data)



























