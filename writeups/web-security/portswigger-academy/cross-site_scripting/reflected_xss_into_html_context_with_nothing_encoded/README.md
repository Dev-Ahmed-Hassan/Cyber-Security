> **Platform:** PortSwigger Web Security Academy  
> **Module:** Cross-Site Scripting
> **Lab:** Reflected XSS into HTML context with nothing encoded
> **Link:** https://portswigger.net/web-security/cross-site-scripting/reflected/lab-html-context-nothing-encoded
> **Goal:** Invoke an alert by exploiting reflected XSS vulnerability in the search field.
---

## Methodology
1. Make a normal search for something.
![normal search](images/1.png)
2. Use the following payload in the search bar : `<script> alert("Hacked!") </script>` to test for Reflected XSS.
![reflected xss payload](images/3.png)
3. The site shows an alert with `Hacked`. The lab is solved. 
![alert message](images/2.png)
