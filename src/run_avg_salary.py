import sys

from pyspark.sql import SparkSession
from pyspark.sql.types import DoubleType, LongType, StringType, StructField, StructType

from employee_salary import average_salary

catalog, csv_path = sys.argv[1], sys.argv[2]
spark = SparkSession.builder.getOrCreate()

schema = StructType([
    StructField("employee_id", LongType()),
    StructField("department", StringType()),
    StructField("salary", DoubleType()),
])

df = spark.read.csv(csv_path, header=True, schema=schema)
(
    df.write.mode("overwrite")
    .option("overwriteSchema", "true")
    .saveAsTable(f"{catalog}.hr.employees")
)

salaries = [r["salary"] for r in spark.table(f"{catalog}.hr.employees").collect()]
print(f"{catalog}: average salary = {average_salary(salaries):.2f}")