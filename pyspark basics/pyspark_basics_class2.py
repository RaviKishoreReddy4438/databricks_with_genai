# Databricks notebook source
# MAGIC %md
# MAGIC # PySpark basics, class 2: conditions, sorting and summaries
# MAGIC Today: more than one filter condition, `orderBy`, then `groupBy` with aggregations.

# COMMAND ----------

# MAGIC %md
# MAGIC ## 0. Our data
# MAGIC Same employees as yesterday, with a few more rows so the summaries are interesting.

# COMMAND ----------

data = [
    {"name": "Ravi",    "dept": "IT",      "city": "Hyderabad", "salary": 60000},
    {"name": "Sita",    "dept": "HR",      "city": "Chennai",   "salary": 45000},
    {"name": "Kiran",   "dept": "IT",      "city": "Bengaluru", "salary": 75000},
    {"name": "Anjali",  "dept": "Finance", "city": "Hyderabad", "salary": 55000},
    {"name": "Suresh",  "dept": "HR",      "city": "Hyderabad", "salary": 40000},
    {"name": "Meena",   "dept": "IT",      "city": "Chennai",   "salary": 82000},
    {"name": "Arjun",   "dept": "Finance", "city": "Bengaluru", "salary": 68000},
    {"name": "Lakshmi", "dept": "IT",      "city": "Hyderabad", "salary": 91000},
    {"name": "Vijay",   "dept": "HR",      "city": "Bengaluru", "salary": 45000},
    {"name": "Divya",   "dept": "Finance", "city": "Chennai",   "salary": 52000},
]

df = spark.createDataFrame(data)
display(df)

# COMMAND ----------

# MAGIC %md
# MAGIC ## 1. Quick recall: one condition

# COMMAND ----------

display(df.filter(df.salary > 50000))

# COMMAND ----------

# MAGIC %md
# MAGIC ## 2. Two conditions with AND
# MAGIC - `&` means AND: **both** must be true.
# MAGIC - Put each condition in its own brackets.

# COMMAND ----------

# IT employees who earn more than 70000
display(df.filter((df.dept == "IT") & (df.salary > 70000)))

# COMMAND ----------

# Salary between 50000 and 70000
display(df.filter((df.salary >= 50000) & (df.salary <= 70000)))

# COMMAND ----------

# The same "between", written shorter
display(df.filter(df.salary.between(50000, 70000)))

# COMMAND ----------

# MAGIC %md
# MAGIC ## 3. Two conditions with OR
# MAGIC - `|` means OR: **any one** is enough.

# COMMAND ----------

# Employees in Chennai or Bengaluru
display(df.filter((df.city == "Chennai") | (df.city == "Bengaluru")))

# COMMAND ----------

# The same OR, written shorter
display(df.filter(df.city.isin("Chennai", "Bengaluru")))

# COMMAND ----------

# MAGIC %md
# MAGIC ## 4. NOT
# MAGIC - `~` means NOT: it flips the condition.

# COMMAND ----------

# Everyone except HR
display(df.filter(~(df.dept == "HR")))

# COMMAND ----------

# Everyone outside Chennai and Bengaluru
display(df.filter(~df.city.isin("Chennai", "Bengaluru")))

# COMMAND ----------

# MAGIC %md
# MAGIC ## 5. Mixing AND with OR
# MAGIC Brackets decide which part is checked first, just like in maths.

# COMMAND ----------

# (IT or Finance) and salary above 60000
display(df.filter(((df.dept == "IT") | (df.dept == "Finance")) & (df.salary > 60000)))

# COMMAND ----------

# MAGIC %md
# MAGIC ## 6. Two filters, one after another
# MAGIC This gives the same result as AND. Use whichever is easier to read.

# COMMAND ----------

display(df.filter(df.dept == "IT").filter(df.salary > 70000))

# COMMAND ----------

# MAGIC %md
# MAGIC ## 7. orderBy: sort the rows

# COMMAND ----------

# Low to high (the default)
display(df.orderBy("salary"))

# COMMAND ----------

# High to low
display(df.orderBy(df.salary.desc()))

# COMMAND ----------

# Sort by two columns: dept A to Z, and inside each dept the highest salary first
display(df.orderBy(df.dept.asc(), df.salary.desc()))

# COMMAND ----------

# Filter first, then sort: Hyderabad employees, highest paid first
display(df.filter(df.city == "Hyderabad").orderBy(df.salary.desc()))

# COMMAND ----------

# Top 3 highest paid employees
display(df.orderBy(df.salary.desc()).limit(3))

# COMMAND ----------

# MAGIC %md
# MAGIC ## 8. Aggregations on the whole table
# MAGIC An aggregation turns many rows into one number: a count, a total, an average, a smallest or a largest.
# MAGIC `F` is Spark's box of ready-made functions.

# COMMAND ----------

import pyspark.sql.functions as F

display(
    df.agg(
        F.count("name").alias("employees"),
        F.sum("salary").alias("total_salary"),
        F.avg("salary").alias("avg_salary"),
        F.min("salary").alias("lowest_salary"),
        F.max("salary").alias("highest_salary"),
    )
)

# COMMAND ----------

# MAGIC %md
# MAGIC ## 9. groupBy: one summary per group
# MAGIC `groupBy` puts rows with the same value into one bucket. The aggregation then runs once per bucket.

# COMMAND ----------

# How many employees in each dept?
display(df.groupBy("dept").count())

# COMMAND ----------

# Average salary in each dept
display(df.groupBy("dept").agg(F.avg("salary").alias("avg_salary")))

# COMMAND ----------

