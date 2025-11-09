"""                                     Read and write                                """


# file=open("File handling/example.txt","r")          #opning a file in read mode
# content=file.read()                # "r" is giving for reading the file,we will also gets the output without giving it
# print(content)
# file.close()                            #always close a file after use!

                  # gives what i written in the sample.txt as the output
                  


"""         note:-
The with statement automatically clses the file after operations,preventing errrors"""

# with open("File handling/example.txt","r")as messsage:
#     content=messsage.read()                 
#     print(content)                              


"""            Reading from a file                    """

"""        readline()         """

# with open("File handling/example.txt","r") as message:
#     content=message.readline()
#     print(content)         # reads just the first line of the given file  

"""        readlines()     """

# with open("File handling/example.txt","r") as message:
#     content=message.readlines()
#     print(content)          # reads the file and outputs the data written into a list

                 # output:-
                #  ['             good afternoon mr developer ! what can i do for you today?\n', '  
                #                      we are working on your request...pls wait'            ]



"""                   TASK:-      
task1:open a text file and prits uts contnt line by line using a loop   """



# with open("File handling/example.txt","r") as message:
#     for each_line in message:
#         print(each_line.strip())           # .strip() removes any trailing newline characters



"""task2:count the number of lines       """


# count=0
# with open("File handling/example.txt","r") as message:
#     for each_line in message:
#         count+=1
# print(f"numbers of lines: ",count)

# with open("File handling/example.txt","r") as file:
#     line_count=sum(1 for line in file)
#     print("total numbers of lines: ",line_count)












