* **Phase 1: Breaking & Fixing the Query (Detection)**
  * *Logical Conditions* (`' OR 1=1`, `' AND 1=2`) to test if input changes the application's behavior.
  * *Comment Out Syntax* (`-- `, `#`, `/* */`) to clean up the rest of the developer's original query so it doesn't crash.
* **Phase 2: Mapping the Structure (Enumeration)**
  * *Order / Sort* (`ORDER BY 1`, `ORDER BY 2`) to count how many columns the original query expects.
  * *Simple Select & Concatenation* (`UNION SELECT`, `||`, `+`, `CONCAT()`) to combine your injected results into the visible page output.
  * *Information Schema Syntax* (table names like `information_schema.tables`) to find where sensitive data lives.
* **Phase 3: Extracting Data Blindly (When nothing prints to the screen)**
  * *Database Information & Substring* (`SUBSTRING()`, `SUBSTR()`, `MID()`) to guess data one letter at a time.
  * *Conditional Logic* (`CASE WHEN ... THEN ...`, `IF()`) to ask the database true/false questions.
  * *Time Delays* (`SLEEP()`, `pg_sleep()`, `WAITFOR DELAY`) to force a slow response when the page looks identical on true vs. false.
  * *Out-of-Band (OOB)* (DNS/HTTP requests) when time delays are blocked or too slow.
* **Phase 4: Bypassing Filters (Evasion)**
  * *JSON / XML Encoding* (Unicode escapes `\u0027`, HTML entities `&#x27;`) for when a Web Application Firewall (WAF) blocks standard quotes or spaces, but the backend parser decodes them before running the query.

* **Supabase Trick**
  * *Default Tables in information_schema* `('pg_catalog', 'information_schema', 'auth', 'storage', 'extensions', 'graphql', 'graphql_public', 'realtime', 'vault')`

```sql
SELECT table_schema, table_name, column_name,
       query_to_xml(format(
           'SELECT %I::text AS hit FROM %I.%I WHERE %I::text LIKE ''FLAG{%%''',
           column_name, table_schema, table_name, column_name
       ), false, false, '') AS result
FROM information_schema.columns
WHERE table_schema NOT IN ('pg_catalog', 'information_schema', 'auth', 'storage', 'extensions', 'graphql', 'graphql_public', 'realtime', 'vault')
  AND data_type IN ('text', 'character varying');
```

The above query is the syntax to find a pattern in all the useful tables in one command



