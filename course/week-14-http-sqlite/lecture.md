# HTTP clients, APIs and SQLite

A sensor dashboard asks for station readings by identifier. Sometimes two widgets request the same station in one session. A cache can answer the second request locally, reducing the number of remote calls. To test such a client, separate the decision to fetch from the actual transport. A fake transport can return the same status codes and structured data that a real service would supply. The course runner has no network access. You will use local fixtures and an in-memory SQLite database to reproduce success, absence and retry behavior deterministically.

## Learning objectives

- Distinguish a request from its response
- Interpret success and missing-resource status codes
- Parameterize SQLite queries with values
- Cache only successful responses
- Use a fake transport to verify lookup and retry behavior

## Prepare an HTTP request

A URL can contain characters that need escaping when placed inside a query string. The requests library can prepare a request without sending it. This exposes the method and final address for inspection while keeping the example completely offline.

```python
import requests
r = requests.Request('GET', 'https://example.invalid/readings', params={'site':'North Hall'}).prepare()
print(r.method, r.url)
```

The prepared request encodes the space in the parameter. Preparing the request does not contact the service. An offline test must avoid calling a send method.

Treat the example as a small specification. Write a sentence describing what a caller can count on and a second sentence describing a choice the implementation is free to make. Then invent an input that would distinguish a correct implementation from one that happened to work on the first example.

## Model a response

A fake transport is a callable that accepts an identifier and returns an agreed response. The caller should decide how to interpret status codes. Keep a count of calls when the number of fetches is a relevant observation.

```python
fixtures = {'A': [200, 7]}
def fetch(code):
    return fixtures.get(code, [404, None])
print(fetch('A'), fetch('B'))
```

An absent resource produces a status and an empty body here. A successful numeric value of zero must not be confused with a missing resource.

Use the first execution to establish a baseline. Copy the final displayed value into your notes, together with the input that produced it. Change one input and predict the new output before pressing Run again. The difference between the two observations is more informative than a single successful run.

## Create a local database

Opening SQLite with the special in-memory name creates a database scoped to its connection. Create the table before the first query. A primary key expresses the rule that one code identifies at most one current cached value.

```python
import sqlite3
conn = sqlite3.connect(':memory:')
conn.execute('create table reading (code text primary key, value integer)')
conn.execute('insert into reading values (?,?)', ('A', 7))
print(conn.execute('select value from reading').fetchone())
conn.close()
```

A query returns rows, even if it selects only one column. Closing the connection releases this in-memory database and its contents.

Read from the first executable line to the last. Identify a value that exists before the final expression runs and describe how it was obtained. Now explain the last line to a partner without using the word “just.” This forces you to name the operation and the data on which it acts.

## Bind query parameters

Supply external values as parameters alongside the SQL statement. Binding preserves the distinction between SQL structure and data, including values containing apostrophes. A tuple with one element needs a trailing comma.

```python
import sqlite3
conn = sqlite3.connect(':memory:')
print(conn.execute('select length(?)', ("O'Neil",)).fetchone()[0])
conn.close()
```

The apostrophe is part of the value. Constructing a query by joining strings can change the structure of the statement and can also break ordinary names.

Try two experiments in separate runs. In the first, keep the structure of the example and replace one value with another value of the same kind. In the second, choose a boundary mentioned in the discussion. State which change you expect to affect the result and check your prediction.

## Distinguish miss from zero

A fetchone call returns None when there is no row. A row holding zero still exists and should count as a cache hit. Test the existence of the row before extracting its contents.

```python
import sqlite3
conn = sqlite3.connect(':memory:')
conn.execute('create table cache (k text, v integer)')
conn.execute('insert into cache values (?,?)', ('A', 0))
for key in ['A','B']:
    print(conn.execute('select v from cache where k=?', (key,)).fetchone())
conn.close()
```

The outputs differ in both shape and meaning. Testing the extracted integer by truthiness would cause repeated requests for a valid zero reading.

Sketch the input and the result in two columns. Between them, write the smallest sequence of intermediate observations that would let another person reproduce your reasoning. Use a temporary print statement to check one observation, then remove it. A trace is most valuable when it answers a specific question.

