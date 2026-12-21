# Databricks notebook source
# MAGIC %md
# MAGIC # Python Class 3: Decisions, Loops and Functions
# MAGIC
# MAGIC Until now our code ran every line, once, from top to bottom. Today we learn to control that.
# MAGIC
# MAGIC **What we cover today**
# MAGIC 1. Quick recap: comparisons
# MAGIC 2. Decisions: `if`, `else`, `elif`
# MAGIC 3. `while` loop
# MAGIC 4. `for` loop
# MAGIC 5. Functions
# MAGIC 6. Everything together
# MAGIC 7. Practice
# MAGIC
# MAGIC | Tool | What it does | Everyday picture |
# MAGIC |---|---|---|
# MAGIC | `if` | run some lines only when a condition is true | "If it rains, take an umbrella" |
# MAGIC | `while` | repeat as long as a condition stays true | "Keep stirring until the sugar melts" |
# MAGIC | `for` | repeat once for every item in a collection | "Check every answer sheet in the pile" |
# MAGIC | function | give a name to a set of steps and reuse it | "A recipe: write once, cook many times" |

# COMMAND ----------

# MAGIC %md
# MAGIC ## 1. Quick recap: comparisons
# MAGIC A comparison asks a yes/no question. The answer is always `True` or `False`. Every `if` and every `while` runs on one of these.
# MAGIC
# MAGIC | Symbol | Meaning |
# MAGIC |---|---|
# MAGIC | `==` | equal to |
# MAGIC | `!=` | not equal to |
# MAGIC | `>` , `<` | greater than, less than |
# MAGIC | `>=` , `<=` | greater or equal, less or equal |
# MAGIC | `in` | is the value inside a collection |
# MAGIC
# MAGIC **Remember:** one `=` stores a value. Two `==` compares two values.

# COMMAND ----------

order_amount = 1500
city = "Hyderabad"

print(order_amount > 1000)
print(order_amount == 2000)
print(city != "Chennai")
print(city in ["Hyderabad", "Chennai", "Mumbai"])

# COMMAND ----------

# Joining two questions: and / or / not  (same as AND / OR / NOT in a SQL WHERE)
order_amount = 1500
city = "Hyderabad"

print(order_amount > 1000 and city == "Hyderabad")   # both must be true
print(order_amount > 5000 or city == "Hyderabad")    # any one must be true
print(not city == "Chennai")                         # flips the answer

# COMMAND ----------

# MAGIC %md
# MAGIC ## 2. Decisions: if, else, elif
# MAGIC The program picks a path based on a condition. Same idea as `CASE WHEN` in SQL.
# MAGIC
# MAGIC **Two rules**
# MAGIC - The `if` line ends with a colon `:`
# MAGIC - The lines under it are pushed in by 4 spaces. That gap (indentation) tells Python which lines belong to the `if`.

# COMMAND ----------

# MAGIC %md
# MAGIC ### Only if

# COMMAND ----------

order_amount = 1500

if order_amount > 1000:
    print("Free delivery")

print("Thank you for shopping")     # not pushed in, so it always runs

# COMMAND ----------

# Change the amount to 500 and run again. Which line disappears?
order_amount = 500

if order_amount > 1000:
    print("Free delivery")
    print("You saved Rs.50")

print("Thank you for shopping")

# COMMAND ----------

# MAGIC %md
# MAGIC ### if and else: two paths

# COMMAND ----------

order_amount = 600

if order_amount > 1000:
    print("Free delivery")
else:
    print("Delivery charge: Rs.50")

# COMMAND ----------

# MAGIC %md
# MAGIC ### if, elif, else: many paths
# MAGIC `elif` is short for "else if". We can have as many `elif` lines as we need.

# COMMAND ----------

marks = 72

if marks >= 90:
    print("Grade A")
elif marks >= 70:
    print("Grade B")
elif marks >= 50:
    print("Grade C")
else:
    print("Fail")

# COMMAND ----------

# MAGIC %md
# MAGIC Python checks from top to bottom and **stops at the first condition that is true**. So the order of the conditions matters.

# COMMAND ----------

