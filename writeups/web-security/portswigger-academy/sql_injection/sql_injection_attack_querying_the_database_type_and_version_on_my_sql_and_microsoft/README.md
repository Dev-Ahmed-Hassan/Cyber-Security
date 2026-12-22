# SQL injection attack, querying the database type and version on MySQL and Microsoft

> **Platform:** PortSwigger Web Security Academy  
> **Module:** SQL Injection  
> **Lab:** SQL injection attack, querying the database type and version on MySQL and Microsoft
> **Lab Link:** https://portswigger.net/web-security/sql-injection/examining-the-database/lab-querying-database-version-mysql-microsoft
> **Goal:** Perform a SQL injection UNION attack that returns an additional row containing the database version information of a MySQL DB.


## Methodology
* Find out the number of columns returned by the DB using ORDER By clause. 
> MySQL requires an empty space right after -- so use a parameter terminiator in the url `#` at the end.

![Internal Server Error caused by order by](images/1.png)

* Inject the following payload to add the version information using a UNION attack

```sql
category = 'Gifts' UNION SELECT NULL, @@version -- #
```

![db information](images/2.png)
