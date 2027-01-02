def analyze_number(num):

    if num % 2 == 0:
        even_odd = "Even"
    else:
        even_odd = "Odd"

    if num > 0:
        positive_negative = "Positive"
    elif num < 0:
        positive_negative = "Negative"
    else:
        positive_negative = "Zero"

    if num > 100:
        result = "Greater than 100"
    else:
        result = "Not greater than 100"

    return even_odd, positive_negative, result


a, b, c = analyze_number(120)

print("Number Type:", a)
print("Number Status:", b)
print("Comparison:", c)