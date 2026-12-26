> **Platform:** PortSwigger Web Security Academy  
> **Module:** Cross-Site Scripting
> **Lab:** Stored XSS into HTML context with nothing encoded
> **Link:** https://portswigger.net/web-security/cross-site-scripting/stored/lab-html-context-nothing-encoded
> **Goal:** Invoke an alert by exploiting stored xss vulnerability in comments field.
---

## Methodology
1. Open a blog post and comment the following payload :
```
Hello
<script> alert("Hacked") </script>
```
![payload in comment box](images/1.png)
2. Post the comment and reload the page, it shows the alert popup.
![alert box](images/2.png)


