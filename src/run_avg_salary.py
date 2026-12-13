import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from pyspark.sql import SparkSession
from employee_salary import average_salary

catalog, csv_path = sys.argv[1], sys.argv[2]
spark = SparkSession.builder.getOrCreate()

df = spark.read.csv(f"file:{csv_path}", header=True, inferSchema=True)
df.write.mode("overwrite").saveAsTable(f"{catalog}.hr.employees")

salaries = [r["salary"] for r in spark.table(f"{catalog}.hr.employees").collect()]
print(f"{catalog}: average salary = {average_salary(salaries):.2f}")