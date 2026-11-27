# Working with strings practice

Work through the four exercises in order. Each exercise is worth 2.5 points. Write your implementation in the provided files. Each test calls the named interface with fresh input. Return the specified value. Console output is available through Run.

## 1. Trim a badge

`badge(name)`

Return name with whitespace removed from both ends and letters converted to uppercase. Preserve internal spaces.

Clean the boundaries separately from capitalization. Both operations are defined even for an empty string.

Input `[" ada "]` → return `"ADA"`  
Input `["  "]` → return `""`

## 2. Take a suffix

`suffix(text, size)`

Return the final size characters. Size is nonnegative, zero yields an empty string, and a size larger than the text returns the whole text.

Negative zero equals zero, so a slice starting at negative zero starts at the beginning. Handle a requested length of zero explicitly.

Input `["python",3]` → return `"hon"`  
Input `["abc",0]` → return `""`

## 3. Count vowels

`vowels(text)`

Count occurrences of the five English vowels a, e, i, o and u, ignoring case. Other characters contribute zero.

Membership in a short alphabet tests the current character. A count records all occurrences, including repeated vowels.

Input `["Audio"]` → return `4`  
Input `["sky"]` → return `0`

## 4. Mask an identifier

`mask(text)`

Replace every character except the last two with an asterisk. Text of length two or less is returned unchanged.

The mask length follows the source length. Working with characters preserves identifiers that begin with zeros.

Input `["12345"]` → return `"***45"`  
Input `["7"]` → return `"7"`

## Checking your work

Run the starter example first. Check shows individual public results. Submit adds independent cases and records your best score. Tests compare floating-point answers with a tolerance of 1e-8.
