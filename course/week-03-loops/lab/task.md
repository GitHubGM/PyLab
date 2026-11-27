# Number game replay

A classroom guessing game stores rounds as a string of decimal digits. Each digit represents one guess at a secret integer between zero and nine. Replay the supplied rounds in order, stop on the first correct guess, and produce a compact numerical summary. The empty string represents a game that has not started. The lab is worth 20 points. Write your implementation in the provided files. Each test calls the named interface with fresh input. Return the specified value. Console output is available through Run.

## 1. Rounds played

`rounds(secret, guesses)`

Return the number of guesses consumed, counting the first matching guess. Consume the entire string if the secret is absent.

Iterating directly over text supplies one character per turn. Convert each character before comparing it to the numeric secret.

Input `[4,"1249"]` → return `3`  
Input `[3,""]` → return `0`

## 2. Best distance

`closest(secret, guesses)`

Return the smallest absolute difference between any guess and the secret. Return -1 when no guess was made.

An absent observation has a distinct result. Starting the minimum at zero would incorrectly imply a perfect guess in every game.

Input `[5,"18"]` → return `3`  
Input `[1,""]` → return `-1`

## 3. Game score

`game_score(secret, guesses)`

A win on turn k earns the larger of zero and 11 minus k. Return zero if the game ends without a correct guess.

The first matching guess wins. Later duplicates must not add further points, and a long game must never earn negative points.

Input `[3,"13"]` → return `9`  
Input `[3,""]` → return `0`

## Checking your work

Run the starter example first. Check shows individual public results. Submit adds independent cases and records your best score. Tests compare floating-point answers with a tolerance of 1e-8.