## From examples to exercises

### Build a query

Return the encoded query string for the site parameter using standard application form encoding. Do not include a leading question mark. Encoding must distinguish a delimiter in the protocol from the same character inside a value.

A worked call to `query_string` supplies `["North Hall"]` and should produce `"site=North+Hall"`. Compare it with `[""]`, for which the contract gives `"site="`. Identify which part of the input changed and decide whether the same reasoning still applies. Record a prediction before using the editor. If your answer differs, trace the first step that could account for the difference.

### Interpret a response

Return the body for a 200 response and None for all other numeric statuses. The body may be any JSON value. Make the decision from the status. A body is data even when its truth value happens to be false.

A worked call to `payload` supplies `[200,{"v":1}]` and should produce `{"v":1}`. Compare it with `[404,0]`, for which the contract gives `null`. Identify which part of the input changed and decide whether the same reasoning still applies. Record a prediction before using the editor. If your answer differs, trace the first step that could account for the difference.

### Select observations

Load [name, integer value] rows into SQLite and return names with value at least threshold sorted by name. Retain qualifying duplicates. An SQL result has no ordering promise without ORDER BY. Include an explicit sort whenever order forms part of the interface.

A worked call to `at_least` supplies `[[["B",3],["A",4]],3]` and should produce `["A","B"]`. Compare it with `[[],0]`, for which the contract gives `[]`. Identify which part of the input changed and decide whether the same reasoning still applies. Record a prediction before using the editor. If your answer differs, trace the first step that could account for the difference.

### Aggregate by station

Use a grouped SQL query on [station, value] rows and return a mapping from each station to the sum of its integer readings. Grouping returns one row per distinct station. A group whose sum is zero remains a real group.

A worked call to `station_totals` supplies `[[["A",1],["A",2]]]` and should produce `{"A":3}`. Compare it with `[[]]`, for which the contract gives `{}`. Identify which part of the input changed and decide whether the same reasoning still applies. Record a prediction before using the editor. If your answer differs, trace the first step that could account for the difference.

## Applied reading: Offline API client with database cache

A dashboard asks for a sequence of station keys. Its fake transport holds a list of [status, value] replies per key. Each fetch consumes the next reply for that key, falling back to [404, None] when replies run out. Use an initially empty SQLite cache for each simulation. Cache only a 200 response, including a zero value. Failed fetches return None and can be retried. Count actual transport calls independently of the returned values.

Return one value per request. Resolve a key from SQLite if it is present. Otherwise consult the fake transport and cache a successful result. Look up the cache before consuming a reply. The same key can have several replies so that a later success can follow a service error.

Return the total number of transport calls across all keys. Each cache miss counts, regardless of the returned status. A correct value sequence alone does not demonstrate cache use. A fetch counter makes redundant calls observable.

Return a dictionary of the final cached station values. Only successful replies for requested keys may appear. An available fixture is not a cache entry until a request retrieves it successfully. Reconstructing the cache directly from fixtures would include unread stations.

## Common mistakes

- Sending a prepared request contacts a network. Keep offline fixtures behind the transport interface.
- Using the truth of a cached value to detect presence causes extra fetches for zero.
- A missing ORDER BY clause leaves query order unspecified even if a small example appears stable.
- Caching a temporary error as a successful observation prevents a later retry from recovering.
- Opening a new in-memory database for every lookup discards the cache before the next key arrives.

## Summary

A client coordinates transport, interpretation and storage. A fake response source makes that coordination observable without a live service. Keep SQLite open across requests in one simulation, bind external values as SQL parameters and treat row existence as the cache-hit test. The response status decides whether to store the value. Repeating a successful key should preserve its result and leave the fetch counter unchanged. Repeating a failed key should reach the transport again, allowing a later successful observation to enter the cache.

## Self-check questions

1. What is observable about a prepared request before sending it?
2. Why bind values separately from SQL statements?
3. How does a row containing zero differ from a missing row?
4. When should a second lookup consume a new fake reply?
5. Which observation proves that repeated reads used the cache?
