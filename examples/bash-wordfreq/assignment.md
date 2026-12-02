# Example exercise: word frequency counter (`wordfreq.sh`)

A small sample assignment for trying the simulator. Upload this file as the assignment and `wordfreq.sh` as the submitted code.

## Part 1: counting

`./wordfreq.sh [-n N] [-i] <file>`

- Print the `N` most frequent words in `<file>` (default `N=10`), one per line, as `count word`.
- A word is a maximal run of letters `[A-Za-z]`. Everything else separates words.
- Sort by count, descending. Equal counts are ordered alphabetically.
- `-i`: ignore case (`The` and `the` are the same word, printed in lower case).

## Part 2: validation and errors

- A missing or unreadable file prints `Error: cannot read file '<file>'` to **stderr** and exits with code `1`.
- `N` must be a positive integer, otherwise `Error: N must be a positive integer` to stderr, exit `1`.
- Any other usage problem prints `Usage: ./wordfreq.sh [-n N] [-i] <file>` to stderr, exit `1`.
- A file with no words prints `No words found.` to stdout and exits `0`.

## Part 3: summary line

After the list, print `Total: <W> words, <U> unique`, counted after the `-i` normalization.
