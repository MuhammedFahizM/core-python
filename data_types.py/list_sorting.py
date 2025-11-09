# list3=["bread","mandhi","porotta","chickenfry","salads"]
# list3.sort()
# print(list3)


# number_list=[1,4,2,9,1,0]
# number_list.sort()
# print(number_list)
# print(sort(number_list))             #error


# list3.append(number_list)
# print(list3)
# list3.sort()        #not possible



                            #Other methods

# list3=["bread","mandhi","porotta","chickenfry","salads","Bread"]
# print(list3.index("chickenfry"))      #gives the index position of chickenfry,counting starts from 0
# print(list3.count("bread"))             #prints how many present
# print(list3.reverse())                   #not working due to compiler issue


                                #Iterarting through lists


                #using for loops
# list3=["bread","mandhi","porotta","chickenfry","salads","Bread"]

# for dish in list3:
#     print(f"I picked {dish}")


# index=0
# while index<len(list3):
#     print(list3[index])
#     index+=1



                #Nested lists

# dishes=[["bread","mandhi"],["porotta","chickenfry"],["salads","Bread"]]
# # print(dishes[1][1])             #chicken fry ,its posotion is in index postion 1st list and
#                                  #there also takes the index counting
# print(dishes[2][3])             #index is out of range



# shopping_list=[["vegetables","fruuits","masalas"],["fan","switches","bulbs"],["inners","shirts","pants"]]
# print(shopping_list[2][0])
# shopping_list.append("wires")
# shopping_list[1]="wires"          !!!!!!!!!!
# print(shopping_list)




number_list=[2,3,4,5,7]
# number_list.reverse()
# print(number_list)
# print(min(number_list))            #prints min number in list
print(max(number_list))              #prints max number in list








