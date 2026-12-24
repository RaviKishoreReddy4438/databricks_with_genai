# Databricks notebook source
# MAGIC %md
# MAGIC # PySpark basics, class 4: string and date functions
# MAGIC Real data is messy: extra spaces, mixed capital letters, dates stored as text.
# MAGIC Today we learn the functions used most often to clean and use such data.
# MAGIC - **Part A:** string functions
# MAGIC - **Part B:** date functions
# MAGIC - **Part C:** one clean-up using both

# COMMAND ----------

import pyspark.sql.functions as F

# COMMAND ----------

# MAGIC %md
# MAGIC ## Our data
# MAGIC Look closely: names have extra spaces and mixed capitals, emails are in mixed case,
# MAGIC phone numbers have dashes, and both date columns are stored as **text**.
# MAGIC `join_date` is written year-month-day, `dob` is written day-month-year.

# COMMAND ----------

data = [
    {"emp_id": 1, "name": "  ravi kumar ",  "email": "Ravi.Kumar@GMAIL.com",   "phone": "98765-43210", "join_date": "2021-03-15", "dob": "15-08-1995"},
    {"emp_id": 2, "name": "SITA devi",      "email": "sita.devi@yahoo.com",    "phone": "91234-56789", "join_date": "2019-11-01", "dob": "02-01-1990"},
    {"emp_id": 3, "name": "Kiran Rao  ",    "email": "KIRAN.RAO@gmail.com",    "phone": "99887-76655", "join_date": "2023-07-24", "dob": "30-11-1998"},
    {"emp_id": 4, "name": "anjali SHARMA",  "email": "anjali.s@outlook.com",   "phone": "90000-12345", "join_date": "2020-01-31", "dob": "09-05-1993"},
    {"emp_id": 5, "name": " suresh babu",   "email": "Suresh.Babu@Yahoo.com",  "phone": "95555-44444", "join_date": "2024-12-02", "dob": "21-03-2000"},
    {"emp_id": 6, "name": "Meena Iyer",     "email": "meena.iyer@gmail.com",   "phone": "97777-88888", "join_date": "2022-06-10", "dob": "12-12-1996"},
]

df = spark.createDataFrame(data)
display(df)

# COMMAND ----------

df.printSchema()

# COMMAND ----------

# MAGIC %md
# MAGIC # Part A: String functions

# COMMAND ----------

# MAGIC %md
# MAGIC ## A1. Change the case: upper, lower, initcap
# MAGIC - `upper`: ALL CAPITALS
# MAGIC - `lower`: all small letters
# MAGIC - `initcap`: First Letter Of Each Word Capital

# COMMAND ----------

display(
    df.select(
        "name",
        F.upper("name").alias("upper_name"),
        F.lower("name").alias("lower_name"),
        F.initcap("name").alias("initcap_name"),
    )
)

# COMMAND ----------

# MAGIC %md
# MAGIC ## A2. Remove extra spaces: trim, ltrim, rtrim
# MAGIC - `trim`: removes spaces from both ends
# MAGIC - `ltrim`: left side only
# MAGIC - `rtrim`: right side only
# MAGIC
# MAGIC `length` counts the characters, so we can see the spaces disappear.

# COMMAND ----------

display(
    df.select(
        "name",
        F.length("name").alias("length_before"),
        F.trim("name").alias("trimmed"),
        F.length(F.trim("name")).alias("length_after"),
    )
)

# COMMAND ----------

# MAGIC %md
# MAGIC ## A3. Functions can be put one inside another
# MAGIC Read from the inside out: first trim, then initcap.
# MAGIC Here we replace the messy `name` column with the clean one.

# COMMAND ----------

df = df.withColumn("name", F.initcap(F.trim("name")))
display(df)

# COMMAND ----------

# MAGIC %md
# MAGIC ## A4. Join strings together: concat, concat_ws
# MAGIC - `concat` sticks values together exactly as given. Use `F.lit("...")` for fixed text.
# MAGIC - `concat_ws` does the same but puts a separator between every value ("ws" = with separator).
# MAGIC - `emp_id` is a number, so we turn it into text first with `.cast("string")`.

# COMMAND ----------

display(
    df.select(
        "emp_id",
        "name",
        F.concat(F.lit("EMP-"), F.col("emp_id").cast("string")).alias("emp_code"),
        F.concat_ws(" | ", "name", "email", "phone").alias("summary"),
    )
)

# COMMAND ----------

# MAGIC %md
# MAGIC ## A5. Take a part of a string: substring
# MAGIC `substring(column, start, how_many)`. Counting starts at **1**, not 0.

# COMMAND ----------

display(
    df.select(
        "phone",
        F.substring("phone", 1, 5).alias("first_5"),
        F.substring("join_date", 1, 4).alias("join_year_text"),
    )
)

# COMMAND ----------

# MAGIC %md
# MAGIC ## A6. Break a string into pieces: split
# MAGIC `split` cuts the text wherever it finds the given character and gives back a list.
# MAGIC Pick a piece with `[0]`, `[1]`... (here counting starts at 0, like a Python list).

# COMMAND ----------

display(
    df.select(
        "name",
        F.split("name", " ")[0].alias("first_name"),
        F.split("name", " ")[1].alias("last_name"),
        "email",
        F.split("email", "@")[1].alias("email_domain"),
    )
)

# COMMAND ----------

# MAGIC %md
# MAGIC ## A7. Find and replace: regexp_replace
# MAGIC `regexp_replace(column, what_to_find, replace_with)`

# COMMAND ----------

display(
    df.select(
        "phone",
        F.regexp_replace("phone", "-", "").alias("phone_clean"),
        F.regexp_replace("phone", "-", " ").alias("phone_with_space"),
    )
)

# COMMAND ----------

# MAGIC %md
# MAGIC ## A8. Fill to a fixed length: lpad
# MAGIC `lpad(column, total_length, fill_with)` adds characters on the left until the length is reached.
# MAGIC Useful for codes like 0001, 0002.

# COMMAND ----------

display(
    df.select(
        "emp_id",
        F.lpad(F.col("emp_id").cast("string"), 4, "0").alias("emp_id_4_digits"),
    )
)

# COMMAND ----------

# MAGIC %md
# MAGIC ## A9. Filter using text: contains, startswith, endswith, like
# MAGIC Emails are in mixed case, so we make them lower case first. Otherwise "GMAIL" and "gmail" do not match.

# COMMAND ----------

df = df.withColumn("email", F.lower("email"))

# Emails that end with gmail.com
display(df.filter(F.col("email").endswith("gmail.com")))

# COMMAND ----------

# Names that start with S
display(df.filter(F.col("name").startswith("S")))

# COMMAND ----------

# Emails that have "yahoo" anywhere
display(df.filter(F.col("email").contains("yahoo")))

# COMMAND ----------

# like works the same as in SQL: % means "anything"
display(df.filter(F.col("name").like("%Kumar%")))

# COMMAND ----------
