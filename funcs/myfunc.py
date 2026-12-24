# my own hello function with default value as-- ="world" --
"""
def hello(to="world"):
    print("Hello,", to)

hello()
name = input("Enter your name: ")
hello(name)
"""
# conventional way
def main():
    name = input("Enter your name: ")
    hello(name)

def hello(to="world"):
    print("Hello,",to)

main()
