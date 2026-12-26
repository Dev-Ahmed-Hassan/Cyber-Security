> **Platform:** PortSwigger Web Security Academy  
> **Module:** Cross-Site Scripting
> **Lab:** DOM XSS in document.write sink using source location.search
> **Link:** https://portswigger.net/web-security/cross-site-scripting/dom-based/lab-document-write-sink
> **Goal:** Invoke an alert by exploiting DOM XSS vulnerability in the search field.
---

## Methodology
1. Search a normal reflected xss payload `<script>alert("Hacked")</script>`. It prints as it is on screen hinting that the query is generated with strings
![reflected payload](images/1.png)
2. Open page source to see where the input lands. It shows that the input is inside document.write string in the <script> block.
![page source](images/2.png)
3. Use a string breakout quote and an DOM element to trigger alert.
```
"><img src=x onerror=alert("Hacked")
```
![alert payload](images/3.png)
