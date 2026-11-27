# HTTP clients, APIs and SQLite practice

Work through the four exercises in order. Each exercise is worth 2.5 points. Write your implementation in the provided files. Each test calls the named interface with fresh input. Return the specified value. Console output is available through Run.

## 1. Build a query

`query_string(site)`

Return the encoded query string for the site parameter using standard application form encoding. Do not include a leading question mark.

Encoding must distinguish a delimiter in the protocol from the same character inside a value.

Input `["North Hall"]` → return `"site=North+Hall"`  
Input `[""]` → return `"site="`

## 2. Interpret a response

`payload(status, body)`

Return the body for a 200 response and None for all other numeric statuses. The body may be any JSON value.

Make the decision from the status. A body is data even when its truth value happens to be false.

Input `[200,{"v":1}]` → return `{"v":1}`  
Input `[404,0]` → return `null`

## 3. Select observations

`at_least(rows, threshold)`

Load [name, integer value] rows into SQLite and return names with value at least threshold sorted by name. Retain qualifying duplicates.

An SQL result has no ordering promise without ORDER BY. Include an explicit sort whenever order forms part of the interface.

Input `[[["B",3],["A",4]],3]` → return `["A","B"]`  
Input `[[],0]` → return `[]`

## 4. Aggregate by station

`station_totals(rows)`

Use a grouped SQL query on [station, value] rows and return a mapping from each station to the sum of its integer readings.

Grouping returns one row per distinct station. A group whose sum is zero remains a real group.

Input `[[["A",1],["A",2]]]` → return `{"A":3}`  
Input `[[]]` → return `{}`

## Checking your work

Run the starter example first. Check shows individual public results. Submit adds independent cases and records your best score. Tests compare floating-point answers with a tolerance of 1e-8.
