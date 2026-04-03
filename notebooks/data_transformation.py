# Databricks notebook source
dbutils.widgets.text("run_date","")
run_date = dbutils.widgets.get("run_date")
print(run_date)

# COMMAND ----------

spark.conf.set(
  "fs.azure.account.key.deprojectstorageakansha.dfs.core.windows.net",
  "********"
)

# COMMAND ----------

df = spark.read.format("csv") \
    .option("header", "true") \
    .load("abfss://bronze@deprojectstorageakansha.dfs.core.windows.net/titanic.csv")

df.show()

# COMMAND ----------

# MAGIC %md
# MAGIC ###Check Data

# COMMAND ----------

df.printSchema()
df.show(5)

# COMMAND ----------

df_clean = df.dropna()

# COMMAND ----------

df.display()

# COMMAND ----------

from pyspark.sql.functions import *

# COMMAND ----------

df_clean = df_clean.withColumnRenamed("Fare","fare_amount")

# COMMAND ----------

df_clean = df_clean.withColumn("fare_amount", col("fare_amount").cast("double"))

# COMMAND ----------

df_clean.write.mode("overwrite")\
    .parquet("abfss://silver@deprojectstorageakansha.dfs.core.windows.net/titanic_clean")

# COMMAND ----------

# MAGIC %md

# COMMAND ----------

# MAGIC %md
# MAGIC ###Gold Layer--Average Fare by Class

# COMMAND ----------

from pyspark.sql.functions import avg
df_gold = df_clean.groupBy('Pclass')\
    .agg(avg("fare_amount").alias("avg_fare"))
df_gold.display()

# COMMAND ----------

df_gold.write.mode("overwrite")\
    .parquet("abfss://gold@deprojectstorageakansha.dfs.core.windows.net/titanic_gold")

# COMMAND ----------

