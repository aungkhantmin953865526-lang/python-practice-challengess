students = {
    "Aung": 85,
    "Mg Mg": 45,
    "Su Su": 92,
    "Hla Hla": 67,
    "Kyaw": 38
}
highest_mark = 0
total_students = ""
for name,mark in students.items():
    print(name,mark)
    if mark>60:
            print("pass")
    else:
            print("Fail")
    if mark>highest_mark:
            highest_mark=mark

print("Highest_mark:",highest_mark)
print("Total_students:",len(students))