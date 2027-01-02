def calculator(numbers):
    numbers = [10, 20, 30, 40, 50]
    total = sum(numbers)
    average =total / len(numbers)
    maximun = max(numbers)
    minimun = min(numbers)
    return total, average, maximun, minimun

total, average, maximun, minimun = calculator([10, 20, 30, 40, 50])
print("Total:", total)
print("Average:", average)
print("Maximum:", maximun)
print("Minimum:", minimun)