employees = {
    "Aung": 350000,
    "Mg Mg": 450000,
    "Su Su": 550000,
    "Hla Hla": 300000,
    "Kyaw": 600000
}
total_salary =0
highest_salary = 0
highest_name = ""
lowest_salary =employees["Aung"]
lowest_name = "Aung"
count = 0
high_salary={}
for name,salary in employees.items():
    print(name,salary)
    total_salary += salary
    if salary >highest_salary:
        highest_salary = salary
        highest_name = name
    if salary >400000:
        count +=1
    if salary >500000:
        high_salary[name] = salary
    #if total_salary/len(employees):
    if salary < lowest_salary:
        lowest_salary = salary
        lowest_name = name
print("Average salary:",total_salary/len(employees))
print("Total_salary:",total_salary)
print("Highest_salary:",highest_salary,"",highest_name)
print("Lowest_salary:",lowest_salary,"",lowest_name)
print("Above 400000:",count)
print("High_salary:",high_salary)