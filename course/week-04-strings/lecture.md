# Working with strings

A museum sends short catalogue labels to a printing service. A label may have extra spaces, mixed case, or a prefix used only by staff. A printer expects a sequence of characters, not a number, even when the catalogue identifier consists entirely of digits. This distinction matters for leading zeros and punctuation. Treat every transformation as producing another piece of text. Keep the original available until the final label has been checked. The same care makes a reversible text cipher possible.

## Learning objectives

- Locate characters using zero-based positions
- Extract text with slices and strides
- Normalize whitespace and letter case deliberately
- Build transformed text without losing punctuation
- Reverse a rotation using modular arithmetic

## Position and length

A string has an ordered position for every character. Counting starts at zero, so the last valid nonnegative position is one less than the length. A negative index counts backward from the end.

```python
code = 'KZ041'
print(len(code), code[0], code[-1])
```

The leading zero in the numeric portion remains a character. Indexing an empty label raises an error, so check whether your contract permits one.

Treat the example as a small specification. Write a sentence describing what a caller can count on and a second sentence describing a choice the implementation is free to make. Then invent an input that would distinguish a correct implementation from one that happened to work on the first example.

## Slices select intervals

A slice describes an interval between positions. The end position is omitted. A missing endpoint means the start or the end of the string, which makes prefixes and suffixes convenient to express.

```python
label = 'STA-042'
print(label[:3], label[4:], label[::-1])
```

The dash is present only in the reversed label. Slicing beyond the end is permitted and gives the available characters. Indexing beyond the end behaves differently.

Use the first execution to establish a baseline. Copy the final displayed value into your notes, together with the input that produced it. Change one input and predict the new output before pressing Run again. The difference between the two observations is more informative than a single successful run.

## Cleaning boundaries

Spaces at the edges of a submitted name often carry no meaning. Internal spaces can separate words and should survive. Distinguish removing whitespace from both ends and replacing every space in the input.

```python
name = '  North Hall  '
print(name.strip().lower())
print(name)
```

The second print retains the original spacing. String methods return a result. Calling a method without using its return value leaves the original binding unchanged.

Read from the first executable line to the last. Identify a value that exists before the final expression runs and describe how it was obtained. Now explain the last line to a partner without using the word “just.” This forces you to name the operation and the data on which it acts.

## Walking a label

An output string can accumulate selected characters from a source string. First decide whether a character qualifies, then append either the original or its replacement. Starting with the empty string gives a sensible result for an empty input.

```python
out = ''
for ch in 'A3-B2':
    if ch.isdigit():
        out += '#'
    else:
        out += ch
print(out)
```

The dash is copied rather than discarded. A replacement rule needs a decision for every kind of input, including characters that should pass through unchanged.

Try two experiments in separate runs. In the first, keep the structure of the example and replace one value with another value of the same kind. In the second, choose a boundary mentioned in the discussion. State which change you expect to affect the result and check your prediction.

## Wrap around an alphabet

For a small alphabet, identify each letter by position. Add a shift to that position and use remainder arithmetic to bring it back inside the alphabet. Negative shifts work with the same expression when the modulus is positive.

```python
alphabet = 'abcd'
position = alphabet.index('d')
print(alphabet[(position + 2) % len(alphabet)])
```

The new position is one, which selects b. Taking a remainder before adding the shift cannot prevent the final index from leaving the alphabet.

Sketch the input and the result in two columns. Between them, write the smallest sequence of intermediate observations that would let another person reproduce your reasoning. Use a temporary print statement to check one observation, then remove it. A trace is most valuable when it answers a specific question.

## From examples to exercises

### Trim a badge

Return name with whitespace removed from both ends and letters converted to uppercase. Preserve internal spaces. Clean the boundaries separately from capitalization. Both operations are defined even for an empty string.

A worked call to `badge` supplies `[" ada "]` and should produce `"ADA"`. Compare it with `["  "]`, for which the contract gives `""`. Identify which part of the input changed and decide whether the same reasoning still applies. Record a prediction before using the editor. If your answer differs, trace the first step that could account for the difference.

### Take a suffix

Return the final size characters. Size is nonnegative, zero yields an empty string, and a size larger than the text returns the whole text. Negative zero equals zero, so a slice starting at negative zero starts at the beginning. Handle a requested length of zero explicitly.

