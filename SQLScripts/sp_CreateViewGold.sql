use MigrationDB
GO

Create or Alter Proc CreateViewGold @ViewName NVARCHAR(100)
AS
Begin 
 Declare @Stmt Varchar(Max)

    set  @Stmt = N'CREATE or ALTER VIEW ' + @ViewName + ' AS 
    select * 
    from 
       OPENROWSET(
        BULK ''https://projectmigrationend.dfs.core.windows.net/gold/SalesLT/'+ @ViewName + '/'',
        FORMAT = ''DELTA''
    ) AS [result]
    '
EXEC(@Stmt)

END
GO
