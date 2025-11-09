

               #Accessing characters

# word="Malappuram is nice!"
# print(word[0])
# print(word[0:6])
# print(word[6:13])



           #string concatenation and repetion:

# greet="hello"+" word"
# greet="hello"+"\nword"
# print(greet)

# laugh="ha"*3
# print(laugh)


# word="Malappuram is nice!"
# print(len(word))              #len used to count the chaacters,it also includes spaces(not index counting)


# word="Malappuram is nice!"
# print("nice" in word )
# print("nice" not in word )



              # STRING METHODS

# word="Malappuram is nice! and BEAUTIFUL"
# print(word.upper())         # capitalize entire string
# print(word.lower())              # entire string to lower case
# print(word.title())               # capitalize first letter of eachword
# print(word.capitalize())          # capitalize first letter each senetence
# print(word.swapcase())             # upper to lower, lower to upper


# word="  Malappuram is nice! and BEAUTIFUL  "
# print(word.strip())            #remove spaces in both sides of the string
# print(word.lstrip())           # remove spaces in left
# print(word.rstrip())            # remove space in right


                #finding and replacing
word="Malappuram is nice! and Malappuram is BEAUTIFUL"
# print(word.find("is"))                 #finds is in the string and returns its index postion
# print(word.rfind("is"))                       
# print(word.replace("Malappuram","Calicut"))         #replace every malapuram in the string with calicut


                      #splitting and joining
# word="Malappuram is nice! and BEAUTIFUL"
# print(word.split())             #returns each word in the string as list:-
                                  #['Malappuram', 'is', 'nice', '!', 'and', 'BEAUTIFUL']
# a=word.split()                               
                                       
# print("-".join(a))



                              #validation methods

# word="Malappuram1122"
# print(word.isalnum())                
# print(word.isdigit())              
# print(word.isalpha())                   #only works for a single word string,if spaces present it will not work
# print(word.isspace())
# print(word.startswith("M"))
# print(word.endswith("2"))











