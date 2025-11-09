# numbers=[1,2,3,4]
# fruits=["banana","apple","cherry"]
                                             
# paired_list=list(zip(numbers,fruits))        #combines  2 lists
# print(paired_list)                           #[(1, 'banana'), (2, 'apple'), (3, 'cherry')]                       
                                              # doesnot print tuple for 4 because
                                               #it does not have corresponding in the list2

# for i in numbers:
#     for fruit in fruits:
#         print(zip(numbers,fruits))


# for i,fruit in zip(numbers,fruits):
#     print(f"Number:{i},fruits:{fruit}")


                    #practical applications of zip():-        zipped file will be a list with tuples inside (incorrect may be)
                                                                                  

# numbers=[1,2,3,4]
# fruits=["banana","apple","cherry"]

# print(dict(zip(numbers,fruits)))

               # Unzipping a zipped file:-

# a=[(1, 'banana'), (2, 'apple'), (3, 'cherry')]
# numbers,fruits=zip(*a)
# print(numbers)
# print(fruits)








