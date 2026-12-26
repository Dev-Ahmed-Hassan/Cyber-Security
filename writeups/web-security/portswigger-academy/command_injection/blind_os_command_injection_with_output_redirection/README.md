> **Platform:** PortSwigger Web Security Academy  
> **Module:** Command Injection
> **Lab:** Blind OS command injection with output redirection
> **Link:** https://portswigger.net/web-security/os-command-injection/lab-blind-output-redirection
> **Goal:** Confirm the command injection vulnerability with output redirection.
---

## Methodology
1. Capture the submit form request and an image fetching request in the repeater.
2. Since the writable directory is `/var/www/images/` use the following url encoding payload.
```
%26whoami>/var/www/images/file.txt%26%23
```
> %23(#) is there to comment out the rest of the shell line.
3. Try this payload on every field. Trying on email gives a `500 Could not save` error, indicating that the OS command executed and it is the mail that is failing afterwards.
![mail field injection](images/1.png)
4. Fetch the saved record from `/var/www/images/` directory using :
```
GET /image?filename=file.txt HTTP/2
```
![file contents fetching](images/2.png)
