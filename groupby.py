# Total number of employees

# Total salary paid

# Number of employees whose salary is greater than 100,000

# Average salary of only female employees


from pyspark.sql import functions as F
def employee_statistics(df):
    result = df.agg(
        F.count("*").alias("total_employees"),
        F.sum("salary").alias("total_salary_paid"),
        F.sum(F.when(F.col("salary") > 100000, 1).otherwise(0)).alias("employees_above_100k"),
        F.avg(F.when(F.col("gender") == "Female", F.col("salary"))).alias("average_female_salary")
    )
    return result

# def employee_statistics(df):
#     result = df.agg(
#         F.count("*").alias("total_employees"),
#         F.sum("salary").alias("total_salary_paid"),
#         F.sum(F.when(F.col("salary") > 100000, 1).otherwise(0)).alias("employees_above_100k"),
#         F.avg(F.when(F.col("gender") == "Female", F.col("salary"))).alias("average_female_salary")
#     )
#     return result

# df= df.groupBy("dept").count(*).alias("total_employees")
# df=df.groupBy("dept").sum("salary").alias("total_salary_paid")
# df=df.groupBy("dept").sum(when(col("ssalaery")>100000,1).otherwise(0)).alias("employees_above_100k")
# df=df.groupBy("dept").avg(when(col("gender")=="           Female",col("salary"))).alias("average_female_salary")      
