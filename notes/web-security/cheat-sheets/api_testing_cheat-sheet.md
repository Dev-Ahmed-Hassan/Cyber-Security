# API Testing Cheat-Sheet

First we try to discover the api documentation, if it is leaked somewhere.
Then we try to find api endpoints exposed within the app. (also search js bundles for hidden endpoints)
Then we try to enumerate methods of those api endpoints eitehr via manual testing(if OPTIONS blocked) or OPTIONS method
Find the parameters in 3 ways:
* inspect the get request on an endpoint, if the site is vulnerable to mass-assignment vulnerability, these parameters will be valid for other methods as well (PATCH)
* send an empty data object for a vervous error
* A wordlist list search for hidden optional endpoints

If we found the parameter and current Content-Type blocks those parameters on PATCH or DELETE requests, we should switch the Content-Type to some other method and check. Following is a guide for type switching and syntax

1. application/json

json
{ "chosen_discount": {"percentage": 0}, "chosen_products": [{"product_id": "1", "quantity": 1}] }

2. application/x-www-form-urlencoded
Flat key=value pairs, joined with &, nested structures expressed with bracket notation (framework-dependent syntax, but this is the common convention):

chosen_discount[percentage]=0&chosen_products[0][product_id]=1&chosen_products[0][quantity]=1

3. multipart/form-data
Each field is a separate "part" with its own headers, separated by a boundary string:

Content-Type: multipart/form-data; boundary=----X

------X
Content-Disposition: form-data; name="chosen_discount[percentage]"

0
------X
Content-Disposition: form-data; name="chosen_products[0][product_id]"

1
------X--

4. application/xml or text/xml

xml
<checkout>
  <chosen_discount>
    <percentage>0</percentage>
  </chosen_discount>
  <chosen_products>
    <product>
      <product_id>1</product_id>
      <quantity>1</quantity>
    </product>
  </chosen_products>
</checkout>

5. application/yaml (rarer, but some APIs accept it)

yaml
chosen_discount:
  percentage: 0
chosen_products:
  - product_id: "1"
    quantity: 1

6. text/plain
No defined structure — some poorly-configured endpoints will still try to JSON-parse the body even when the header says text/plain. This is itself a useful test: send valid JSON but declare it as text/plain and see if validation (which may only trigger on the application/json content-type) gets skipped while the parser still accepts it.

Practical testing order: JSON first (baseline), then x-www-form-urlencoded (easiest to hand-craft and very commonly auto-bound by frameworks like Spring/Rails), then multipart, then XML last since it requires the most syntax overhead for the payoff. In Burp, right-click the request body → "Change request body encoding" / "Content type" can auto-convert JSON to form or multipart for you, so you don't have to hand-write the bracket notation each time.



> Content-Type switching is a block bypass technique not a parameter finding technique.






# API Testing Methodology

Run top to bottom. Have Burp running, endpoint map from recon on hand.

---

## Setup
- [ ] Endpoint map ready (method + path + auth requirement for each)
- [ ] At least two accounts (A, B) for cross-user tests
- [ ] Note which endpoints are `/api/...` vs `/rest/...` (or equivalent) — test separately, they often behave differently

## Discovery — Docs & Hidden Endpoints
- [ ] Probe common doc paths: `/docs`, `/api-docs`, `/swagger`, `/swagger.json`, `/openapi.json`, `/api.json`
- [ ] If found: import into Burp/Postman, extract full endpoint list
- [ ] For each known endpoint, strip back one path segment at a time (`/api/v1/users/123` → `/api/v1/users` → `/api/v1` → `/api`) → check for indices/parent routes
- [ ] Search JS bundle for endpoint strings not triggered by the visible UI (`/api/`, `/rest/`, `.get(`, `.post(`)

## Method Enumeration
- [ ] Send `OPTIONS` on every known endpoint → check `Allow` header for undisclosed methods
- [ ] For each endpoint, manually try `GET`/`POST`/`PUT`/`PATCH`/`DELETE` even if UI only uses one → compare responses
- [ ] Flag any method beyond what the UI exposes for follow-up

## Content-Type Switching
- [ ] Change `Content-Type` from `application/json` to `application/xml` (and vice versa) on same endpoint → check if backend still parses it
- [ ] Note any verbose error revealing expected format/parser

## Parameter Discovery
- [ ] Send empty body `{}` on write endpoints → read error message for required field names
- [ ] Fuzz hidden JSON parameters with common keyword wordlist (ffuf + SecLists) on write endpoints
- [ ] Fuzz hidden endpoint names under known base paths

## Mass Assignment
- [ ] Compare `GET` response body vs what the corresponding `POST`/`PUT`/`PATCH` request body accepts
- [ ] Take any field present in `GET` response but absent from write request → inject it into the write request (e.g. `role`, `isAdmin`, `price`, `discount`)
- [ ] Repeat per endpoint pair (read vs write) found during recon

## Server-Side Parameter Pollution
- [ ] Inject URL-encoded `#` (`%23`) into a user-controlled value passed server-side → check if trailing params get dropped (confirms query concatenation)
- [ ] Inject URL-encoded `&` (`%26`) with a new param name → check if it gets reflected/leaked in response
- [ ] If value is used in a path-style backend call, inject encoded traversal (`%2f..%2f`) → check if it reaches an unintended resource
- [ ] If value is placed into a raw JSON string server-side, try breaking out with `","field":"value` → check if it alters the structured payload

## Authorization (per endpoint)
- [ ] Access every endpoint as A, then repeat identical request as B → compare
- [ ] Access every endpoint unauthenticated (no token/cookie) → compare
- [ ] For any resource with an ID, swap A's ID for B's → check for IDOR
- [ ] For any admin/elevated endpoint, hit it directly with a normal user token

## Rate Limiting / Abuse
- [ ] Rapid-fire repeat requests on sensitive endpoints (login, reset, checkout) → check for throttling
- [ ] If limited, retry with spoofed `X-Forwarded-For` → check if limit resets

---

**Format per finding:** `Vuln class | Endpoint | Steps | Expected vs Actual | Confirmed Y/N`
