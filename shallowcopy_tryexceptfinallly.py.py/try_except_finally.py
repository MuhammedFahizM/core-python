# try:
#     x=5/0      #division by zero
# except ZeroDivisionError:
#     print("oops,you can't divide by zero")


# try:
#     x=5/0      #division by zero
# except:
#     print("oops,you can't divide by zero")



# try:
#     x=5/0      #division by zero
# except:
#     print("oops,you can't divide by zero")
# finally:
#     print("abcd")                              # ZeroDivisionError: division by zero



try:
    file=open(r"C:\Users\HP\Desktop\fahiz\abcd.py\sample.txt","r")
    print(file.read())
except FileNotFoundError:
    print("file not found")
finally:
    print("")

































