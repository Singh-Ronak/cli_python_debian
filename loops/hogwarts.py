'''
students = ["Hermoine", "Harry", "Ron", "Draco"]
houses = ["Gryffindor","Gryffindor","Gryffindor","Slytherin"]

for i in range(len(students)):
    print(i+1, students[i])

'''
# dict to represent the same thing
students={
    "Hermoine":"Gryffindor",
    "Harry":"Gryffindor",
    "Ron":"Gryffindor",
    "Draco":"Slytherin",
}

for student in students:
    print(student, students[student], sep=', ')


'''
for student in students:
    print(student)
'''
"""
print(students[0])
print(students[1])
print(students[2])
"""
