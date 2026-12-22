# Databricks notebook source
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

display(dbutils.fs.ls("abfss://bronze@projectmigrationend.dfs.core.windows.net/SalesLT"))


# COMMAND ----------

base = "abfss://bronze@projectmigrationend.dfs.core.windows.net"
df = spark.read.parquet(f"{base}/SalesLT/Address/Address.parquet")

# COMMAND ----------

display(df.limit(10))