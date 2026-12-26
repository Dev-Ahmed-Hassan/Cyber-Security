> **Platform:** PortSwigger Web Security Academy  
> **Module:** Access Control
> **Lab:** Unprotected admin functionality
> **Link:** https://portswigger.net/web-security/access-control/lab-unprotected-admin-functionality
> **Goal:** Exploit a broken access control vulnerability, by accessing the unprotected admin panel and deleting the user carlos.
---

## Methodology
1. I tried accessing the admin page directly `/admin`, which returned `NOT FOUND`.
![/admin attempt](images/1.png)
2. I looked for any clues in `/robots.txt`, and it returned: 
```
User-agent: *
Disallow: /administrator-panel
```
![robots.txt](images/2.png)
3. I accessed `/administrator-panel` and it took me to a dashboard where i could delete the users.
![admin panel](images/3.png)
4. Delete the user Carlos and the lab is solved. 

