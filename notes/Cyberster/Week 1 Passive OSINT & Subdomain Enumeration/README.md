# Passive and Active Recon
The difference lies in whether the request ever reaches the server. 
In passive recon, we are only using external historical records instead of actively reaching the server.

> CT02 (log entry, 14 Nov) shows archive.example.test was named. Not verified as live as of 18 Dec.

A practical red team recon pipe line is

Check Scope -> Compare Records (Recon) -> Record supported claims and uncertain claims (after asking the owner for calrification) with source and timestamp.

# Subdomain Enumeration
Subdomain enumeration is a technique to find out subdomains of the target domain. In passive recon, we don't send requests to the server directly, but instead query third party sources for publically seen sub-domains.

* Pick a target domain.
* Query passive sources like Certificate Transparency logs, DNS datasets, and archives record every certificate a CA has issued and many hostnames seen in public data using different tools.
* Deduplicate and record the results along with their timestamp and source.

> The subdomain discovery at this stage doesn't confirm that it is currently live on the domain as well!

## Tools Breakdown
Following are some tools along with what they do, that can help in enumeration.

### Subfinder
A passive subdomain discovery tool that queries many third-party sources, certificate logs, DNS datasets, search engines and APIs.

> It can use API keys for richer sources, filter sources and output structured data.

```bash
subfinder -d <domain> [flags]
subfinder -dL <file_with_domains.txt> [flags]
```

* `d` for a single domain
* `dL` for a file with one domain per line

### Amass (OWASP Amass v5.1.x)

Attack surface mapping and relationship-building tool. Passive is the default
in v5; `-active` enables zone transfers and certificate grabs and sends traffic
to the target.

>`-passive` is deprecated in v5 (it is already the default), and
`-src`, `-json` and `-o` are not valid for `enum` in this version.

#### Subcommands (v5)
* `enum`: run enumeration (passive by default)
* `engine`: start the collection engine that `enum` depends on
* `subs`: read and display stored results (`-names`, `-show`, `-summary`)
* `viz`: generate a graph visualization from stored data
* `track`: identify newly discovered assets between runs
* `assoc`: query the graph along relationship paths

#### Passive enumeration
Start the engine in a separate terminal first, then:
```bash
    amass engine
    amass enum -d <domain> -dir <project_dir> -nocolor -v
```
Read results:
```bash
    amass subs -names -d <domain> -dir <project_dir> -nocolor
    amass subs -show -d <domain> -dir <project_dir> -nocolor
```
Save output to a file with `-o` on `subs` (not `enum`), or redirect stdout.

#### Intelligence gathering (verify flags first)
* Intel / ASN / WHOIS expansion: check with `amass intel -h` on the installed version.

### AssetFinder
A simple passive enumeration tool that looks into its own public records for subdomains. It doesn't take any API keys nor does it return any source or timestamps.

> It only returns the candidate names!

```bash
assetfinder [--subs-only] <domain>
```
### DNS Dumpster
A web tool for finding subdomains through its own database. It builds the database by publics DNS records and its own scans and indexes them by domains.

It can:

* Give candidate subdomains.
* Group by infrastructure.
* Maps the IP with which the subdomain was recorded.

### CRT.sh
A websearch for Certificate Transparancy Logs. Every publically trusted TLS certifiacte has to be logged in these public logs, so a name that appears on a certificate shows up here, even if the site was later taken down. 

* Seachers the CT logs for certifiactes that name the target domain or its subdomains.
* Shows each certificate's logged names, issuer and validity dates.

> The certificate dates are more accurate than DNSDumpster's snapshots.

### Wayback Machine
A digital archive run by the Internet Archive that has been crawling the internet since 1996 and stores snapshots of webpages, so that we can view how a site looked on a given date. 

* Archived copies of pages.
* URLs it has crawled, even if they have been removed or moved.
* Old links, often revealing paths, filenames and hostnames that are currently not live.

> It is also passive, and its results are to be taken as historical records!

```bash
curl -s "http://web.archive.org/cdx/search/cdx?url=*.target.com&output=text&fl=original&collapse=urlkey" | sed -E 's#^https?://##' | cut -d/ -f1 | sort -u > names_wayback.txt
wc -l names_wayback.txt
```


# Infrastructure and Techonology Profiling
Map what the target runs — CMS, web server, frameworks, DNS records and IP ranges — so later exploits are aimed at a known stack instead of guesswork. Fingerprints come from banners, headers, JS packages and DNS/WHOIS metadata.

## Tools for Tech Profiling
### WhatWeb
A CLI tool that `actively` sends requests to the target domains and identifies teh technologies behind a webpage. It sends HTTP requests to the target and matches the responses against a large library of signatures. 

* Sends HTTP request (fetches pages, extra paths)
* Reads response (headers, cookies)
* Matches Signatures (uses plugins)
* Reports the findings

```bash
whatweb [options] <target> [<target> ...]

#Targets can be a URL, a hostname, an IP, or a file of targets, one per line.

# -a is the aggression level
# 1 -> stealthy
# 2 -> moderate
# 3 -> aggressive
# 4 -> heavy
```

### Wappalyzer
An active tool that identifies teh technologies a website is built with.

It identifies:
1. Web server and hosting platform
2. CMS (Content Management Service)
3. Frameworks and programming languages
4. JS libraries (jQuery)
5. Analytics, CDNs and tag managers

* Loades the page (newer versions use headless browsers so js generated content is visible too)
* Collects signals (Headers, Cookies, HTML, scripts, meta tags and file paths)
* Matches a fingerprint database
* Reports with confidence

> Wappalyzer is decrepted but webanalyzer is an active port to wappalyzer

