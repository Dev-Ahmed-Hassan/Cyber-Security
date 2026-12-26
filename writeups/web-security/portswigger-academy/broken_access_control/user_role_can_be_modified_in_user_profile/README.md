> **Platform:** PortSwigger Web Security Academy  
> **Module:** Access Control
> **Lab:** User role can be modified in user profile
> **Link:** https://portswigger.net/web-security/access-control/lab-user-role-can-be-modified-in-user-profile
> **Goal:** Exploit a broken access control vulnerability, modifying the userrole.
---

## Methodology
1. Login using given creds `wiener:peter`.
![logged in screen](images/1.png)
2. Send a request to change email and observe the payload.
3. Add a roleid field in the payload and try to access the admin page.
![admin panel](images/2.png)
4. Delete the user Carlos.
