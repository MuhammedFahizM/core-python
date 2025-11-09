     
                # Create a dictionary to store students names and marks.update the mark for one student and
                   # retrive another students marks using get() method

# batch_12pm={
# "Roll_no1":{"Name":"Jalal","Mark":45},
# "Roll_no2":{"Name":"Abay","Mark":50},
# "Roll_no3":{"Name":"Fahiz","Mark":30},
# "Roll_no4":{"Name":"Anudev","Mark":42},
# }



# ?update the mark of one student

# corrected_mark=batch_12pm["Roll_no3"].update({"Mark":47})                  # batch_12pm["Roll_no3"]["Mark"]=47
# print(batch_12pm)                                                          #print(batch_12pm)

# corrected_mark=batch_12pm.update({"Roll_no5":{"Name":"Badri","Mark":48}})
# print(batch_12pm)


                  # ? retrive another students mark using get()method


# access_mark=batch_12pm["Roll_no1"].get("Mark")
# print(access_mark)


""" ? create a dictionary mapping students name to their gardes using zip()  """

# names=["ameen","ameer","faslu","roshan"]
# grades=["A grade","C grade","B garde","D garde"]
# students_details=dict(zip(names,grades))
# print(students_details)
                    


"""  ? combine two list of numbers using zip and calculate their sum """
number_list1=[2,3,1,4,5]
number_list2=[9,5,6,7,9]
combined_list=list(zip(number_list1,number_list2))
print(combined_list)
tuple_sum=[(i+j,)for i,j in combined_list]
print(tuple_sum)


"""  ? unzip a zipped object into individual lists """
# zipped_object=[("ameen","A garde"),("faslu","B grade"),("roshan","D grade")]
# names,grades=zip(*zipped_object)

# names=list(names)
# grades=list(grades)

# print(names)
# print(grades)


""" Task Question

1. Create a Book class with attributes like title, author, and price.

2. Add a method called apply_discount() to reduce the price.

3. Create a Special EditionBook class that inherit from Book and adds an attribute called special_feature
 (e.g.. autographed copy),

4. Override the describe() method in both classes to display different messages. """



class Book:
    def __init__(self,title,author,price):
        self.title=title
        self.author=author
        self.price=price

    def apply_discount(self,discount_percentage):
        discount_amount=self.price*(discount_percentage/100)
        self.price-=discount_amount
        return f"Discount of {discount_percentage}% is applied.New price is {self.price}"
    def describe(self):
        return f" The {self.title} written by renowned author {self.author} is priced at Rs.{self.price} "


class SpecialEditionBook(Book):
    def __init__(self, title, author, price,special_feature):
        super().__init__(title, author, price)
        self.special_feature=special_feature
    def describe(self):
        return (f" SPECIAL EDITION : {self.title} by {self.author}  is priced at Rs.{self.price}."
                f" SPECIAL FEATURE : {self.special_feature}")
            
book1=Book("Wings of fire","A.P.J Abdul Kalam",350)
print(book1.describe())
print(book1.apply_discount(10))

book2=SpecialEditionBook("Harry Potter","J.K Rowlling",1500,"Autographed copy")
print(book2.describe())














































