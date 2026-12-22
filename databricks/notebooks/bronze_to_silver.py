# Databricks notebook source
# /// script
# [tool.databricks.environment]
# environment_version = "6"
# ///
# MAGIC %md
# MAGIC ## Doing transformation for all tables

# COMMAND ----------

# MAGIC %md
# MAGIC Common code 
# MAGIC

# COMMAND ----------
#Need to replace with actual values
#client_id = "Dummy"
#client_secret = "Dummy"
#tenant_id = "Dummy"

spark.conf.set("fs.azure.account.auth.type.projectmigrationend.dfs.core.windows.net", "OAuth")
spark.conf.set("fs.azure.account.oauth.provider.type.projectmigrationend.dfs.core.windows.net", "org.apache.hadoop.fs.azurebfs.oauth2.ClientCredsTokenProvider")
spark.conf.set("fs.azure.account.oauth2.client.id.projectmigrationend.dfs.core.windows.net",client_id)
spark.conf.set("fs.azure.account.oauth2.client.secret.projectmigrationend.dfs.core.windows.net", client_secret)
spark.conf.set("fs.azure.account.oauth2.client.endpoint.projectmigrationend.dfs.core.windows.net", f"https://login.microsoftonline.com/{tenant_id}/oauth2/token")

# COMMAND ----------

base = "abfss://bronze@projectmigrationend.dfs.core.windows.net"
dbutils.fs.ls(f"{base}/SalesLT/")

# COMMAND ----------

silver_base = "abfss://silver@projectmigrationend.dfs.core.windows.net"
dbutils.fs.ls(f"{silver_base}/")

# COMMAND ----------

table_name = []

for i in dbutils.fs.ls(f"{base}/SalesLT/"):
  print(i.name)
  table_name.append(i.name.split('/')[0])

# COMMAND ----------

table_name

# COMMAND ----------

from pyspark.sql.functions import from_utc_timestamp, date_format
from pyspark.sql.types import TimestampType

for i in table_name:
  path = f"{base}/SalesLT/" + i + '/' + i + '.parquet'
  df = spark.read.format('parquet').load(path)
  column = df.columns

  for col in column:
    if "Date" in col or "date" in col:
      df = df.withColumn(col, date_format(from_utc_timestamp(df[col].cast(TimestampType()), "UTC"), "yyyy-MM-dd"))

  output_path = f"{silver_base}//SalesLT/"+i +'/'
  df.write.format('delta').mode("overwrite").save(output_path)

# COMMAND ----------


