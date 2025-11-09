# a=int("20",8)
# print(a)
 



# print("string"+"ing")

# a='hgfjf.j,ujfjtityftd'
# print(a)


# nums=[1,2,3,4,5]
# for num in nums:
#     if num==3:
#         break
# else:
#     print("loop completed")


# sum=0
# for i in range(1,11):
#     # for j in range(i):
#     sum+=i
# print(sum) 





"""
                    #  occurence counting:-
string = "Python programming is fun"
checked = ""

for char in string:
    if char != " " and char not in checked:
        count = string.count(char)
        print(f"count of {char} is:", count)
        checked += char
"""

# Create a dictionary to store students names and marks.update the mark for one student and
                   # retrive another students marks using get() method



               # Using function method

"""
def update_mark(student_data, roll_number, new_mark):
    # Check if the roll number exists in the dictionary
    if roll_number in student_data:
        # Use .update() on the nested dictionary
        student_data[roll_number].update({"Mark": new_mark})
        print(f"Updated mark of {roll_number} to {new_mark}")
    else:
        print(f"{roll_number} not found in the batch")

# Main dictionary
batch_12pm = {
    "Roll_no1": {"Name": "Jalal", "Mark": 45},
    "Roll_no2": {"Name": "Abay", "Mark": 50},
    "Roll_no3": {"Name": "Fahiz", "Mark": 30},
    "Roll_no4": {"Name": "Anudev", "Mark": 42}
}

# Function call
update_mark(batch_12pm, "Roll_no3", 47)
update_mark(batch_12pm, "Roll_no2", 38)

# View updated dictionary
print(batch_12pm)

"""



               
"""
 Step-by-Step Explanation:
def update_mark(...):
We create a function to update marks for any student by roll number.

if roll_number in student_data:
Before updating, we check if that roll number actually exists to avoid error.

student_data[roll_number].update({"Mark": new_mark}):
This is the key line — we use .update() on the nested dictionary (student info).

update_mark(...) calls:
You can call this function with different roll numbers and marks.

"""


                   #Using For loop
"""
# New marks to update (like from exam results)
new_marks = {
    "Roll_no1": 50,
    "Roll_no3": 41,
    "Roll_no4": 39
}

batch_12pm = {
    "Roll_no1": {"Name": "Jalal", "Mark": 45},
    "Roll_no2": {"Name": "Abay", "Mark": 50},
    "Roll_no3": {"Name": "Fahiz", "Mark": 30},
    "Roll_no4": {"Name": "Anudev", "Mark": 42}
}

# Loop through new marks and update
for roll, mark in new_marks.items():
    if roll in batch_12pm:
        batch_12pm[roll].update({"Mark": mark})
        print(f"{roll} updated to {mark}")
    else:
        print(f"{roll} not found")

# View final result
print(batch_12pm)
"""


"""
Step-by-Step:
new_marks:
This dictionary holds roll numbers and new marks.

for roll, mark in new_marks.items():
Loop through each item to update marks.

Inside loop:
batch_12pm[roll].update({"Mark": mark}) — again using .update()

"""






























