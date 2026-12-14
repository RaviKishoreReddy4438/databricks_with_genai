# Databricks notebook source
# MAGIC %md
# MAGIC # Python Class 1: First Steps
# MAGIC
# MAGIC **What we cover today**
# MAGIC 1. Running a cell and `print`
# MAGIC 2. Comments
# MAGIC 3. Variables
# MAGIC 4. Data types: number, text, True/False, None
# MAGIC 5. Changing one type into another
# MAGIC 6. Simple maths
# MAGIC 7. Comparisons
# MAGIC 8. Working with text
# MAGIC 9. Decisions with `if / elif / else`
# MAGIC 10. Practice
# MAGIC
# MAGIC **How to run a cell:** click inside the cell and press `Shift + Enter`.

# COMMAND ----------

# MAGIC %md
# MAGIC ## 1. Our first line of Python
# MAGIC `print` shows something on the screen.

# COMMAND ----------

print("Hello, Data Engineers!")

# COMMAND ----------

print("Welcome to Python")
print(100)
print("Total orders today:", 250)

# COMMAND ----------

# MAGIC %md
# MAGIC **Try it:** print your own name and your city.

# COMMAND ----------

# Type your code below this line


# COMMAND ----------

# MAGIC %md
# MAGIC ## 2. Comments
# MAGIC A line that starts with `#` is a note for humans. Python skips it.

# COMMAND ----------

# This line is a comment. Python ignores it.
print("This line runs")   # a comment can also sit at the end of a line

# COMMAND ----------

# MAGIC %md
# MAGIC ## 3. Variables
# MAGIC A variable is a **name tag for a value**. We store a value once and use it many times.
# MAGIC
# MAGIC Think of it like a labelled box: the label is `customer_name`, the thing inside is `"Ravi"`.

# COMMAND ----------

customer_name = "Ravi"
order_amount = 1500

print(customer_name)
print(order_amount)

# COMMAND ----------

# The value inside a variable can change
order_amount = 1500
print(order_amount)

order_amount = 2000
print(order_amount)

# COMMAND ----------

# MAGIC %md
# MAGIC **Naming rules**
# MAGIC - Use small letters and underscores: `order_amount`, `customer_name`
# MAGIC - No spaces: `order amount` will fail
# MAGIC - Cannot start with a number: `1st_order` will fail
# MAGIC - Capital and small letters are different: `Amount` and `amount` are two different variables

# COMMAND ----------

# MAGIC %md
# MAGIC ## 4. Data types
# MAGIC Every value has a type. The type decides what we can do with the value. Four types cover most of our work.
# MAGIC
# MAGIC | Type | Meaning | Example |
# MAGIC |---|---|---|
# MAGIC | `int` | whole number | `25` |
# MAGIC | `float` | decimal number | `99.5` |
# MAGIC | `str` | text, always inside quotes | `"Hyderabad"` |
# MAGIC | `bool` | yes or no | `True`, `False` |
# MAGIC
# MAGIC These are the same idea as column types in SQL (INT, DECIMAL, VARCHAR, BOOLEAN).

# COMMAND ----------

quantity = 3              # int
price = 499.50            # float
city = "Hyderabad"        # str
is_delivered = True       # bool

print(type(quantity))
print(type(price))
print(type(city))
print(type(is_delivered))

# COMMAND ----------

# MAGIC %md
# MAGIC **Careful:** `100` is a number, `"100"` is text. They look the same but behave differently.

# COMMAND ----------

print(100 + 50)        # number + number = 150
print("100" + "50")    # text + text = 10050  (joined, not added)

# COMMAND ----------

# MAGIC %md
# MAGIC ### Numbers: int and float

# COMMAND ----------

# int: whole numbers, used for counting
total_orders = 250
items_in_cart = 3

# float: numbers with a decimal point, used for money and measurements
price = 499.50
rating = 4.5

print(total_orders, items_in_cart)
print(price, rating)

