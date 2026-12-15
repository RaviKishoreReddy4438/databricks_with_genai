# Databricks notebook source
# MAGIC %md
# MAGIC # Python Class 2: Collections
# MAGIC
# MAGIC Until now one variable held one value. A **collection** holds many values under one name.
# MAGIC
# MAGIC **What we cover today**
# MAGIC 1. List
# MAGIC 2. Tuple
# MAGIC 3. Dictionary
# MAGIC 4. Set
# MAGIC 5. All four side by side
# MAGIC 6. Changing one collection into another
# MAGIC 7. Practice
# MAGIC
# MAGIC | Collection | Brackets | Everyday picture |
# MAGIC |---|---|---|
# MAGIC | List | `[ ]` | a shopping list: items in order, you can add and remove |
# MAGIC | Tuple | `( )` | a date of birth: fixed, never changes |
# MAGIC | Dictionary | `{key: value}` | a contact card: Name -> Ravi, City -> Hyderabad |
# MAGIC | Set | `{ }` | a guest list: each name only once |

# COMMAND ----------

# MAGIC %md
# MAGIC ## 1. List
# MAGIC Many values, kept in order, inside square brackets `[ ]`. We can change it any time.

# COMMAND ----------

# MAGIC %md
# MAGIC ### Create a list

# COMMAND ----------

cities = ["Hyderabad", "Chennai", "Bengaluru", "Mumbai"]
amounts = [1500, 2500, 800, 3200]
mixed = ["Ravi", 28, 55000.50, True]     # different types can sit together
empty_list = []

print(cities)
print(amounts)
print(mixed)
print(type(cities))

# COMMAND ----------

# How many items?
print(len(cities))

# COMMAND ----------

# MAGIC %md
# MAGIC ### Pick one item by its position
# MAGIC Counting starts from **0**, not 1.
# MAGIC
# MAGIC | Item | Hyderabad | Chennai | Bengaluru | Mumbai |
# MAGIC |---|---|---|---|---|
# MAGIC | From the front | 0 | 1 | 2 | 3 |
# MAGIC | From the back | -4 | -3 | -2 | -1 |

# COMMAND ----------

cities = ["Hyderabad", "Chennai", "Bengaluru", "Mumbai"]

print(cities[0])     # first item
print(cities[2])     # third item
print(cities[-1])    # last item
print(cities[-2])    # second from the end

# COMMAND ----------

# MAGIC %md
# MAGIC ### Pick a range of items (slicing)
# MAGIC `list[start : stop]` gives items from `start` up to, but **not including**, `stop`.

# COMMAND ----------

cities = ["Hyderabad", "Chennai", "Bengaluru", "Mumbai", "Pune"]

print(cities[0:2])    # positions 0 and 1
print(cities[1:4])    # positions 1, 2 and 3
print(cities[:3])     # from the start, first 3
print(cities[2:])     # from position 2 to the end
print(cities[-2:])    # last 2

# COMMAND ----------

# MAGIC %md
# MAGIC ### Change an item

# COMMAND ----------

cities = ["Hyderabad", "Chennai", "Bengaluru", "Mumbai"]

cities[1] = "Kochi"
print(cities)

# COMMAND ----------

# MAGIC %md
# MAGIC ### Add items

# COMMAND ----------

cities = ["Hyderabad", "Chennai"]

cities.append("Mumbai")              # add one item at the end
print(cities)

cities.insert(1, "Pune")             # add at position 1
print(cities)

cities.extend(["Delhi", "Kolkata"])  # add many items at the end
print(cities)

# COMMAND ----------

# Joining two lists with +
south = ["Hyderabad", "Chennai"]
north = ["Delhi", "Jaipur"]

all_cities = south + north
print(all_cities)

# COMMAND ----------

# MAGIC %md
# MAGIC ### Remove items

# COMMAND ----------

cities = ["Hyderabad", "Chennai", "Pune", "Mumbai", "Delhi"]

cities.remove("Pune")        # remove by value
print(cities)

last_city = cities.pop()     # remove the last item and give it back
print(last_city)
print(cities)

first_city = cities.pop(0)   # remove by position
print(first_city)
print(cities)

cities.clear()               # remove everything
print(cities)

# COMMAND ----------

# MAGIC %md
# MAGIC ### Search inside a list

# COMMAND ----------

cities = ["Hyderabad", "Chennai", "Mumbai", "Chennai"]

print("Chennai" in cities)        # is it there?  True
print("Delhi" in cities)          # False
print("Delhi" not in cities)      # True

