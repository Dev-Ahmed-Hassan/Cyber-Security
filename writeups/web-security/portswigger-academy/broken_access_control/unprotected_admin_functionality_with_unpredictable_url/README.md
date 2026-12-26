> **Platform:** PortSwigger Web Security Academy  
> **Module:** Access Control
> **Lab:** Unprotected admin functionality with unpredictable URL
> **Link:** https://portswigger.net/web-security/access-control/lab-unprotected-admin-functionality-with-unpredictable-url
> **Goal:** Exploit a broken access control vulnerability, by accessing the unprotected admin panel via leaked url in source files.
---

## Methodology
1. Trying the ususal `/admin` url paths returned `NOT FOUND`. robots.txt was also not found.
![admin path attempt](images/1.png)
2. Inspecting the page source revealed the admin url to be `/admin-xodxm9`. 
![admin url reveal via page source](images/2.png)
3. URL lead to an admin panel with user delete functionality.
![admin panel](images/3.png)
4. Deleting user Carlos solves the lab.