# COMMAND ----------

# int and float together give a float
print(10 + 2.5)     # 12.5
print(10 / 2)       # 5.0  (division always gives a float)

# COMMAND ----------

# MAGIC %md
# MAGIC ### Text: str

# COMMAND ----------

# Text goes inside quotes. Single or double quotes both work.
city = "Hyderabad"
state = 'Telangana'
pincode = "500081"      # digits inside quotes are still text

print(city, state, pincode)
print(type(pincode))

# COMMAND ----------

# MAGIC %md
# MAGIC **Number or text?** Ask: will I ever do maths on it?
# MAGIC - Amount, quantity, marks: yes, so keep them as numbers
# MAGIC - Phone number, pincode, order ID: no, so keep them as text. Stored as a number, `"0123"` becomes `123` and the first zero is lost.

# COMMAND ----------

# MAGIC %md
# MAGIC ### Yes or no: bool
# MAGIC Only two values: `True` and `False`. The first letter must be capital.

# COMMAND ----------

is_delivered = True
is_cancelled = False

print(is_delivered, is_cancelled)
print(5 > 3)       # a comparison also gives a bool

# COMMAND ----------

# MAGIC %md
# MAGIC ### No value: None
# MAGIC `None` means "nothing here yet". Same idea as `NULL` in SQL.

# COMMAND ----------

delivery_date = None      # order placed, not delivered yet

print(delivery_date)
print(type(delivery_date))

# COMMAND ----------

# MAGIC %md
# MAGIC ## 5. Changing one type into another
# MAGIC Data from files and forms almost always arrives as **text**, even when it looks like a number. We must convert it before doing maths.
# MAGIC
# MAGIC | Function | Converts to | Example | Result |
# MAGIC |---|---|---|---|
# MAGIC | `int()` | whole number | `int("100")` | `100` |
# MAGIC | `float()` | decimal number | `float("99.5")` | `99.5` |
# MAGIC | `str()` | text | `str(100)` | `"100"` |
# MAGIC | `bool()` | True/False | `bool(0)` | `False` |
# MAGIC
# MAGIC This is the same job `CAST` does in SQL.

# COMMAND ----------

# Text -> whole number
amount_text = "100"
amount_number = int(amount_text)

print(amount_number + 50)
print(type(amount_text), type(amount_number))

# COMMAND ----------

# Text -> decimal number
price_text = "499.50"
price = float(price_text)

print(price * 2)

# COMMAND ----------

# Number -> text, needed when joining a number to a sentence with +
order_id = 101
message = "Order number " + str(order_id)

print(message)

# COMMAND ----------

# Whole number -> decimal number
print(float(5))       # 5.0

# COMMAND ----------

# Decimal -> whole number. int() cuts off the decimal part. It does NOT round.
print(int(99.9))            # 99
print(round(99.9))          # 100
print(round(99.456, 2))     # 99.46  (keep 2 decimal places)

# COMMAND ----------

# Anything -> bool. Zero and empty text are False. Everything else is True.
print(bool(0))        # False
print(bool(25))       # True
print(bool(""))       # False
print(bool("Ravi"))   # True

# COMMAND ----------

# MAGIC %md
# MAGIC ### Conversions that fail
# MAGIC Not every text can become a number. Remove the `#` from one line at a time and run it to see the error.

# COMMAND ----------

# int("abc")          # ValueError: letters cannot become a number
# int("12.5")         # ValueError: text with a decimal point needs float()
# "Total: " + 100     # TypeError: cannot join text and a number

print(int(float("12.5")))      # fix for line 2: text -> float -> int
print("Total: " + str(100))    # fix for line 3

# COMMAND ----------

# MAGIC %md
# MAGIC **Try it:** you receive `quantity_text = "4"` and `price_text = "250.75"`. Convert both and print the total bill.

# COMMAND ----------

quantity_text = "4"
price_text = "250.75"

# Type your code below this line


# COMMAND ----------

