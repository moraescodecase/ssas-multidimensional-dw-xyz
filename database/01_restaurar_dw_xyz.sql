use master
go
restore database DW_XYZ from disk = 'C:\Backup\DW_XYZ.bak' with recovery,stats=2,
move 'DW_XYZ' to 'C:\MSSQL_Dados\DW_XYZ.mdf',
move 'DW_XYZ_log' to 'C:\MSSQL_Dados\DW_XYZ_log.ldf'
