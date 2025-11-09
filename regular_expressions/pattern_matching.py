"""                  Matching pattern using
                               match()              """


# import re
# pattern1=r"welcome home"            # r is used to save the string as a reguilar expressions
# pattern2="welcome home fahiz"
# is_it_matching=re.match(pattern1,pattern2)
# print(bool(is_it_matching))          #with bool returns true
# print(is_it_matching)              # without bool : <re.Match object; span=(0, 12), match='welcome home'>
 

"""                    search()          
                    returns if any match found in the entire string                                    """

# import re
# pattern1=r"welcome home"            # r is used to save the string as a reguilar expressions
# pattern2="welcome home fahiz"
# is_it_matching=re.search(pattern1,pattern2)
# print(bool(is_it_matching)) 




"""                  findall()           """
# import re
# pattern1=r"\d+"                          # matches one or more of the thing before it
                                         
# pattern2="I bought 2 packets of milk and a 1 litre of milk"

# print(re.findall(pattern1,pattern2))

                         # output:['2', '1']

                         # output: if given \D = ['I bought ', ' packets of milk and a ', ' litre of milk']

"""                         Replacing patterns                         """

import re
text="He is an excellent student"
to_change=re.sub(r"an excellent","a poor",text)
print(to_change)              # substitutes the given text


