# MAGIC %md
# MAGIC ## 6. Simple maths

# COMMAND ----------

print(10 + 3)    # add          -> 13
print(10 - 3)    # subtract     -> 7
print(10 * 3)    # multiply     -> 30
print(10 / 3)    # divide       -> 3.3333...
print(10 // 3)   # divide, drop the decimal part -> 3
print(10 % 3)    # remainder    -> 1

# COMMAND ----------

# A small bill calculation
price = 500
quantity = 3

total = price * quantity
gst = total * 0.18
final_amount = total + gst

print("Total:", total)
print("GST:", gst)
print("Final amount:", final_amount)

# COMMAND ----------

# MAGIC %md
# MAGIC **Try it:** a product costs 1200 and there is a 10% discount. Print the price after discount.

# COMMAND ----------

# Type your code below this line


# COMMAND ----------

# MAGIC %md
# MAGIC ## 7. Comparisons
# MAGIC A comparison asks a yes/no question. The answer is always `True` or `False`.
# MAGIC
# MAGIC | Symbol | Meaning |
# MAGIC |---|---|
# MAGIC | `==` | equal to |
# MAGIC | `!=` | not equal to |
# MAGIC | `>` , `<` | greater than, less than |
# MAGIC | `>=` , `<=` | greater or equal, less or equal |
# MAGIC
# MAGIC **Remember:** one `=` stores a value. Two `==` compares two values.

# COMMAND ----------

order_amount = 1500

print(order_amount > 1000)     # True
print(order_amount == 2000)    # False
print(order_amount != 2000)    # True

# COMMAND ----------

# Joining two questions with and / or  (same as AND / OR in SQL WHERE)
order_amount = 1500
city = "Hyderabad"

print(order_amount > 1000 and city == "Hyderabad")   # both must be true
print(order_amount > 5000 or city == "Hyderabad")    # any one must be true
print(not city == "Chennai")                         # flips the answer

# COMMAND ----------

# MAGIC %md
# MAGIC ## 8. Working with text
# MAGIC Real data is messy: extra spaces, mixed capital letters, values stuck together. These tools clean it.

# COMMAND ----------

# f-string: put variables inside a sentence. Note the f before the quote.
customer_name = "Ravi"
order_amount = 1500

print(f"Customer {customer_name} placed an order of Rs.{order_amount}")

# COMMAND ----------

name = "ravi kumar"

print(name.upper())     # RAVI KUMAR
print(name.title())     # Ravi Kumar
print(len(name))        # how many characters -> 10

# COMMAND ----------

# strip removes extra spaces at the start and end
messy_city = "   Hyderabad   "
clean_city = messy_city.strip()

print(f"[{messy_city}]")
print(f"[{clean_city}]")

# COMMAND ----------

# replace swaps one piece of text for another
phone = "98765-43210"
print(phone.replace("-", ""))

# COMMAND ----------

# split breaks one text into pieces
full_name = "Ravi Kumar"
parts = full_name.split(" ")

print(parts)
print(parts[0])    # first piece  (counting starts from 0)
print(parts[1])    # second piece

# COMMAND ----------

# One line from a CSV file, split on the comma
row = "101,Ravi,Hyderabad,1500"
values = row.split(",")

print(values)
print("Customer:", values[1])
print("Amount:", values[3])

# COMMAND ----------

# Every piece from split is text, even the amount. Convert before doing maths.
amount = int(values[3])

print(type(values[3]), type(amount))
print("Amount with delivery charge:", amount + 50)

# COMMAND ----------

# MAGIC %md
# MAGIC **Try it:** the email is `"  SITA@GMAIL.COM  "`. Remove the spaces and make it small letters. (Hint: `.strip()` and `.lower()`)

# COMMAND ----------

# Type your code below this line


# COMMAND ----------

# MAGIC %md
# MAGIC ## 9. Decisions with if / elif / else
# MAGIC The program picks a path based on a condition. This is the same idea as `CASE WHEN` in SQL.
# MAGIC
# MAGIC **Two things to notice**
# MAGIC - The line ends with a colon `:`
# MAGIC - The lines under it are pushed in by 4 spaces. That gap tells Python which lines belong to the `if`.

# COMMAND ----------

order_amount = 1500

if order_amount > 1000:
    print("Free delivery")

# COMMAND ----------

order_amount = 600

if order_amount > 1000:
    print("Free delivery")
else:
    print("Delivery charge: Rs.50")

# COMMAND ----------

# More than two paths: use elif (short for "else if")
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
# MAGIC Python checks from top to bottom and **stops at the first condition that is true**. Change `marks` above and run again to see it.

# COMMAND ----------

# Using and inside an if
order_amount = 2500
is_member = True

if order_amount > 2000 and is_member:
    print("20% discount")
elif order_amount > 2000:
    print("10% discount")
else:
    print("No discount")

# COMMAND ----------

# MAGIC %md
# MAGIC ## 10. Practice
# MAGIC
# MAGIC **Task 1: Order size**
# MAGIC Store an order amount in a variable, then print:
# MAGIC - `Small order` if the amount is below 500
# MAGIC - `Medium order` if it is from 500 to 1999
# MAGIC - `Large order` if it is 2000 or more
# MAGIC
# MAGIC **Task 2: Clean one record**
# MAGIC You get this line from a file: `"102,  sita devi ,CHENNAI,2500"`
# MAGIC - Split it on the comma
# MAGIC - Clean the name so it prints as `Sita Devi`
# MAGIC - Make the city print as `Chennai`
# MAGIC - Print: `Sita Devi from Chennai ordered Rs.2500`
# MAGIC - Add a delivery charge of 50 to the amount and print the new total (the amount is text, so convert it first)
# MAGIC
# MAGIC **Task 3: Final bill**
# MAGIC Price is 800, quantity is 4. If the total is above 3000 give a 10% discount, then add 18% GST. Print the final amount.

# COMMAND ----------

# Task 1: type your code here


# COMMAND ----------

# Task 2: type your code here


# COMMAND ----------

# Task 3: type your code here


# COMMAND ----------

# MAGIC %md
# MAGIC ## Answers
# MAGIC Try the tasks yourself first.

# COMMAND ----------

# Task 1 answer
order_amount = 1200

if order_amount < 500:
    print("Small order")
elif order_amount < 2000:
    print("Medium order")
else:
    print("Large order")

# COMMAND ----------

# Task 2 answer
row = "102,  sita devi ,CHENNAI,2500"
values = row.split(",")

name = values[1].strip().title()
city = values[2].title()
amount = values[3]

print(f"{name} from {city} ordered Rs.{amount}")

total_with_delivery = int(amount) + 50
print("Total with delivery:", total_with_delivery)

# COMMAND ----------

# Task 3 answer
price = 800
quantity = 4

total = price * quantity

if total > 3000:
    total = total - (total * 0.10)

final_amount = total + (total * 0.18)

print("Final amount:", final_amount)

# COMMAND ----------

# MAGIC %md
# MAGIC ## Common mistakes today
# MAGIC | Mistake | What you see | Fix |
# MAGIC |---|---|---|
# MAGIC | Forgot the quotes around text | `NameError` | Put text inside `" "` |
# MAGIC | Used `=` inside an `if` | `SyntaxError` | Use `==` to compare |
# MAGIC | Forgot the `:` after `if` | `SyntaxError` | End the line with `:` |
# MAGIC | Lines under `if` not pushed in | `IndentationError` | Add 4 spaces |
# MAGIC | Added text and a number | `TypeError` | Convert with `int()` or use an f-string |
# MAGIC | Converted text that is not a number, like `int("abc")` | `ValueError` | Check the value, or use `float()` for decimals |
# MAGIC
# MAGIC **Next class:** lists, dictionaries and loops.