print(cities.count("Chennai"))    # how many times?  2
print(cities.index("Mumbai"))     # at which position?  2

# COMMAND ----------

# MAGIC %md
# MAGIC ### Sort and reverse

# COMMAND ----------

amounts = [1500, 2500, 800, 3200]

amounts.sort()                     # smallest to biggest, changes the list itself
print(amounts)

amounts.sort(reverse=True)         # biggest to smallest
print(amounts)

amounts.reverse()                  # just flip the current order
print(amounts)

# COMMAND ----------

# sorted() gives a new sorted list and leaves the original untouched
amounts = [1500, 2500, 800, 3200]

new_list = sorted(amounts)

print(new_list)
print(amounts)     # original order is still there

# COMMAND ----------

# MAGIC %md
# MAGIC ### Quick numbers from a list
# MAGIC Same idea as `SUM`, `MIN`, `MAX`, `COUNT` in SQL.

# COMMAND ----------

amounts = [1500, 2500, 800, 3200]

print(sum(amounts))                    # total
print(min(amounts))                    # smallest
print(max(amounts))                    # biggest
print(len(amounts))                    # count
print(sum(amounts) / len(amounts))     # average

# COMMAND ----------

# MAGIC %md
# MAGIC ### A list inside a list
# MAGIC This is how a small table can look: each inner list is one row.

# COMMAND ----------

orders = [
    [101, "Ravi", 1500],
    [102, "Sita", 2500],
    [103, "Arjun", 800]
]

print(orders[0])        # first row
print(orders[1][1])     # second row, second value -> Sita
print(orders[2][2])     # third row, third value  -> 800

# COMMAND ----------

# MAGIC %md
# MAGIC **Try it:** make a list of 5 marks. Print the highest mark, the lowest mark and the top 3 marks. (Hint: sort biggest first, then slice.)

# COMMAND ----------

# Type your code below this line


# COMMAND ----------

# MAGIC %md
# MAGIC ## 2. Tuple
# MAGIC Like a list, but **locked**. Once created, it cannot be changed. Written with round brackets `( )`.
# MAGIC
# MAGIC Use it for values that must stay fixed: a location (latitude, longitude), a date (year, month, day), one record read from a database.

# COMMAND ----------

# MAGIC %md
# MAGIC ### Create a tuple

# COMMAND ----------

location = (17.3850, 78.4867)
order = (101, "Ravi", "Hyderabad", 1500)

print(location)
print(order)
print(type(order))

# COMMAND ----------

# A tuple with one item needs a comma at the end
one_item = (50,)
not_a_tuple = (50)

print(type(one_item))       # tuple
print(type(not_a_tuple))    # int

# COMMAND ----------

# MAGIC %md
# MAGIC ### Read from a tuple
# MAGIC Position, slicing, `len`, `in`, `count` and `index` all work exactly like a list.

# COMMAND ----------

order = (101, "Ravi", "Hyderabad", 1500)

print(order[0])
print(order[-1])
print(order[1:3])
print(len(order))
print("Ravi" in order)
print(order.index("Hyderabad"))
print(order.count(101))

# COMMAND ----------

# MAGIC %md
# MAGIC ### A tuple cannot be changed
# MAGIC Remove the `#` from one line at a time and run it to see the error.

# COMMAND ----------

order = (101, "Ravi", "Hyderabad", 1500)

# order[3] = 2000          # TypeError: cannot change an item
# order.append("Paid")     # AttributeError: a tuple has no append

print(order)

# COMMAND ----------

# MAGIC %md
# MAGIC ### Unpacking: open a tuple into separate variables

# COMMAND ----------

order = (101, "Ravi", "Hyderabad", 1500)

order_id, customer, city, amount = order

print(order_id)
print(customer)
print(city)
print(amount)

# COMMAND ----------

# Swap two values in one line (this uses tuples behind the scenes)
a = 10
b = 20

a, b = b, a

print(a, b)

# COMMAND ----------

# MAGIC %md
# MAGIC ### Joining tuples
# MAGIC We cannot change a tuple, but we can make a **new** one.

# COMMAND ----------

part1 = (101, "Ravi")
part2 = ("Hyderabad", 1500)

full = part1 + part2
print(full)

# COMMAND ----------

