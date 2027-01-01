numbers = [12, 45, 8, 67, 23, 90, 34, 11]
total = 0
Even = 0
Odd =0
largest =max(numbers)
print("largest:",largest)
smallest =min(numbers)
print("smallest",smallest)
for i in numbers:
    total +=i
    if i % 2 ==0:
        Even +=1
    else:
        Odd +=1

print("Even:",Even)
print("Odd:",Odd)
print("total:",total)
