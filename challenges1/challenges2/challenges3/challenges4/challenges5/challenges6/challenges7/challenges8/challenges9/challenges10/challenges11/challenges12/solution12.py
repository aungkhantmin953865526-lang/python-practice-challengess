cart = [1500, 2500, 3000, 4500, 1000, 5000]
total = 0
largest = max(cart)
print("Largest:", largest)
smallest = min(cart)
print("Smallest:", smallest)
count =0
another_cart = []
for i in cart:
    total += i
if total >10000:
    print("You get 10% discount")

print("Total:",total)
for price in cart:
    if price > 2000:
        count += 1

print("Above 2000:", count)
for price in cart:
    if price >3000:
        another_cart.append(price)
print("Another_cart:", another_cart)