# MAGIC %md
# MAGIC ## 3. Dictionary
# MAGIC Stores data as **key -> value** pairs inside `{ }`. We find a value by its **name (key)**, not by its position.
# MAGIC
# MAGIC Think of one row in a SQL table: the key is the column name, the value is the cell.
# MAGIC
# MAGIC This is the most important collection for a data engineer, because **JSON data looks exactly like this**.

# COMMAND ----------

# MAGIC %md
# MAGIC ### Create a dictionary

# COMMAND ----------

customer = {
    "name": "Ravi",
    "city": "Hyderabad",
    "age": 28,
    "is_member": True
}

print(customer)
print(type(customer))
print(len(customer))     # number of key-value pairs

# COMMAND ----------

# MAGIC %md
# MAGIC ### Read a value

# COMMAND ----------

customer = {"name": "Ravi", "city": "Hyderabad", "age": 28}

print(customer["name"])
print(customer["city"])

# COMMAND ----------

# If the key is missing, [ ] gives an error. get() is the safe way.
customer = {"name": "Ravi", "city": "Hyderabad", "age": 28}

# print(customer["phone"])                 # KeyError: remove the # to see it

print(customer.get("phone"))               # None, no error
print(customer.get("phone", "Not given"))  # our own default value
print(customer.get("name", "Not given"))   # key exists, so we get Ravi

# COMMAND ----------

# MAGIC %md
# MAGIC ### Add and change

# COMMAND ----------

customer = {"name": "Ravi", "city": "Hyderabad"}

customer["phone"] = "9876543210"     # new key, so it is added
print(customer)

customer["city"] = "Chennai"         # key already there, so the value is changed
print(customer)

# COMMAND ----------

# Add or change many at once
customer = {"name": "Ravi", "city": "Hyderabad"}

customer.update({"city": "Mumbai", "age": 28, "is_member": True})
print(customer)

# COMMAND ----------

# MAGIC %md
# MAGIC ### Remove

# COMMAND ----------

customer = {"name": "Ravi", "city": "Hyderabad", "age": 28, "phone": "9876543210"}

removed_value = customer.pop("phone")    # remove a key and give back its value
print(removed_value)
print(customer)

del customer["age"]                      # remove a key
print(customer)

customer.clear()                         # remove everything
print(customer)

# COMMAND ----------

# MAGIC %md
# MAGIC ### Look at all keys, all values, all pairs

# COMMAND ----------

customer = {"name": "Ravi", "city": "Hyderabad", "age": 28}

print(customer.keys())       # like the column names
print(customer.values())     # like the cell values
print(customer.items())      # each pair together

# COMMAND ----------

# Is a key there?  (in checks keys, not values)
customer = {"name": "Ravi", "city": "Hyderabad", "age": 28}

print("city" in customer)        # True
print("phone" in customer)       # False
print("Ravi" in customer)        # False, because Ravi is a value, not a key
print("Ravi" in customer.values())   # True

# COMMAND ----------

# MAGIC %md
# MAGIC ### A value can be a list or another dictionary
# MAGIC Real JSON from an API looks like this.

# COMMAND ----------

customer = {
    "name": "Ravi",
    "phones": ["9876543210", "9123456780"],
    "address": {
        "city": "Hyderabad",
        "pincode": "500081"
    }
}

print(customer["phones"])
print(customer["phones"][0])            # first phone
print(customer["address"])
print(customer["address"]["city"])      # go one level inside

# COMMAND ----------

# MAGIC %md
# MAGIC ### A list of dictionaries = a table
# MAGIC Each dictionary is one row. This is the shape we will see again and again in data engineering.

# COMMAND ----------

orders = [
    {"order_id": 101, "customer": "Ravi", "amount": 1500},
    {"order_id": 102, "customer": "Sita", "amount": 2500},
    {"order_id": 103, "customer": "Arjun", "amount": 800}
]

print(len(orders))                # number of rows
print(orders[0])                  # first row
print(orders[1]["customer"])      # second row, customer column
print(orders[-1]["amount"])       # last row, amount column

# COMMAND ----------

# MAGIC %md
# MAGIC **Try it:** make a dictionary for a product with `name`, `price` and `stock`. Then change the price, add a new key `category`, and print the stock using `get`.

# COMMAND ----------

# Type your code below this line


# COMMAND ----------

# MAGIC %md
# MAGIC ## 4. Set
# MAGIC A bag of **unique** values inside `{ }`. Duplicates are removed automatically.
# MAGIC
# MAGIC A set has **no order**, so there is no position 0 or 1. Same idea as `DISTINCT` in SQL.

# COMMAND ----------

# MAGIC %md
# MAGIC ### Create a set

