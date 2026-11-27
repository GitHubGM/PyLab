# Offline API client with database cache

A dashboard asks for a sequence of station keys. Its fake transport holds a list of [status, value] replies per key. Each fetch consumes the next reply for that key, falling back to [404, None] when replies run out. Use an initially empty SQLite cache for each simulation. Cache only a 200 response, including a zero value. Failed fetches return None and can be retried. Count actual transport calls independently of the returned values. The lab is worth 20 points. Write your implementation in the provided files. Each test calls the named interface with fresh input. Return the specified value. Console output is available through Run.

## 1. Replay reads

`readings(keys, replies)`

Return one value per request. Resolve a key from SQLite if it is present. Otherwise consult the fake transport and cache a successful result.

Look up the cache before consuming a reply. The same key can have several replies so that a later success can follow a service error.

Input `[["a","a"],{"a":[[200,0]]}]` → return `[0,0]`  
Input `[[],{}]` → return `[]`

## 2. Measure fetches

`fetch_count(keys, replies)`

Return the total number of transport calls across all keys. Each cache miss counts, regardless of the returned status.

A correct value sequence alone does not demonstrate cache use. A fetch counter makes redundant calls observable.

Input `[["a","a"],{"a":[[200,3]]}]` → return `1`  
Input `[[],{}]` → return `0`

## 3. Inspect cache

`cached(keys, replies)`

Return a dictionary of the final cached station values. Only successful replies for requested keys may appear.

An available fixture is not a cache entry until a request retrieves it successfully. Reconstructing the cache directly from fixtures would include unread stations.

Input `[["a","z"],{"a":[[200,4]]}]` → return `{"a":4}`  
Input `[[],{"x":[[200,5]]}]` → return `{}`

## Checking your work

Run the starter example first. Check shows individual public results. Submit adds independent cases and records your best score. Tests compare floating-point answers with a tolerance of 1e-8.
