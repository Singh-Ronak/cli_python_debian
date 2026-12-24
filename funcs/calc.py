def main():
    x = int(input("What's x? "))
    print("x squared is", square(x))

def square(n):
    return n * n

main()

'''
# variables
x = input("What is x: ")
y = input("What is y: ")

# Changing str values to int
# z = int(x) + int(y)


# Float
x = float(x)
y = float(y)
"""
# rounding up to integers
z = round(x + y)
# formatting the output
print(f"{z:,}")

# printing the result
print(x + y)
"""
z = round(x/y, 2)
print(z)

# special f-string format for number of floating values
print(f"{z:.2f}")
'''
