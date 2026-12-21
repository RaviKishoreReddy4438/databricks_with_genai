# Databricks notebook source
# MAGIC %md
# MAGIC # PySpark basics: our first DataFrame
# MAGIC Today: build a DataFrame from a Python list, then pick columns, pick rows, add columns and sort.

# COMMAND ----------

# MAGIC %md
# MAGIC ## 1. Build a DataFrame from a list of dicts
# MAGIC - Each dict is one row and each key is a column name.
# MAGIC - `spark` is already there in every Databricks notebook.

# COMMAND ----------

data = [
    {"name": "Ravi",   "dept": "IT",      "city": "Hyderabad", "salary": 60000},
    {"name": "Sita",   "dept": "HR",      "city": "Chennai",   "salary": 45000},
    {"name": "Kiran",  "dept": "IT",      "city": "Bengaluru", "salary": 75000},
    {"name": "Anjali", "dept": "Finance", "city": "Hyderabad", "salary": 55000},
    {"name": "Suresh", "dept": "HR",      "city": "Hyderabad", "salary": 40000},
    {"name": "Meena",  "dept": "IT",      "city": "Chennai",   "salary": 82000},
]

df = spark.createDataFrame(data)

# COMMAND ----------

# MAGIC %md
# MAGIC ## 2. Look at the data
# MAGIC - `display` shows the rows.
# MAGIC - `printSchema` shows column names and types.
# MAGIC - `columns` gives the column names as a Python list.
# MAGIC - `count` gives the number of rows.

# COMMAND ----------

display(df)

# COMMAND ----------

df.printSchema()

# COMMAND ----------

print(df.columns)
print(df.count())

# COMMAND ----------

# MAGIC %md
# MAGIC ## 3. select: pick columns

# COMMAND ----------

display(df.select("name", "salary"))

# COMMAND ----------

# MAGIC %md
# MAGIC ## 4. filter: pick rows
# MAGIC The comparison signs are the same as in Python: `>`, `<`, `>=`, `<=`, `==`, `!=`

# COMMAND ----------

display(df.filter(df.salary > 50000))

# COMMAND ----------

display(df.filter(df.dept == "IT"))

# COMMAND ----------

display(df.filter(df.city != "Hyderabad"))

# COMMAND ----------

# MAGIC %md
# MAGIC ## 5. More than one condition
# MAGIC - Use `&` for AND and `|` for OR (not the words `and` / `or`).
# MAGIC - Put each condition in its own brackets.

# COMMAND ----------

# AND: both must be true
display(df.filter((df.dept == "IT") & (df.salary > 70000)))

# COMMAND ----------

# OR: any one is enough
display(df.filter((df.city == "Chennai") | (df.city == "Bengaluru")))

# COMMAND ----------

# Same OR, written shorter
display(df.filter(df.city.isin("Chennai", "Bengaluru")))

# COMMAND ----------

# MAGIC %md
# MAGIC ## 6. withColumn: add a new column
# MAGIC - First the new column's name, then how to calculate it.
# MAGIC - `df` itself does not change. The result is a new DataFrame, so we store it in `df2`.

# COMMAND ----------

df2 = df.withColumn("bonus", df.salary * 0.10)
display(df2)

# COMMAND ----------

# MAGIC %md
# MAGIC ## 7. A column based on a condition
# MAGIC - This is if / elif / else, applied to every row.
# MAGIC - `F` is Spark's box of ready-made functions.

# COMMAND ----------

import pyspark.sql.functions as F

df3 = df.withColumn(
    "level",
    F.when(df.salary >= 70000, "High")
     .when(df.salary >= 50000, "Medium")
     .otherwise("Low")
)
display(df3)

# COMMAND ----------

# MAGIC %md
# MAGIC ## 8. orderBy: sort

# COMMAND ----------

# Low to high
display(df.orderBy("salary"))

# COMMAND ----------

# High to low
display(df.orderBy(df.salary.desc()))

# COMMAND ----------

# By dept, then highest salary first
display(df.orderBy(df.dept.asc(), df.salary.desc()))

# COMMAND ----------

# MAGIC %md
# MAGIC ## 9. All together
# MAGIC Read it top to bottom: take the Hyderabad employees, add a bonus, keep four columns, sort by salary.

# COMMAND ----------

result = (
    df.filter(df.city == "Hyderabad")
      .withColumn("bonus", df.salary * 0.10)
      .select("name", "dept", "salary", "bonus")
      .orderBy(df.salary.desc())
)

display(result)

# COMMAND ----------

# MAGIC %md
# MAGIC ## 10. Something to think about
# MAGIC Run the next cell. It finishes instantly and shows nothing.

# COMMAND ----------

step1 = df.filter(df.salary > 50000)
step2 = step1.withColumn("bonus", step1.salary * 0.10)

# COMMAND ----------

# MAGIC %md
# MAGIC Now run this one. Only now does Spark do the work. Why does it wait? That is the next class.

# COMMAND ----------

display(step2)