A worked call to `suffix` supplies `["python",3]` and should produce `"hon"`. Compare it with `["abc",0]`, for which the contract gives `""`. Identify which part of the input changed and decide whether the same reasoning still applies. Record a prediction before using the editor. If your answer differs, trace the first step that could account for the difference.

### Count vowels

Count occurrences of the five English vowels a, e, i, o and u, ignoring case. Other characters contribute zero. Membership in a short alphabet tests the current character. A count records all occurrences, including repeated vowels.

A worked call to `vowels` supplies `["Audio"]` and should produce `4`. Compare it with `["sky"]`, for which the contract gives `0`. Identify which part of the input changed and decide whether the same reasoning still applies. Record a prediction before using the editor. If your answer differs, trace the first step that could account for the difference.

### Mask an identifier

Replace every character except the last two with an asterisk. Text of length two or less is returned unchanged. The mask length follows the source length. Working with characters preserves identifiers that begin with zeros.

A worked call to `mask` supplies `["12345"]` and should produce `"***45"`. Compare it with `["7"]`, for which the contract gives `"7"`. Identify which part of the input changed and decide whether the same reasoning still applies. Record a prediction before using the editor. If your answer differs, trace the first step that could account for the difference.

## Applied reading: Rotating exhibit labels

An exhibition uses a reversible letter puzzle for visitors. Rotate only lowercase English letters, keeping spaces, digits, punctuation and uppercase characters in place. The display also needs to count how many positions actually changed. Every operation accepts arbitrary strings, including empty labels.

Shift each lowercase ASCII letter forward by shift places cyclically. Negative and large integer shifts are valid. Preserve every other character. An explicit alphabet avoids treating every Unicode letter as an English lowercase letter. Each input position produces exactly one output position.

Undo a forward rotation by shift while preserving all non-lowercase characters. Decoding reverses the direction of the original movement. Use a round trip to investigate whether an example can recover its input.

Return the count of positions whose output differs from the original after rotation. A full turn leaves a letter unchanged. Counting every eligible character regardless of the shift would overstate the number of edits.

## Reviewing the lab contract

### Rotate text in a review session

Start with `text` set to `"z!"` and `shift` set to `1`. The expected observation is `"a!"`. Explain how this observation follows from the rule for rotate text. Now repeat the reasoning with `["A-9",8]`. Identify the first intermediate value that changes. If the two calls produce the same answer, explain which details of the new input the interface intentionally ignores. Write one more example of your own that would expose an implementation which always returned the first result.

### Decode text in a review session

Start with `text` set to `"bcd"` and `shift` set to `1`. The expected observation is `"abc"`. Explain how this observation follows from the rule for decode text. Now repeat the reasoning with `["",4]`. Identify the first intermediate value that changes. If the two calls produce the same answer, explain which details of the new input the interface intentionally ignores. Write one more example of your own that would expose an implementation which always returned the first result.

### Measure edits in a review session

Start with `text` set to `"aA-b"` and `shift` set to `1`. The expected observation is `2`. Explain how this observation follows from the rule for measure edits. Now repeat the reasoning with `["abc",26]`. Identify the first intermediate value that changes. If the two calls produce the same answer, explain which details of the new input the interface intentionally ignores. Write one more example of your own that would expose an implementation which always returned the first result.

## Common mistakes

- An identifier such as 0041 loses leading zeros when converted to an integer. Preserve the original characters.
- A negative-zero slice begins at the start. Treat a zero-length suffix as a separate request.
- Using strip to remove a literal prefix treats its argument as a collection of edge characters. Use an exact prefix operation when that is the intention.
- General letter classification accepts characters outside a particular cipher alphabet. Define the alphabet that the puzzle uses.
- Accumulating only transformed letters silently deletes separators. Give unchanged characters a place in the result.

## Summary

A string represents an ordered sequence of characters. Indexing observes a single position, slicing selects an interval and a method returns a transformed string. These operations make it possible to describe a reversible puzzle with a small alphabet and predictable behavior outside it. Separate the decision to transform a character from the rule for finding its replacement. A useful check combines a letter near the alphabet boundary with a digit and punctuation, then decodes the result and compares it with the original input.

## Self-check questions

1. Which endpoint of a slice is excluded?
2. What distinguishes a string method from an in-place edit?
3. Why might a numeric-looking identifier need to stay text?
4. How does a negative rotation undo a forward rotation?
5. Which characters should a lowercase-only puzzle preserve?
