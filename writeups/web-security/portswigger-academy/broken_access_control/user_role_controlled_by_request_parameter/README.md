> **Platform:** PortSwigger Web Security Academy  
> **Module:** Access Control
> **Lab:** User role controlled by request parameter
> **Link:** https://portswigger.net/web-security/access-control/lab-user-role-controlled-by-request-parameter
> **Goal:** Exploit a broken access control vulnerability, by changing a request parameter and delete carlos.
---

## Methodology
1. Try to access the admin page directly, it'll lead to unauthorized.
2. Login to your account using `wiener:peter` credentials given. Notice that it sets two cookies upon successful login. One is `Admin:false` and the other is `Session:...`. It hints that the application uses this cookie to determine if the user is an admin or not. 
![request and response of login](images/1.png)
3. Change the cookie's value from false to true in browser's dev tools and access the `/admin` page. 
![admin page acces with changed cookie](images/2.png)
4. Delete the user carlos.
