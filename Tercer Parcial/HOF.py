students = [
    {"name": "Ana", "grade": 88},
    {"name": "Blanca", "grade": 75},
    {"name": "Carlos", "grade": 95},
    {"name": "Daniel", "grade": 70},
]

nombres = list(map(lambda student: student["name"], students))
mayor_a_80 = list(filter(lambda student: student["grade"] > 80, students))


print("Nombres de los estudiantes:", nombres)
print("Estudiantes con nota mayor a 80:", mayor_a_80)
