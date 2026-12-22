# Lab: SQL injection attack, querying the database type and version on Oracle
> **Platform:** PortSwigger Web Security Academy  
> **Module:** SQL Injection  
> **Lab:** SQL injection attack, querying the database type and version on Oracle
> **Lab Link:** https://portswigger.net/web-security/learning-paths/sql-injection/sql-injection-determining-the-number-of-columns-required/sql-injection/union-attacks/lab-determine-number-of-columns  
> **Goal:** Perform a SQL injection UNION attack that returns an additional row containing the version of the Oracle Database.


## Methodology
*  Find out the number of colomns being returned by DB. I found it via Order by and it came out to be 2 (as the db returned an error on ORDER BY 3)

![internal server error](images/1.png)

*  UNION it with Banner from v$version table because in oracle, this is where the db version information is stored.

![sql injection result](images/2.png)
