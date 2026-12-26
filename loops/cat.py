def main():
    number = get_number()
    meow(number)

def get_number():
    while True:
        n = int(input("What's n? "))
        if n > 0:
            return n
def meow(n):
    for _ in range(n):
        print("meow")
main()

'''
# taking user input in the format we want 
while True:
    n = int(input("What's n? "))
    if n > 0:
        break

for _ in range(n):
    print("meow")




    if n<0:
        continue
    else:
        break
'''



'''
for _ in range(3): # _ is used as a variable only for functioning of for
    print("meow")
print("meow\n" * 3,end='')
'''



"""
# while loops
i = 0
while i<3:
    print("Meow")
    i += 1 # i = i+1
"""
