# Databricks notebook source
# MAGIC %md
# MAGIC # PySpark basics, class 3: window functions and joins
# MAGIC - **Part A, window functions:** calculate something for a group but keep every row.
# MAGIC - **Part B, joins:** bring two DataFrames together.

# COMMAND ----------

import pyspark.sql.functions as F
from pyspark.sql.window import Window

# COMMAND ----------

# MAGIC %md
# MAGIC # Part A: Window functions

# COMMAND ----------

# MAGIC %md
# MAGIC ## A0. Our data
# MAGIC The same employees as yesterday. Notice that Sita and Vijay in HR have the same salary; we will use that later.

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
# MAGIC ## A1. The problem with groupBy
# MAGIC Yesterday's `groupBy` gives one row per dept. The employee names are gone.
# MAGIC What if we want **every employee** and their dept's average next to them?

# COMMAND ----------

# 3 rows, one per dept
display(df.groupBy("dept").agg(F.avg("salary").alias("dept_avg")))

# COMMAND ----------

# MAGIC %md
# MAGIC ## A2. Our first window
# MAGIC - `Window.partitionBy("dept")`: make one bucket per dept, like `groupBy`, but the rows stay.
# MAGIC - `.over(dept_window)`: calculate this inside each bucket.

# COMMAND ----------

dept_window = Window.partitionBy("dept")

# Still 10 rows. Each employee now sees their dept's average.
display(df.withColumn("dept_avg", F.avg("salary").over(dept_window)))

# COMMAND ----------

# Any aggregation from yesterday works over a window
display(
    df.withColumn("dept_employees", F.count("name").over(dept_window))
      .withColumn("dept_total", F.sum("salary").over(dept_window))
      .withColumn("dept_highest", F.max("salary").over(dept_window))
)

# COMMAND ----------

# MAGIC %md
# MAGIC ## A3. Compare each row with its group
# MAGIC This is the real use: is this employee above or below their dept's average?

# COMMAND ----------

display(
    df.withColumn("dept_avg", F.round(F.avg("salary").over(dept_window), 0))
      .withColumn("diff_from_avg", F.col("salary") - F.col("dept_avg"))
)

# COMMAND ----------

# MAGIC %md
# MAGIC ## A4. Numbering rows inside each group
# MAGIC Add `orderBy` to the window when the order of rows matters.
# MAGIC `row_number` gives 1, 2, 3... and starts again at 1 for each dept.

# COMMAND ----------

# Inside each dept, highest salary first
dept_by_salary = Window.partitionBy("dept").orderBy(df.salary.desc())

display(df.withColumn("row_num", F.row_number().over(dept_by_salary)))

# COMMAND ----------

# MAGIC %md
# MAGIC ## A5. row_number vs rank vs dense_rank
# MAGIC Look at HR, where Sita and Vijay have the same salary:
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
# MAGIC ## A6. Top N in each group
# MAGIC The most common use of window functions: number the rows, then filter on the number.

# COMMAND ----------

ranked = df.withColumn("row_num", F.row_number().over(dept_by_salary))

# The highest paid employee in each dept
display(ranked.filter(ranked.row_num == 1))

# COMMAND ----------

# The top 2 in each dept
display(ranked.filter(ranked.row_num <= 2))

# COMMAND ----------

# MAGIC %md
# MAGIC ## A7. A window over the whole table
# MAGIC Leave out `partitionBy` to rank everyone together.
# MAGIC Spark may show a warning that all data moves to one place. That is fine for small data.

# COMMAND ----------

all_by_salary = Window.orderBy(df.salary.desc())

display(df.withColumn("company_rank", F.dense_rank().over(all_by_salary)))

# COMMAND ----------

# MAGIC %md
# MAGIC ## A8. Previous row, next row
# MAGIC - `lag` brings the value from the row before.
# MAGIC - `lead` brings the value from the row after.
# MAGIC - The first or last row in each dept shows null, because there is nothing before or after it.

# COMMAND ----------

