"""
Refelction: 
1. The most surprising part about Python lists is how methods like .append() and .sort() update the original list right away without needing to reassign it to a new variable. Starting index counts at zero instead of one also took a second to get used to when grabbing specific items from the middle or end. 
2. When I worked as a hostess at my dad's restaurant, we had to go tohrugh nightly check totals and table counts manually in Excel to see which nights borught the highest revenue or calculate discounts for specials. Putting those nightly totals into a Python list with a simple loop would have filtered out the busy nights and calculated everything automatically instead of doing it by hand.
"""
# Exercise 1 
inventory = ["pen", "notebook", "stapler", "tape", "marker"]
print(inventory)
print(len(inventory))

# Exercise 2 
first_item = inventory[0]
last_item = inventory[-1]
middle_index = len(inventory)//2
middle_item = inventory[middle_index]

print(first_item, "|", last_item, "|", middle_item)

# Exercise 3 
print(inventory[:3])
print(inventory[-2:])
print(inventory[::2])

# Exercise 4 
inventory.append("envelope")
print(inventory)

inventory.remove("tape")
print(inventory)

inventory.sort()
print(inventory)

# Exercise 5 
coords = (40.7128, -74.0060)
try: 
    coords[0] = 99
except TypeError:
    print("Tuples are immutable, which protects fixed coordinates from being accidentally modified.")

print(coords)

# Exercise 6 
sales = [180, 250, 75, 480, 200]
total_sales = sum(sales)
count_sales = len(sales)
avg_sales = total_sales / count_sales 

print(f"Total: {total_sales} | Average: {avg_sales} | Best: {max(sales)} | Worst: {min(sales)}")

# Exercise 7 
prices = [9.99, 14.99, 4.99, 24.99, 1.99]
discounted = []

for price in prices: 
    discounted.append(round(price*0.90, 2))

print("Original:", prices)
print("Discounted:", discounted)

# Exercise 8 
sales = [340, 127, 589, 204, 467, 88, 731, 315, 62, 490]
high_sales = []

for sale in sales: 
    if sale > 300: 
        high_sales.append(sale)

avg_high = sum(high_sales) / len(high_sales)
print(f"{high_sales} | Count: {len(high_sales)} | Avg: {avg_high:.2f}")