# COMMAND ----------

cities = {"Hyderabad", "Chennai", "Hyderabad", "Mumbai", "Chennai"}

print(cities)          # duplicates are gone. The order may look different on your screen.
print(type(cities))
print(len(cities))

# COMMAND ----------

# An empty set must be made with set(). Empty { } gives a dictionary.
empty_set = set()
empty_dict = {}

print(type(empty_set))
print(type(empty_dict))

# COMMAND ----------

# MAGIC %md
# MAGIC ### Add and remove

# COMMAND ----------

cities = {"Hyderabad", "Chennai"}

cities.add("Mumbai")
cities.add("Chennai")          # already there, so nothing happens
print(cities)

cities.remove("Chennai")       # gives an error if the value is missing
print(cities)

cities.discard("Delhi")        # no error even if the value is missing
print(cities)

# COMMAND ----------

# Is a value there?
cities = {"Hyderabad", "Chennai", "Mumbai"}

print("Chennai" in cities)
print("Delhi" in cities)

# COMMAND ----------

# A set has no positions. Remove the # to see the error.
cities = {"Hyderabad", "Chennai", "Mumbai"}

# print(cities[0])       # TypeError: a set does not support positions

print(sorted(cities))    # sorted() gives a list in order, which we can use

# COMMAND ----------

# MAGIC %md
# MAGIC ### Comparing two sets
# MAGIC These are the same as `UNION`, `INTERSECT` and `EXCEPT` from our SQL classes.

# COMMAND ----------

monday_customers = {"Ravi", "Sita", "Arjun", "Meena"}
tuesday_customers = {"Sita", "Meena", "Kiran"}

# Everyone who came on either day (UNION)
print(monday_customers | tuesday_customers)
print(monday_customers.union(tuesday_customers))

# Who came on both days (INTERSECT)
print(monday_customers & tuesday_customers)
print(monday_customers.intersection(tuesday_customers))

# Who came on Monday but not on Tuesday (EXCEPT)
print(monday_customers - tuesday_customers)
print(monday_customers.difference(tuesday_customers))

# COMMAND ----------

# MAGIC %md
# MAGIC ### The most common use: remove duplicates from a list

# COMMAND ----------

order_cities = ["Hyderabad", "Chennai", "Hyderabad", "Mumbai", "Chennai", "Hyderabad"]

unique_cities = set(order_cities)

print(unique_cities)
print("Total orders:", len(order_cities))
print("Different cities:", len(unique_cities))

# COMMAND ----------

# MAGIC %md
# MAGIC ## 5. All four side by side
# MAGIC
# MAGIC | | List | Tuple | Dictionary | Set |
# MAGIC |---|---|---|---|---|
# MAGIC | Brackets | `[ ]` | `( )` | `{key: value}` | `{ }` |
# MAGIC | Keeps order | Yes | Yes | Yes | No |
# MAGIC | Can be changed | Yes | **No** | Yes | Yes |
# MAGIC | Allows duplicates | Yes | Yes | Keys no, values yes | **No** |
# MAGIC | How we reach a value | by position | by position | by key | only check with `in` |
# MAGIC | Use it when | values will change | values must stay fixed | each value has a name | we need unique values |

# COMMAND ----------

# MAGIC %md
# MAGIC ## 6. Changing one collection into another
# MAGIC Yesterday we used `int()`, `float()` and `str()`. Collections have the same kind of functions: `list()`, `tuple()`, `set()`, `dict()`.

# COMMAND ----------

# List -> tuple (lock it)
cities_list = ["Hyderabad", "Chennai", "Mumbai"]
cities_tuple = tuple(cities_list)

print(cities_tuple)
print(type(cities_tuple))

# COMMAND ----------

# Tuple -> list (unlock it, change it)
order = (101, "Ravi", 1500)

order_list = list(order)
order_list[2] = 2000

print(order_list)

# COMMAND ----------

# List -> set -> list: remove duplicates and get a list back
cities = ["Hyderabad", "Chennai", "Hyderabad", "Mumbai", "Chennai"]

unique_cities = list(set(cities))
print(unique_cities)

unique_sorted = sorted(set(cities))     # unique and in order
print(unique_sorted)

# COMMAND ----------

# Dictionary -> list of keys, list of values
customer = {"name": "Ravi", "city": "Hyderabad", "age": 28}

print(list(customer.keys()))
print(list(customer.values()))

# COMMAND ----------

