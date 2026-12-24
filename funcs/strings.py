# asking user input and fixing string using methods 
name = input("Enter your full name: ").strip().title()

# Split user's name into first and last name
first, last = name.split(" ")
"""
# String methods
# .strip() --remove whitespaces
name = name.strip()

# .capitalize() --capitalize first letter
name = name.capitalize()

# .title() --title format the str variable
name = name.title()
"""

# Say hello to user
print(f"Hello, {first}")

