# Rotating exhibit labels

An exhibition uses a reversible letter puzzle for visitors. Rotate only lowercase English letters, keeping spaces, digits, punctuation and uppercase characters in place. The display also needs to count how many positions actually changed. Every operation accepts arbitrary strings, including empty labels. The lab is worth 20 points. Write your implementation in the provided files. Each test calls the named interface with fresh input. Return the specified value. Console output is available through Run.

## 1. Rotate text

`rotate(text, shift)`

Shift each lowercase ASCII letter forward by shift places cyclically. Negative and large integer shifts are valid. Preserve every other character.

An explicit alphabet avoids treating every Unicode letter as an English lowercase letter. Each input position produces exactly one output position.

Input `["z!",1]` → return `"a!"`  
Input `["A-9",8]` → return `"A-9"`

## 2. Decode text

`decode(text, shift)`

Undo a forward rotation by shift while preserving all non-lowercase characters.

Decoding reverses the direction of the original movement. Use a round trip to investigate whether an example can recover its input.

Input `["bcd",1]` → return `"abc"`  
Input `["",4]` → return `""`

## 3. Measure edits

`changed(text, shift)`

Return the count of positions whose output differs from the original after rotation.

A full turn leaves a letter unchanged. Counting every eligible character regardless of the shift would overstate the number of edits.

Input `["aA-b",1]` → return `2`  
Input `["abc",26]` → return `0`

## Checking your work

Run the starter example first. Check shows individual public results. Submit adds independent cases and records your best score. Tests compare floating-point answers with a tolerance of 1e-8.
