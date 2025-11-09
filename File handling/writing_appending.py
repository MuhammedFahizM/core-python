
"""          writing        """

# with open("File handling/example.txt","w") as file:
#     file.write(" Hoping that you recieved what you were looking for!\n")
            # this will overwrite the entire existing data and writes the data you give



"""                             working with binary files       """


with open("File handling/image/demo.png","rb") as source_file:
    content=source_file.read()
with open("File handling/image/demo2.jpg","wb") as destination_file:
    destination_file.write(content)
                               # source image will write destination image and two images will be the source image
















