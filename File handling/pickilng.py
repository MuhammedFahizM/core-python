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





# 1. Task: Serialize a list of student records (as dictionaries) and save it to a file. 
# Task: Deserialize the file to load the student records back into Python and print them.



# import pickle

# student_records=[{"name":"fahiz","age":22},{"name":"ameen","age":23}]

# with open("student_records.pkl","wb") as serialised:
#     pickle.dump(student_records,serialised)



# with open("student_records.pkl","rb") as deserialised:
#     retrived_data=pickle.load(deserialised)

# print(retrived_data)






import pickle

with open("test.py","r") as file:
    test_file=file.read()

with open("test.py","wb") as serialised:
    pickle.dump(test_file,serialised)



with open("test.py","rb") as deserialised:
    retrived_data=pickle.load(deserialised)

print(retrived_data)








