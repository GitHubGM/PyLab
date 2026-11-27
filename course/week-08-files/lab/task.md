# Operations log analyzer

A support desk exports one text line per event. A valid line starts with INFO, WARN or ERROR, followed by a space and a nonblank message. Strip outer whitespace before parsing and trim the message. Skip malformed records while preserving the relative order of good events. The desk needs counts, selected messages and a compact quality report. The lab is worth 20 points. Write your implementation in the provided files. Each test calls the named interface with fresh input. Return the specified value. Console output is available through Run.

## 1. Count levels

`levels(text)`

Return a dictionary counting valid events by level. Include only observed levels. Level names are case-sensitive.

Validate a record before incrementing. A line containing just a recognized level is incomplete.

Input `["INFO start\nWARN slow"]` → return `{"INFO":1,"WARN":1}`  
Input `["bad"]` → return `{}`

## 2. Filter messages

`messages(text, level)`

Return messages from valid records matching level exactly. Preserve embedded spaces inside a message.

Split at the first literal space. Using a split that consumes all whitespace can change the original message.

Input `["WARN a b\nINFO go","WARN"]` → return `["a b"]`  
Input `["","INFO"]` → return `[]`

## 3. Report quality

`quality(text)`

Return [valid count, invalid count] over nonblank physical lines. Blank lines contribute to neither count.

Keep a count of considered lines separate from the count of accepted events. This makes rejected records visible without polluting the operational totals.

Input `["INFO a\nbad\n\n"]` → return `[1,1]`  
Input `[""]` → return `[0,0]`

## Checking your work

Run the starter example first. Check shows individual public results. Submit adds independent cases and records your best score. Tests compare floating-point answers with a tolerance of 1e-8.
