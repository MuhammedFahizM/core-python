"""                 How to use pickle                 """


# import pickle
# #data to be pickled
# students=[{"name":"Alice","age":20},{"name":"bob","age":23}]

# #writing to a file:-
# with open("students.pkl","wb") as file:
#     pickle.dump(students,file)


     # output:��0.... gets the output in the byte stream


#Deserializing objects (unpickling) using load:-

# with open("students.pkl","rb") as file:
#     loaded_students=pickle.load(file)
# print(loaded_students)