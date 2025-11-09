                              # july 14


# for i in range(5):
#     print("* ",end="")    #end= !!!!!!
      

              # printing multiple rows;


# for i in range(3):
#     print("python",i+1)


    #   square pattern;


# for i in range(2):
#     for j in range(5):
#         print("*",end="")
#     print()


        #    triangle pattern
# for row in range(1,5):
#     for col in range(row):
#         print("* ",end="")
#     print()



# for row in range(5,0,-1):
#     for col in range(row):
#         print("* ",end="")
#     print()
                                                # for row in range(5,0,-1):
                                                    # print()

# for i in range(4):        
#     for k in range(6):
#         print("* ",end="")
#     print()


    # note:

        # outer loops represents no. of rows;
        # inner roops represents how many to print in each row
        # end= means to print in a single row



 

         #  pyramid

# for i in range(5):
    # print(" "*(5-i)+"* "*i)


# for i in range(5,0,-1):
#     print(" "*(5-i)+"* "*i)


     # diamond shape:

# for i in range(5):
#     print(" "*(5-i)+"* "*i)
# for i in range(5,0,-1):
#     print(" "*(5-i)+"* "*i)



     # hollow square:

# for i in range(5):
#     for i in range(5):
#         print("* ",end="")               #not completed
#     print()



                #centerd triangle


for row in range(5):
    print(" "*(5-row-1)+"* "*(row+1))       #bracket for the equation is important



                   # centred triangle


# rows=5
# for row in range(rows):
#     spaces=" "* (rows-row-1)
#     stars="* "* (row+1)
#     print(spaces+stars)

          

                    # centered triangle
# for i in range(5):
#     for j in range(4-i):
#         print(" ",end="")
#     for k in range(i+1):
#         print("*",end=" ")
#     print()


    # pyramid
# rows=5
# for row in range(rows):
#     spaces=" "* (rows-row-1)
#     stars="*"* (2*row+1)
#     print(spaces+stars)
    
                     #pyramid using nested for loops

# rows=5
# for row in range(rows):
#     for space in range(rows-row-1):
#         print(" ",end="")
#     for stars in range(2*row+1):
#         print("*",end="")
#     print()


          #find the range for spaces and stars to each star in row first