# Inside each dept, lowest salary first
dept_low_to_high = Window.partitionBy("dept").orderBy(df.salary.asc(), df.name.asc())

display(
    df.withColumn("previous_salary", F.lag("salary").over(dept_low_to_high))
      .withColumn("next_salary", F.lead("salary").over(dept_low_to_high))
)

# COMMAND ----------

# How much more does each person earn than the person just below them?
display(
    df.withColumn("previous_salary", F.lag("salary").over(dept_low_to_high))
      .withColumn("gap", F.col("salary") - F.col("previous_salary"))
)

# COMMAND ----------

# MAGIC %md
# MAGIC ## A9. Running total
# MAGIC `sum` over an ordered window adds up row by row.

# COMMAND ----------

display(df.withColumn("running_total", F.sum("salary").over(dept_low_to_high)))

# COMMAND ----------

# MAGIC %md
# MAGIC # Part B: Joins

# COMMAND ----------

# MAGIC %md
# MAGIC ## B0. Two DataFrames
# MAGIC In real projects data lives in separate tables. Employees are in one, department details in another.
# MAGIC The common column `dept_id` connects them.
# MAGIC
# MAGIC Two things are planted on purpose:
# MAGIC - Naveen has `dept_id` 50, which does **not** exist in departments.
# MAGIC - Marketing (`dept_id` 40) has **no** employees.

# COMMAND ----------

emp_data = [
    {"emp_id": 1, "name": "Ravi",   "dept_id": 10, "salary": 60000},
    {"emp_id": 2, "name": "Sita",   "dept_id": 20, "salary": 45000},
    {"emp_id": 3, "name": "Kiran",  "dept_id": 10, "salary": 75000},
    {"emp_id": 4, "name": "Anjali", "dept_id": 30, "salary": 55000},
    {"emp_id": 5, "name": "Suresh", "dept_id": 20, "salary": 40000},
    {"emp_id": 6, "name": "Meena",  "dept_id": 10, "salary": 82000},
    {"emp_id": 7, "name": "Arjun",  "dept_id": 30, "salary": 68000},
    {"emp_id": 8, "name": "Vijay",  "dept_id": 20, "salary": 45000},
    {"emp_id": 9, "name": "Naveen", "dept_id": 50, "salary": 58000},
]

dept_data = [
    {"dept_id": 10, "dept_name": "IT",        "dept_head": "Prasad"},
    {"dept_id": 20, "dept_name": "HR",        "dept_head": "Latha"},
    {"dept_id": 30, "dept_name": "Finance",   "dept_head": "Rao"},
    {"dept_id": 40, "dept_name": "Marketing", "dept_head": "Uma"},
]

emp = spark.createDataFrame(emp_data)
dept = spark.createDataFrame(dept_data)

# COMMAND ----------

display(emp)

# COMMAND ----------

display(dept)

# COMMAND ----------

# MAGIC %md
# MAGIC ## B1. Inner join: only the matches
# MAGIC `left.join(right, on=common column, how=type of join)`
# MAGIC
# MAGIC Inner keeps a row only when the `dept_id` is found on **both** sides.
# MAGIC Result: 8 rows. Naveen is missing, and so is Marketing.

# COMMAND ----------

display(emp.join(dept, on="dept_id", how="inner"))

# COMMAND ----------

# MAGIC %md
# MAGIC ## B2. Left join: everything from the left
# MAGIC Keeps **all employees**. Where there is no matching dept, the dept columns are null.
# MAGIC Result: 9 rows. Naveen is back, with null dept_name and dept_head.

# COMMAND ----------

display(emp.join(dept, on="dept_id", how="left"))

# COMMAND ----------

# MAGIC %md
# MAGIC ## B3. Right join: everything from the right
# MAGIC Keeps **all departments**. Where a dept has no employees, the employee columns are null.
# MAGIC Result: 9 rows. Marketing appears with nulls, Naveen is gone.

# COMMAND ----------

display(emp.join(dept, on="dept_id", how="right"))

# COMMAND ----------

# MAGIC %md
# MAGIC ## B4. Full join: everything from both sides
# MAGIC Nobody is left out. Result: 10 rows, with both Naveen and Marketing.