# Wrong order: 95 is also >= 50, so Python stops there and never reaches Grade A
marks = 95

if marks >= 50:
    print("Grade C")
elif marks >= 70:
    print("Grade B")
elif marks >= 90:
    print("Grade A")

# COMMAND ----------

# MAGIC %md
# MAGIC ### Conditions with and / or

# COMMAND ----------

order_amount = 2500
is_member = True

if order_amount > 2000 and is_member:
    print("20% discount")
elif order_amount > 2000 or is_member:
    print("10% discount")
else:
    print("No discount")

# COMMAND ----------

# MAGIC %md
# MAGIC ### Decisions with collections
# MAGIC From last class: `in` checks whether a value is inside a list, or a key is inside a dictionary.

# COMMAND ----------

delivery_cities = ["Hyderabad", "Chennai", "Mumbai"]
customer_city = "Pune"

if customer_city in delivery_cities:
    print("We deliver to your city")
else:
    print("Sorry, we do not deliver there yet")

# COMMAND ----------

customer = {"name": "Ravi", "city": "Hyderabad"}

if "phone" in customer:
    print("Phone:", customer["phone"])
else:
    print("Phone number is missing")

# COMMAND ----------

# MAGIC %md
# MAGIC **Try it:** store a temperature in a variable. Print `Hot` if it is above 35, `Pleasant` if it is from 20 to 35, and `Cold` if it is below 20.

# COMMAND ----------

# Type your code below this line


# COMMAND ----------

# MAGIC %md
# MAGIC ## 3. while loop
# MAGIC A loop **repeats** lines of code. `while` keeps repeating **as long as the condition is true**.
# MAGIC
# MAGIC Every `while` loop needs three things:
# MAGIC 1. A starting value
# MAGIC 2. A condition to check
# MAGIC 3. A line inside the loop that changes the value, so the loop can end

# COMMAND ----------

count = 1                 # 1. starting value

while count <= 5:         # 2. condition
    print("Count is", count)
    count = count + 1     # 3. change the value

print("Loop finished")

# COMMAND ----------

# MAGIC %md
# MAGIC **Shortcut:** `count += 1` means the same as `count = count + 1`. Likewise `-=`, `*=`.

# COMMAND ----------

# How many months to save Rs.10000 if we save Rs.3000 a month?
savings = 0
months = 0

while savings < 10000:
    savings += 3000
    months += 1
    print(f"Month {months}: saved Rs.{savings}")

print("Target reached in", months, "months")

# COMMAND ----------

# Process a queue until it is empty
pending_files = ["jan.csv", "feb.csv", "mar.csv"]

while len(pending_files) > 0:
    file_name = pending_files.pop(0)
    print("Processing", file_name)

print("All files done")

# COMMAND ----------

# MAGIC %md
# MAGIC ### Danger: the loop that never ends
# MAGIC If we forget the line that changes the value, the condition stays true forever. This is called an **infinite loop**.
# MAGIC
# MAGIC Do **not** run the cell below as it is. If a cell ever gets stuck, press the **Stop / Interrupt** button on the cell.

# COMMAND ----------

# count = 1
# while count <= 5:
#     print("Count is", count)
#     # we forgot: count = count + 1

print("The loop above is commented out on purpose")

# COMMAND ----------

# MAGIC %md
# MAGIC **Try it:** using `while`, print the 7 times table from 7 x 1 up to 7 x 10.

# COMMAND ----------

# Type your code below this line


# COMMAND ----------

# MAGIC %md
# MAGIC ## 4. for loop
# MAGIC `for` runs the lines once **for every item in a collection**. It stops on its own when the items are over, so we do not need a counter.
# MAGIC
# MAGIC This is the loop a data engineer uses most: go through every file, every row, every table.

# COMMAND ----------

# MAGIC %md
# MAGIC ### Loop over a list

# COMMAND ----------

cities = ["Hyderabad", "Chennai", "Mumbai"]

for city in cities:
    print(city)

# COMMAND ----------

# MAGIC %md
# MAGIC `city` is just a name we chose. In each round it holds the next item from the list. Any name works, but pick one that reads well: `for city in cities`, `for order in orders`, `for file in files`.

