> **Platform:** PortSwigger Web Security Academy  
> **Module:** Cross-Site Scripting
> **Lab:** DOM XSS in innerHTML sink using source location.search
> **Link:** https://portswigger.net/web-security/cross-site-scripting/dom-based/lab-innerhtml-sink
> **Goal:** Invoke an alert by exploiting DOM XSS vulnerability in the search field.
---

## Methodology
1. Type something in the search bar and open page source to identify where the input text will go. The source shows that the query is directly placed into the innerHTML.
![script in source showing query path](images/1.png)

2. Add the payload `<img src=x onerror=alert("Hacked")>` and search.
![payload entered](images/2.png)

3. Screen shows a popup alert message and the lab is solved. 
![alert showing](images/3.png)

