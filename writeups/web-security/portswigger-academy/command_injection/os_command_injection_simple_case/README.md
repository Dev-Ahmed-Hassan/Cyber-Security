> **Platform:** PortSwigger Web Security Academy  
> **Module:** Command Injection
> **Lab:** OS command injection, simple case
> **Link:** https://portswigger.net/web-security/os-command-injection/lab-simple
> **Goal:** Exploit OS command injection case by changing the parameter.
---

## Methodology
1. Open the product page for some product and clik on view stock.
2. Open that request in burpsuite and try the following payload. `productId=1%26whoami%26%23&storeId=1` 
url encoded &whoami& runs as an os command and # truncates the rest of the part.

![request and response for the exploit](images/1.png)