```bash
webanalyze -update # updates the tecnhologies.json (fingerprinting file to curr dir)


webanalyze -host <host> -crawl <INT>

# crawl defines how many redirect links to follow
```

### Google Dorking
Google dorking is a way to use search filters to find specific files that are not otherwise easily visible in google search.

|H U N T I N G F O R |  D O R K|
|phpinfo() pages |site:target.com inurl:phpinfo.php OR intitle:"phpinfo()"|
|.env config leaks | site:target.com filetype:env "DB_PASSWORD" |
|robots.txt (also fetch directly) | site:target.com inurl:robots.txt · curl https:&/target.com/robots.txt |
|Backup files |  site:target.com filetype:bak OR filetype:zip OR filetype:sql |
|Open directory listings | site:target.com intitle:"index of" |
|Exposed config dumps | site:target.com filetype:conf "password" -github.com |


### WHOIS
WHOIS is a registration lookup. It asks a registry who holds a domain, an IP block or an ASN, and wha tcontract and date records they filed. It is passive from target's side.

For a Domain it returns:
* Registrar, the company that sold the name
* Creation, expiry and last-updated dates.
* Nameservers
* Registrant and admin contacts (often redacted)
* Status codes

For an IP :
* Network Block
* Organization holding that block
* ASN and allocaiton dates


```bash
whois <target.com> #domain
whois <1.1.1.1>    #IP
whois AS11111      #ASN
```

### nslookup
It asks a DNS server for a record, it is low-impact but still sends a request to the resolver. 

```bash
nslookup <name>
nslookup -type=MX <domain>
nslookup -type=NS <domain>
nslookup -type=TXT <domain>
nslookup <name> <server>
```

### dig
dig is the DNS lookup tool from the BIND suite, like nslookup, but it shows more detail: the full response sections, TTLs, flags, and the server that answered

```bash
dig [@server] [name] [type] [options]
```

## Github Dorking and Credidential Leaks
Developers leak keys, passwords and internal endpoints into public repos — and deleting a secret in a new commit does not
remove it from git history. Human error is the cheapest entry point; commit archaeology is how you find it.


### Tools for Github Dorking
#### GitHacker
If a target exposes .git/ over HTTP, GitHacker downloads and rebuilds the full repository locally — source, branches,
stashes and complete commit history. 

> Devs upload the whole directory, including .git, and it reveals the source.

```url
https://github.com/wangyihang/githacker
```

#### TruffleHog
TruffleHog is a secret scanner. It searches code and git history for credentials such as API keys, tokens, and passwords, and it can check whether a found credential is still active.

* Finds Secrets
* Scans History
* Verifies Findings

> Verification means TruffleHog contacts the third-party service (such as an API provider) with the credential.

```bash
trufflehog <source> <target> [flags]
```
#### Manual Github Dorks

|H U N T I N G F O R |Q U E R Y|
|Generic API keys |org:ORG "API_KEY"|
|AWS credentials |org:ORG "AWS_SECRET" OR "AKIA"|
|DB / SQL connection strings |org:ORG "SQL_CONNECTION" OR "jdbc:mysql"|
|Committed .env files |org:ORG filename:.env|
|Private keys |org:ORG filename:id_rsa "BEGIN RSA PRIVATE KEY"|
|Password blobs |org:ORG "PASSWORD" path:config|
|Unaffiliated leaks |"target.com" "SECRET" -site:github.com/ORG|

```bash
git log &-all &-oneline # full timeline incl. deleted files
git log -p &-all -S "API_KEY" # pickaxe: when a string was added/removed
git grep -i "password" $(git rev-list &-all) # grep every commit that ever existed
git show <commit-hash> &-stat # inspect what one commit touched
```

# Visual Reconnaissance & Live Asset Identification
Raw subdomain lists are 50-90% dead hosts. Probe for HTTP/HTTPS liveness first, then screenshot every survivor — login
panels, admin UIs and forgotten dev environments are spotted in seconds by eye, not by parser


## Tools for Live Asset Identification
### httprobe
CLI tool that reads a list of hostnames and checks which one answer on HTTP or HTTPS. 

```bash
cat hosts.txt | httprobe
cat hosts.txt | httprobe -c 20 -t 3000

# -c: concurrent workers.
# -t: timeout in milliseconds.
# -p: extra ports to try, for example -p 8080.
```

### httpx
httpx does exaclty the same thing as `httpprobe` but it returns more information than just live names.

* Status Codes
* Page Titles
* Content Length
* Server Header
* Redirect Location
* Tech Detections

> Runs concurrently, so long lists are fast, but also generates a lot of traffic, so thread count should be low for first pass.

```bash
httpx -l hosts.txt [flags]
httpx -u<url> [flags]

# -l: a file of hosts, one per line.
# -u: a single target.
# -sc: show status code.
# -title: show page title.
# -server: show server header.
# -td: detect technologies.
# -json -o out.json: write JSON results to a file.
# -rl 10: rate limit, requests per second.
# -t 10: concurrent threads.
# -timeout 10: seconds per request.
```

### Aqua Tone
Aqua Tone is a visual recoonaissance tool. It takes a list of hosts, checks which web services responsd, screenshots each one, and builds an html report. 

```bash
cat hosts.txt | aquatone -out aquatone_out
```

### gowitness
gowitness is a command-line tool written in Go that takes screenshots of many web pages and builds a browsable report. Like AquaTone, it drives a headless Chrome or Chromium, but it's actively maintained and has a simpler workflow.

```bash
gowitness scan --help
gowitness scan file --help

gowitness scan file -f all_unique_subdomains.txt --screenshot-path ./gowitness_shots
```



