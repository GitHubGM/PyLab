# Sensor data processing pipeline

A sensor feed mixes numeric text with missing readings. Build stages for parsing valid integers, filtering by a lower bound and emitting bounded batches. A reporting adapter returns plain lists for the course grader. Preserve encounter order and never invent a reading to fill a partial batch. Inputs use decimal integer strings accepted by int. The lab is worth 20 points. Write your implementation in the provided files. Each test calls the named interface with fresh input. Return the specified value. Console output is available through Run.

## 1. Parse readings

`parsed(tokens)`

Return integers from accepted tokens in order. Skip tokens that cannot be converted, preserving valid zero and signed readings.

Parsing should happen before numerical comparisons. Comparing raw strings can order numbers by spelling rather than magnitude.

Input `[["3","x","0"]]` → return `[3,0]`  
Input `[[]]` → return `[]`

## 2. Filter readings

`selected(tokens, low)`

Return parsed integers greater than or equal to low, preserving arrival order.

The boundary itself is valid. Bad readings cannot pass the filter simply because they resemble missing or zero values.

Input `[["3","-1","2"],2]` → return `[3,2]`  
Input `[[],0]` → return `[]`

## 3. Emit batches

`batches(tokens, low, size)`

Return selected integers grouped in lists of positive size, retaining the final shorter group. An empty selection yields no groups.

Emit a trailing group only when it contains data. A final empty group changes the number of batches even if no observation is lost.

Input `[["1","2","3"],0,2]` → return `[[1,2],[3]]`  
Input `[[],1,3]` → return `[]`

## Checking your work

Run the starter example first. Check shows individual public results. Submit adds independent cases and records your best score. Tests compare floating-point answers with a tolerance of 1e-8.