# COMMAND ----------

amounts = [1500, 2500, 800]

for amount in amounts:
    gst = amount * 0.18
    print(f"Amount: {amount}, GST: {gst}")

# COMMAND ----------

# MAGIC %md
# MAGIC ### Loop a fixed number of times with range()

# COMMAND ----------

# range(5) gives 0, 1, 2, 3, 4  (starts at 0, stops before 5)
for number in range(5):
    print(number)

# COMMAND ----------

# range(start, stop): stop is not included
for number in range(1, 6):
    print(number)

# COMMAND ----------

# The 7 times table, this time with for
for number in range(1, 11):
    print(f"7 x {number} = {7 * number}")

# COMMAND ----------

# MAGIC %md
# MAGIC ### Loop over a dictionary

# COMMAND ----------

customer = {"name": "Ravi", "city": "Hyderabad", "age": 28}

# Looping a dictionary gives its keys
for key in customer:
    print(key, "->", customer[key])

# COMMAND ----------

# items() gives the key and the value together
customer = {"name": "Ravi", "city": "Hyderabad", "age": 28}

for key, value in customer.items():
    print(f"{key}: {value}")

# COMMAND ----------

# MAGIC %md
# MAGIC ### Running total: SUM by hand
# MAGIC Start a variable at 0 **before** the loop. Add to it **inside** the loop. Read it **after** the loop.

# COMMAND ----------

amounts = [1500, 2500, 800, 3200]

total = 0

for amount in amounts:
    total += amount

print("Total:", total)

# COMMAND ----------

# MAGIC %md
# MAGIC ### for + if: WHERE by hand

# COMMAND ----------

amounts = [1500, 2500, 800, 3200, 450]

for amount in amounts:
    if amount > 1000:
        print(amount, "is a big order")

# COMMAND ----------

# Counting and collecting the matching items
amounts = [1500, 2500, 800, 3200, 450]

big_orders = []
count = 0

for amount in amounts:
    if amount > 1000:
        big_orders.append(amount)
        count += 1

print("Big orders:", big_orders)
print("How many:", count)

# COMMAND ----------

# MAGIC %md
# MAGIC ### Loop over a table (a list of dictionaries)
# MAGIC Each round gives us one row. This is the pattern we will use the most.

# COMMAND ----------

orders = [
    {"order_id": 101, "customer": "Ravi", "city": "Hyderabad", "amount": 1500},
    {"order_id": 102, "customer": "Sita", "city": "Chennai", "amount": 2500},
    {"order_id": 103, "customer": "Arjun", "city": "Hyderabad", "amount": 800},
    {"order_id": 104, "customer": "Meena", "city": "Mumbai", "amount": 3200}
]

for order in orders:
    print(order["customer"], "ordered Rs.", order["amount"])

# COMMAND ----------

# SELECT customer, amount FROM orders WHERE city = 'Hyderabad'
for order in orders:
    if order["city"] == "Hyderabad":
        print(order["customer"], order["amount"])

# COMMAND ----------

# SELECT SUM(amount) FROM orders WHERE city = 'Hyderabad'
hyderabad_total = 0

for order in orders:
    if order["city"] == "Hyderabad":
        hyderabad_total += order["amount"]

print("Hyderabad total:", hyderabad_total)

# COMMAND ----------

# MAGIC %md
# MAGIC ### for or while?
# MAGIC | | `for` | `while` |
# MAGIC |---|---|---|
# MAGIC | Use it when | we know what to go through (a list, a range) | we repeat until something happens |
# MAGIC | Stops when | the items are over | the condition becomes false |
# MAGIC | Risk of never ending | No | Yes, if the value never changes |
# MAGIC | Example | process every file in a folder | keep retrying until the connection works |

# COMMAND ----------

# MAGIC %md
# MAGIC **Try it:** `marks = [45, 82, 67, 91, 38]`. Using `for`, print each mark with `Pass` if it is 50 or more, else `Fail`. Then print how many passed.

# COMMAND ----------

# Type your code below this line

