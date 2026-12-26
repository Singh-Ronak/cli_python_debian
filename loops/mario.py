def main():
    #print_column(3)
    #print_row(4)
    print_box(3)


def print_box(size):
    for _ in range(size):
        print_row(size)
        #print("#" * size)
        print()

def print_row(size):
    for _ in range(size):
        print("#", end="")

'''
def print_row(width):
    print("?" * width)

def print_column(height):
    print("#\n" * height, end = "")
    #for _ in range(height):
    #    print("#")
'''
main()