# Two lists -> one dictionary (column names + one row of values)
columns = ["order_id", "customer", "amount"]
row = [101, "Ravi", 1500]

order = dict(zip(columns, row))
print(order)

# COMMAND ----------

# MAGIC %md
# MAGIC ## 7. Practice
# MAGIC
# MAGIC **Task 1: List**
# MAGIC `sales = [1200, 450, 3000, 780, 1500]`
# MAGIC - Add a new sale of 2200
# MAGIC - Remove the sale of 450
# MAGIC - Print the total, the highest sale and the average
# MAGIC - Print the sales from biggest to smallest
# MAGIC
# MAGIC **Task 2: Tuple**
# MAGIC `employee = (501, "Meena", "Data Engineer", "Chennai")`
# MAGIC - Unpack it into four variables
# MAGIC - Print: `Meena works as a Data Engineer in Chennai`
# MAGIC
# MAGIC **Task 3: Dictionary**
# MAGIC `product = {"name": "Laptop", "price": 55000, "stock": 12}`
# MAGIC - Change the price to 52000
# MAGIC - Add `"brand": "Dell"`
# MAGIC - Remove `stock`
# MAGIC - Print the `warranty` using `get`, with the default `"No warranty info"`
# MAGIC
# MAGIC **Task 4: Set**
# MAGIC `python_batch = {"Ravi", "Sita", "Kiran", "Meena"}` and `sql_batch = {"Sita", "Arjun", "Meena", "Divya"}`
# MAGIC - Who is in both batches?
# MAGIC - Who is only in the Python batch?
# MAGIC - How many different students are there in total?
# MAGIC
# MAGIC **Task 5: Mixed**
# MAGIC `visits = ["Hyderabad", "Pune", "Hyderabad", "Delhi", "Pune", "Hyderabad"]`
# MAGIC - How many times does Hyderabad appear?
# MAGIC - Print the different cities in alphabetical order

# COMMAND ----------

# Task 1: type your code here


# COMMAND ----------

# Task 2: type your code here


# COMMAND ----------

# Task 3: type your code here


# COMMAND ----------

# Task 4: type your code here


# COMMAND ----------

# Task 5: type your code here


# COMMAND ----------

# MAGIC %md
# MAGIC ## Answers
# MAGIC Try the tasks yourself first.

# COMMAND ----------

# Task 1 answer
sales = [1200, 450, 3000, 780, 1500]

sales.append(2200)
sales.remove(450)

print("Total:", sum(sales))
print("Highest:", max(sales))
print("Average:", sum(sales) / len(sales))

sales.sort(reverse=True)
print(sales)

# COMMAND ----------

# Task 2 answer
employee = (501, "Meena", "Data Engineer", "Chennai")

emp_id, name, role, city = employee

print(f"{name} works as a {role} in {city}")

# COMMAND ----------

# Task 3 answer
product = {"name": "Laptop", "price": 55000, "stock": 12}

product["price"] = 52000
product["brand"] = "Dell"
product.pop("stock")

print(product)
print(product.get("warranty", "No warranty info"))

# COMMAND ----------

# Task 4 answer
python_batch = {"Ravi", "Sita", "Kiran", "Meena"}
sql_batch = {"Sita", "Arjun", "Meena", "Divya"}

print("Both:", python_batch & sql_batch)
print("Only Python:", python_batch - sql_batch)
print("Total students:", len(python_batch | sql_batch))

# COMMAND ----------

# Task 5 answer
visits = ["Hyderabad", "Pune", "Hyderabad", "Delhi", "Pune", "Hyderabad"]

print(visits.count("Hyderabad"))
print(sorted(set(visits)))

# COMMAND ----------

# MAGIC %md
# MAGIC ## Common mistakes today
# MAGIC | Mistake | What you see | Fix |
# MAGIC |---|---|---|
# MAGIC | Asked for a position that is not there, like `cities[10]` | `IndexError` | Check `len()`. The last position is `len - 1` |
# MAGIC | Asked for a key that is not there | `KeyError` | Use `.get()` |
# MAGIC | Tried to change a tuple | `TypeError` | Convert to a list first |
# MAGIC | Used a position on a set, like `cities[0]` | `TypeError` | Convert to a list, or use `sorted()` |
# MAGIC | Used `{}` for an empty set | You get a dictionary | Use `set()` |
# MAGIC | Removed a value that is not in the list | `ValueError` | Check with `in` first |
# MAGIC
# MAGIC **Next class:** string operations, `if / elif / else` and function basics.
