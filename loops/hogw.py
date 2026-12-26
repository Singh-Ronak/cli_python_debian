students = [
    {"name":"Hermoine", "House":"Gryffindor", "Pattronus":"Otter"},
    {"name":"Harry", "House":"Gryffindor", "Pattronus":"Stag"},
    {"name":"Ron", "House":"Gryffindor", "Pattronus":"Jack Russell Terrier"},
    {"name":"Draco", "House":"Slytherin", "Pattronus":None}
]

for student in students:
    print(student["name"], student["House"],student["Pattronus"], sep = ", ")
