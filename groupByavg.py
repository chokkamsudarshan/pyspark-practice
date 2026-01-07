# Number of employees whose salary is greater than 100,000

# Number of employees whose experience is greater than 5 years

# Average salary of only senior employees (experience > 5)


df=df.sum(when(col("salary")>100000,1).otherwise(0)).alias("employees_above_100k")
df.display()