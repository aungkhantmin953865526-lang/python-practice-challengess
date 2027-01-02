cart = [1500, 2000, 3500, 1000, 2500]
total =0
largest_price =0
cheapest_price = min(cart)
print("Cheapest:",cheapest_price)
largest_price = max(cart)
print("largest:",largest_price)
for i in cart:
    total +=i
    if i>largest_price:
        largest_price=i
if total>5000:
    print("Free Delivery")
else:
    print("Delivery fee required")

print("Total cost:",total)
print("Largest price:",largest_price)
