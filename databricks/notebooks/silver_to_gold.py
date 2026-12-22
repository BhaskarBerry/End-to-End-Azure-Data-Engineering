# Databricks notebook source
# MAGIC %md
# MAGIC ## Doing transformation for all tables (Changing column names)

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

base_silver = "abfss://silver@projectmigrationend.dfs.core.windows.net"
dbutils.fs.ls(f"{base_silver}/SalesLT/")

# COMMAND ----------

table_name = []

for i in dbutils.fs.ls(f"{base_silver}/SalesLT/"):
  print(i.name)
  table_name.append(i.name.split('/')[0])

# COMMAND ----------

table_name

# COMMAND ----------

gold_base = "abfss://gold@projectmigrationend.dfs.core.windows.net"
dbutils.fs.ls(f"{gold_base}/")

# COMMAND ----------

for name in table_name:
  path = f"{base_silver}/SalesLT/" + name
  print(path)
  df = spark.read.format('delta').load(path)

  # Get the list of column names
  column_names = df.columns

  for old_col_name in column_names:
      # Convert column name from ColumnName to Column_Name format
      new_col_name = "".join(["_" + char if char.isupper() and not old_col_name[i - 1].isupper() else char for i, char in enumerate(old_col_name)]).lstrip("_")
      
      # Change the column name using withColumnRenamed and regexp_replace
      df = df.withColumnRenamed(old_col_name, new_col_name)

  output_path = f"{gold_base}/SalesLT/" +name +'/'
  df.write.format('delta').mode("overwrite").save(output_path)

# COMMAND ----------

display(df)

# COMMAND ----------


