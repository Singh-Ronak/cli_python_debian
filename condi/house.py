# take input name and tell the house in harry potter
name = input("What's your name? ")

# if - elif approach
"""
if name == "Harry" or name == "Ron" or name == "Hermoine":
    print("Gryffindor")
    '''
elif name == "Hermoine":
    print("Gryffindor")
elif name == "Ron":
    print("Gryffindor")
    '''
elif name == "Draco":
    print("Slytherin")
else:
    print("Who?")
"""

# match -- new keyword approach
match name: 
    case "Harry" | "Hermoine" | "Ron":
        print("Gryffindor")
        '''
    case "Hermoine":
        print("Gryffindor")
    case "Ron":
        print("Gryffindor")
        '''
    case "Draco":
        print("Slytherin")
    case _ :  # default case
        print("Who?")
