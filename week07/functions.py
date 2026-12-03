# LAB 7: SELF ASSESSMENT & REFLECTION
# Question 1: The first bug I noitced was 'total = sale' because the final total came out way too low when I ran it. I found it by looking at the loop logic after seeing the wrong output. It shows that my instincts are okay at catching math logic errors, but I usualy need to run the code first to see the mistake. 
# Quetsion 2: apply_discount takes a base price and a tier string. It calculatesthe markdown and returns the discounted total. A colleague could use it without reading the actual code because the fucntion name and inputs are pretty self-explanatory. 
# Question 3: I did use AI as a guide to help structure the code step by step and fix a couple of formatting errors along the way, however I do believe that AI just shortened my understanding not really help me. 
# --- Exercise 1 ---

def calculate_tax(price, rate):
    return price * rate

# Verification test to test the expected output 
tax1 = calculate_tax(100, 0.07)
tax2 = calculate_tax(250, 0.08)

print(f"Tax on $100 at 7%: ${tax1:.2f}")
print(f"Tax on $250 at 8%: ${tax2:.2f}")

# --- Exercise 2 ---

def apply_discount(price, tier): 
    if tier == "gold":
        return price * (1 - 0.15)
    elif tier == "silver":
        return price * (1 - 0.10)
    elif tier == "bronze":
        return price * (1 - 0.05) 
    else: 
        return price * (1 - 0.00)

# Verification tests
print(f"gold: ${apply_discount(200, 'gold'):.2f}")
print(f"silver: ${apply_discount(200, 'silver'):.2f}")
print(f"bronze: ${apply_discount(200, 'bronze'):.2f}")
print(f"none: ${apply_discount(200, 'none'):.2f}")

# --- Exercise 3 ---
discounted_test = apply_discount(200, "gold")
tax_test = calculate_tax(discounted_test, 0.07)
final_test = discounted_test + tax_test

print(f"Manual gold calculation: ${final_test:.2f}")

# 2. Creating the formal composed function 
def final_price(price, tier, tax_rate):
    discounted = apply_discount(price, tier)
    tax = calculate_tax(discounted, tax_rate)
    return discounted + tax

# Verification test for the new function 
print(f"Function gold calculation: ${final_price(200, 'gold', 0.07):.2f}")

# --- Exercise 4 ---

# List of orders to process (Price, Tier)
orders = [(200, "gold"), (150, "silver"), (80, "bronze"), (500, "none")]

# Loop thorugh each order in the list
for price, tier in orders: 
    total = final_price(price, tier, 0.07)
    print(f"Price: ${price:<5} | Tier: {tier:<6} | Final Total: ${total:.2f}")

# --- Exercise 5 ---

sales = [120, 80, 250, 175, 90]

# Bug 1 Fixed: Changed '=' to '+=' s0 it basically sums the sales up 
total = 0
for sale in sales: 
    total += sale 
    print(f"Total: ${total}")

# Count block 
count = 0 
for sale in sales: 
    count += 1
print(f"Count: {count}")

# Bug 2 Fixed: I basically just changed '<=' to '<' to prevent a list index out of range crash. 
i = 0
while i < len(sales):
    print(sales[i])
    i += 1

# --- Exercise 6 ---

x = 100 # global variable 

def double_it():
    x = 999 # local variable - different from global x!
    return x * 2

print(x)          
print(double_it())
print(x)

# EXPLANATION OF SCOPE: I believe that "scope" pretty much determines where a variable can be seen and used when inside of a program. 
# Why the output is what it is: 
#1. I believe that the first print (x) outputs 100 because iit basically read the GLOBAL variable defined at the very top of the script. 
#2. The print(double_it()) outputs 1998 because it ran the function. Inside the function, a local variable 'x' is set to 999, and 999 * 2 is 1998. 
#3. The final print (x) output 100 again and I believe that this is because changing the local 'x' inside the function sandbox did not affect the global 'x' outside of it. 