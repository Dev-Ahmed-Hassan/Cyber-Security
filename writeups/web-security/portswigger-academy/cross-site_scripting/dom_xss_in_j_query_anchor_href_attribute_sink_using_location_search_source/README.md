> **Platform:** PortSwigger Web Security Academy  
> **Module:** Cross-Site Scripting
> **Lab:** DOM XSS in jQuery anchor href attribute sink using location.search source
> **Link:** https://portswigger.net/web-security/cross-site-scripting/dom-based/lab-jquery-href-attribute-sink
> **Goal:** Invoke an alert by exploiting DOM XSS vulnerability in the jquery href attribute.
---

## Methodology
1. Open the submit feedback form and look at the fields.
![feedback form](images/1.png)
2. Open the page source and identify where the vulnerability can possibly be
```javascript
<script>
    $(function() {
        $('#backLink').attr("href", (new URLSearchParams(window.location.search)).get('returnPath'));
    });
</script>
```
It shows that the backlink is fed by the returnPath parameter in the URL. 
![source code view](images/2.png)
3. Change the returnPath parameter to following js scheme:
`?returnPath=javascript:alert(document.cookie)`
Then click the back button. It shows the alert solving the lab.
![alert showing on screen](images/3.png)


