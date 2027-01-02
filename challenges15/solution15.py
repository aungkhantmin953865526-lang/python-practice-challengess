students = {
    "Aung": 85,
    "Mg Mg": 45,
    "Su Su": 92,
    "Hla Hla": 67,
    "Kyaw": 38,
    "Mya Mya": 75
}
total =0
highest_mark = 0
highest_name = ""
lowest_mark = students["Aung"]
lowest_name = "Aung"
pass_students =[]
top_students = {}
for name,mark in students.items():
    total +=mark
    if mark>highest_mark:
        highest_mark = mark
        highest_name = name
    if mark<lowest_mark:
        lowest_mark = mark
        lowest_name = name
    if mark>=40:
        pass_students.append(name)
average_mark =total /len(students)
for name,mark in students.items():
    if mark>average_mark:
        top_students[name] = mark
        
print("Total mark:",total)
print("Average mark:",average_mark)
print("Highest mark:",highest_mark,"",highest_name)
print("Lowest mark:",lowest_mark,"",lowest_name)
print("Passing students:",pass_students)
print("Top students:",top_students)
print("Number of passing students:",len(pass_students))