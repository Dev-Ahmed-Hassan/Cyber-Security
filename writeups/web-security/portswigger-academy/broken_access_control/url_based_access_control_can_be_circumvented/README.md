> **Platform:** PortSwigger Web Security Academy  
> **Module:** Access Control
> **Lab:** URL-based access control can be circumvented
> **Link:** https://portswigger.net/web-security/access-control/lab-url-based-access-control-can-be-circumvented
> **Goal:** Exploit a broken access control vulnerability by circumventing the url path.
---

## Methodology
1. Try accessing the admin page directly `/admin`. It reveals that the firewall has blocked access to the page.
![admin page blocked](images/1.png)
2. Use the `X-Original-URL: /admin` header and request to access `/`. The request goes through.
![admin page loads](images/2.png)
3. Find the delete URLs for users in admin page's HTML.
![delete urls](images/3.png)
4. Make a Delete request to user carlos.
```
POST /?username=carlos HTTP/2
Host: 0ad2004e041855fe85bcf49d00480017.web-security-academy.net
X-Original-Url: /admin/delete
```
![delete carlos](images/4.png)
