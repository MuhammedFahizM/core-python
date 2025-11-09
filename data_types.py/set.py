
# set1={1,2,3,4,5,5,6,6,7,"heelo"}             #cannnot give a list inside a set
# print(set1)

# tuple1=(1,2,3,[12,2])                     #can give a list inside a tuple   
# print(tuple1)


# tuple3=set([2,4,5,5,6])
# print(tuple3)                             # can give list inside a set using set() function



               # Basic set operations:-
#adding and removing elements
# items={1,2,3,4,"banana","apple","grape"}
# items.add("cherry")                   #adds the item at the begining
# items.remove("cherry")                  #throws error if not found if presents it removes the element
# items.discard("banana")                  #no error if not found,if present it removes the item
# items.clear()                           #epmties the set
# print(items)


                       #Mathematical set operations

# items1={1,2,3,4}
# items2={34,5,68}
# print(items1|items2)        #union              #use for numbers
# print(items1&items2)        
# print(items1-items2)      #difference
# print(items1^items2)      #symmetric difference



                              # remving duplicates from the list
# items={1,2,3,4,"banana","apple","grape","banana"}
# print(items)

                          #membership testing:-
# items={1,2,3,4,"banana","apple","grape","banana"}

# print("banana" in items)
# print("alice" in items)

                  #set comparison:-
# setA={1,2}
# setB={1,2,3}
# print(setA.issubset(setB))
# print(setB.issubset (setA))





