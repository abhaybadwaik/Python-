def check(marks_dict):
    for student in marks_dict:
        if student["Maths"] == "absent" and student["Physics"] == "absent" and student["Chemistry"] == "absent":
            print(f"{student['name']} has Failed.")
        elif student["Maths"] > 20 and student["Physics"] > 20 and student["Chemistry"] > 20:
            print(f"{student['name']} has Passed.")
        else:
            print(f"{student['name']} has Failed.")
marks_dict = [
    {"name": "Rajeev", "Maths": 25, "Physics": 16, "Chemistry": 13},
    {"name": "Krishna", "Maths": 25, "Physics": 26, "Chemistry": 25},
    {"name": "Raju", "Maths": 35, "Physics": 33, "Chemistry": 40},
    {"name": "Srikanth", "Maths": 15, "Physics": 16, "Chemistry": 13},
    {"name": "Prathik", "Maths": 25, "Physics": 18, "Chemistry": 13},
    {"name": "Ravalika", "Maths": "absent", "Physics": "absent", "Chemistry": "absent"}
]
check(marks_dict)
