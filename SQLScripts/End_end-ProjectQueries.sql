select s.name As SchemaName,
t.name as TableName
from sys.tables t
Inner join sys.schemas s
on t.schema_id = s.schema_id
where s.name = 'SalesLT'
order by t.name;
-------------------------------------
SELECT TOP (100) [AddressID] ,[AddressLine1]
      ,[AddressLine2],[City],[StateProvince],[CountryRegion]
      ,[PostalCode],[rowguid],[ModifiedDate]
  FROM [AdventureWorksLT2022].[SalesLT].[Address]

select * from [SalesLT].[Product];