# COMMAND ----------

display(emp.join(dept, on="dept_id", how="full"))

# COMMAND ----------

# MAGIC %md
# MAGIC ## B5. Anti join: who has no match?
# MAGIC `left_anti` keeps the left rows that did **not** find a match. Very useful for finding bad or missing data.

# COMMAND ----------

# Employees whose dept does not exist
display(emp.join(dept, on="dept_id", how="left_anti"))

# COMMAND ----------

# Departments that have no employees
display(dept.join(emp, on="dept_id", how="left_anti"))

# COMMAND ----------

# MAGIC %md
# MAGIC ## B6. Counting rows is a quick way to compare joins

# COMMAND ----------

print("inner:", emp.join(dept, "dept_id", "inner").count())
print("left: ", emp.join(dept, "dept_id", "left").count())
print("right:", emp.join(dept, "dept_id", "right").count())
print("full: ", emp.join(dept, "dept_id", "full").count())

# COMMAND ----------

# MAGIC %md
# MAGIC ## B7. When the column names are different
# MAGIC Often the two tables do not use the same name. Then we write the matching rule ourselves.

# COMMAND ----------

# Pretend the departments table calls its column "id"
dept2 = dept.withColumnRenamed("dept_id", "id")
display(dept2)

# COMMAND ----------

joined = emp.join(dept2, emp.dept_id == dept2.id, "inner")
display(joined)

# COMMAND ----------

# Both dept_id and id are in the result now. Drop the one we do not need.
display(joined.drop("id"))

# COMMAND ----------

# MAGIC %md
# MAGIC ## B8. Join, then carry on as usual
# MAGIC A join gives back a normal DataFrame, so select, filter, groupBy and orderBy all work on it.

# COMMAND ----------

emp_dept = emp.join(dept, on="dept_id", how="inner")

# Pick columns and filter
display(
    emp_dept.filter(emp_dept.dept_name == "IT")
            .select("name", "dept_name", "dept_head", "salary")
)

# COMMAND ----------

# Total and average salary per department name
display(
    emp_dept.groupBy("dept_name").agg(
        F.count("name").alias("employees"),
        F.sum("salary").alias("total_salary"),
        F.round(F.avg("salary"), 0).alias("avg_salary"),
    )
)

# COMMAND ----------

# MAGIC %md
# MAGIC ## B9. Every department with its head count, including empty ones
# MAGIC Start from departments and left join employees, so Marketing is kept and shows 0.

# COMMAND ----------

display(
    dept.join(emp, on="dept_id", how="left")
        .groupBy("dept_name")
        .agg(F.count("emp_id").alias("employees"))
        .orderBy(F.col("employees").desc())
)

# COMMAND ----------

# MAGIC %md
# MAGIC # Part C: Both together
# MAGIC Join first to get the department name, then use a window to find the highest paid employee in each department.

# COMMAND ----------

by_dept_salary = Window.partitionBy("dept_name").orderBy(F.col("salary").desc())

result = (
    emp.join(dept, on="dept_id", how="inner")
       .withColumn("row_num", F.row_number().over(by_dept_salary))
       .filter(F.col("row_num") == 1)
       .select("dept_name", "dept_head", "name", "salary")
)

display(result)

# COMMAND ----------

# MAGIC %md
# MAGIC ## Try it yourself
# MAGIC **Windows (use `df`)**
# MAGIC 1. Show every employee with the highest salary of their city next to them.
# MAGIC 2. Find the highest paid employee in each city.
# MAGIC 3. Rank all employees inside their city by salary, lowest first.
# MAGIC
# MAGIC **Joins (use `emp` and `dept`)**
# MAGIC 4. Show each employee's name with their dept head's name. Leave out employees with no dept.
# MAGIC 5. Show all employees, and write the dept name where it is known.
# MAGIC 6. Find the highest salary in each department name.
# MAGIC
# MAGIC **Both**
# MAGIC 7. Show each employee with their department name and the average salary of that department.
