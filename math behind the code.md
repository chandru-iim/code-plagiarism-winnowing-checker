# Mathematics Behind the Code Similarity Checker

This project compares two source-code files using k-grams, hashes, Winnowing,
and Jaccard similarity. The values used by the program are **k = 5** and
**window size w = 4**.

## 1. Normalize the code

The program removes blank lines and comments, converts the remaining code to
lowercase, and removes whitespace. This makes some formatting differences
less important. The cleaning is simple text processing; it does not fully
parse Python syntax.

Let the normalized text be a string of `n` characters.

## 2. Generate k-grams

A k-gram is a sequence of `k` consecutive characters. Consecutive k-grams
overlap by `k - 1` characters.

For example, for `BANANA` with `k = 3`:

`BAN`, `ANA`, `NAN`, `ANA`

When `n >= k`, the number of k-grams is:

`N = n - k + 1`

The program uses one shorter k-gram if the text is non-empty but shorter than
`k`; empty text produces no k-grams.

## 3. Hash each k-gram

Each k-gram is hashed with MD5 and its hexadecimal digest is converted to an
integer:

`h_i = integer(MD5(kgram_i))`

The same k-gram always produces the same hash. Hash collisions are possible,
though unlikely for this use. MD5 is used for repeatable fingerprints, not
security.

## 4. Select fingerprints with windows

The program moves a window of `w = 4` hashes across the list. For each window,
it selects the smallest hash:

`f_i = min(h_i, h_(i+1), ..., h_(i+w-1))`

If there are at least `w` hashes, the number of windows is:

`M = N - w + 1`

If there are fewer than `w` hashes but at least one, the program selects the
minimum of all available hashes once. It stores fingerprints in a set, so
repeated hash values are kept only once.

## 5. Compare the fingerprint sets

Let `A` and `B` be the fingerprint sets for the two files.

- `A ∩ B` is the set of fingerprints they share.
- `A ∪ B` is the set of all distinct fingerprints from both files.

The Jaccard similarity is:

`J(A, B) = |A ∩ B| / |A ∪ B|`

The program reports it as a percentage:

`similarity = J(A, B) × 100`

Example: if the files share 3 fingerprints out of 6 unique fingerprints:

`J = 3 / 6 = 0.5`, so the similarity is **50%**.

If both sets are empty, this program reports 100%; if only one is empty, it
reports 0%. The first case is a program-defined convention because the
mathematical formula would divide by zero.

## 6. Interpret the result

The program applies these project-defined categories:

| Similarity | Program result |
|---|---|
| 70% or higher | High similarity |
| 40% to less than 70% | Moderate similarity |
| Less than 40% | Low similarity |

These cutoffs are not universal plagiarism standards. Similarity can indicate
matching text, but it does not prove plagiarism.

## Limitations

- Variable names and other code changes can affect character-based k-grams.
- The simple comment removal may also remove text after `#` inside a string.
- The fingerprint sets discard duplicate occurrences and their positions.
- The report's sample matching lines are exact cleaned-line matches; the
  similarity percentage itself is based on fingerprints.