# Several summaries per dept at once
display(
    df.groupBy("dept").agg(
        F.count("name").alias("employees"),
        F.sum("salary").alias("total_salary"),
        F.round(F.avg("salary"), 0).alias("avg_salary"),
        F.min("salary").alias("lowest_salary"),
        F.max("salary").alias("highest_salary"),
    )
)

# COMMAND ----------

# MAGIC %md
# MAGIC ## 10. Group by two columns
# MAGIC One row for every dept and city combination.

# COMMAND ----------

display(
    df.groupBy("dept", "city").agg(
        F.count("name").alias("employees"),
        F.sum("salary").alias("total_salary"),
    )
)

# COMMAND ----------

# MAGIC %md
# MAGIC ## 11. Sort the summary

# COMMAND ----------

# Which dept pays the most on average?
dept_summary = df.groupBy("dept").agg(F.avg("salary").alias("avg_salary"))

display(dept_summary.orderBy(dept_summary.avg_salary.desc()))

# COMMAND ----------

# MAGIC %md
# MAGIC ## 12. Filter the summary
# MAGIC First group, then filter on the new summary column.

# COMMAND ----------

# Only cities that have more than 3 employees
city_summary = df.groupBy("city").agg(F.count("name").alias("employees"))

display(city_summary.filter(city_summary.employees > 3))

# COMMAND ----------

# MAGIC %md
# MAGIC ## 13. All together
# MAGIC Read it top to bottom: leave out HR, group by city, summarise, then sort by total salary.

# COMMAND ----------

result = (
    df.filter(df.dept != "HR")
      .groupBy("city")
      .agg(
          F.count("name").alias("employees"),
          F.sum("salary").alias("total_salary"),
      )
      .orderBy(F.col("total_salary").desc())
)

display(result)

# COMMAND ----------

# MAGIC %md
# MAGIC ## 14. Window functions: why we need them
# MAGIC `groupBy` squeezes each group into **one row**, so the employee names are gone.
# MAGIC A window function also looks at the group, but **keeps every row** and adds the answer as a new column.

# COMMAND ----------

# groupBy: 3 rows, one per dept. We lost the employees.
display(df.groupBy("dept").agg(F.avg("salary").alias("dept_avg")))

# COMMAND ----------

from pyspark.sql.window import Window

# Window: still 10 rows. Each employee now sees their dept's average.
dept_window = Window.partitionBy("dept")

display(df.withColumn("dept_avg", F.avg("salary").over(dept_window)))

# COMMAND ----------

# MAGIC %md
# MAGIC - `Window.partitionBy("dept")` means: make one bucket per dept (like `groupBy`, but rows stay).
# MAGIC - `.over(dept_window)` means: calculate this inside each bucket.

# COMMAND ----------

# Compare each salary with the dept average
display(
    df.withColumn("dept_avg", F.round(F.avg("salary").over(dept_window), 0))
      .withColumn("diff_from_avg", F.col("salary") - F.col("dept_avg"))
)

# COMMAND ----------

# MAGIC %md
# MAGIC ## 15. Numbering rows inside each group
# MAGIC Add `orderBy` to the window when the order of rows matters.

# COMMAND ----------

# Inside each dept, highest salary first
dept_by_salary = Window.partitionBy("dept").orderBy(df.salary.desc())

display(df.withColumn("row_num", F.row_number().over(dept_by_salary)))

# COMMAND ----------

# MAGIC %md
# MAGIC ## 16. row_number vs rank vs dense_rank
# MAGIC Look at HR: Sita and Vijay have the same salary.
# MAGIC - `row_number`: 1, 2, 3 (always different numbers, even for a tie)
# MAGIC - `rank`: 1, 1, 3 (a tie shares the number, then a number is skipped)
# MAGIC - `dense_rank`: 1, 1, 2 (a tie shares the number, nothing is skipped)

# COMMAND ----------

display(
    df.withColumn("row_num", F.row_number().over(dept_by_salary))
      .withColumn("rank", F.rank().over(dept_by_salary))
      .withColumn("dense_rank", F.dense_rank().over(dept_by_salary))
)

# COMMAND ----------

# MAGIC %md
# MAGIC ## 17. The most common use: top N in each group

# COMMAND ----------

# The highest paid employee in each dept
ranked = df.withColumn("row_num", F.row_number().over(dept_by_salary))

display(ranked.filter(ranked.row_num == 1))

# COMMAND ----------

# The top 2 in each dept
display(ranked.filter(ranked.row_num <= 2))

# COMMAND ----------

# MAGIC %md
# MAGIC ## 18. Looking at the previous row, and a running total
# MAGIC - `lag` brings the value from the row before.
# MAGIC - `sum` over an ordered window adds up row by row.

# COMMAND ----------

# Inside each dept, lowest salary first
dept_low_to_high = Window.partitionBy("dept").orderBy(df.salary.asc(), df.name.asc())

display(
    df.withColumn("previous_salary", F.lag("salary").over(dept_low_to_high))
      .withColumn("running_total", F.sum("salary").over(dept_low_to_high))
)

# COMMAND ----------

# MAGIC %md
# MAGIC ## 19. Try it yourself
# MAGIC 1. Show Finance employees in Hyderabad or Bengaluru.
# MAGIC 2. Show the 2 lowest paid employees in IT.
# MAGIC 3. Find the highest salary in each city.
# MAGIC 4. Find the number of employees in each dept, sorted from most to fewest.
# MAGIC 5. Show every employee with the highest salary of their city next to them.
# MAGIC 6. Find the highest paid employee in each city.
