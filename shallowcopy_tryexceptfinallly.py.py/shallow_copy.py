               # shallow copy:-

# import copy
# og_list=[1,2,[3,4]]
# shallow_copied_list=copy.copy(og_list)               #to edit inner elemnts
# shallow_copied_list[2][0]=99
# print(og_list)
# print(shallow_copied_list)



        # deep copied list:-
# import copy
# og_list=[1,2,[3,4],[5,1,2,[1,2,3]]]
# deep_copied_list=copy.deepcopy(og_list)                  
# deep_copied_list[3][0]=99
# print(og_list)                            #orginal list is untouched
# print(deep_copied_list)                 #index error will occur will occur in deep copy if given index is not found



                           # Error handling:-
# for i in range(1,10)
#     print(i)                            #SyntaxError: expected ':'


# for i in range(1,10):
# print(i)                                #IndentationError: expected an indented block after 'for' statement on line 22


# for i in range():
#     print(i)              #TypeError: range expected at least 1 argument, got 0



# print(a)            #NameError: name 'a' is not defined

# l1=[1,2,4,5]
# print(l1[7])                   #IndexError: list index out of range


# stud={"name":"alice","age":20}
# print(stud["grade"])                    # KeyError: 'grade'



# try:
#     x=5/0      #division by zero
# except:
#     print("oops,you can't divide by zero")
# finally:
#     print("abcd")            


#  print(e.name,e.age.e.emp_id)
#                  ^^^^^^^
# AttributeError: 'int' object has no attribute 'e'



#     return self.name
#            ^^^^^^^^^
#   [Previous line repeated 996 more times]
# RecursionError: maximum recursion depth exceeded








































