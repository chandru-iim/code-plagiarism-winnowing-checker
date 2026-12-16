# Code Plagiarism & Similarity Checker

A Python project that detects and measures similarity between two source-code
files using the **Winnowing algorithm**. It normalizes code, creates overlapping
character k-grams, hashes those k-grams, selects fingerprints from sliding
windows, and compares the fingerprints with the Jaccard similarity coefficient.

## Features

- Cleans comments, blank lines, and whitespace
- Converts source text to lowercase
- Generates 5-character overlapping k-grams
- Creates fingerprints using 4-hash Winnowing windows
- Reports Jaccard similarity as a percentage
- Classifies results as high, moderate, or low similarity
- Prints a comparison report and saves it to `similarity_report.txt`
- Supports repeated comparisons in one run

## How It Works

1. **Normalize:** Remove comments and blank lines, convert text to lowercase,
   and remove whitespace.
2. **Create k-grams:** Split the normalized text into overlapping sequences of
   five characters.
3. **Hash:** Convert each k-gram to an MD5 integer.
4. **Winnow:** Examine each sliding window of four hashes and keep the smallest
   hash as a fingerprint.
5. **Compare:** Calculate Jaccard similarity:

   `J(A, B) = |A intersection B| / |A union B|`

The similarity thresholds used by the project are:

| Similarity | Verdict |
|---|---|
| 70% or higher | High similarity / possible plagiarism |
| 40% to less than 70% | Moderate similarity / partial overlap |
| Below 40% | Low similarity / likely independent |

These thresholds are project-defined and indicate similarity, not proof of
plagiarism.

## Files

- `code.py` - Main Winnowing similarity-checker program
- `student1.py` to `student6.py` - Example Python programs used for testing
- `similarity_report.txt` - Example comparison output
- `problem_statement.txt` - Project problem statement
- `winnowing.txt` - Winnowing algorithm explanation
- `math behind the code.md` - Mathematical description of the implementation
- `README.txt` - Original plain-text project notes

## Run the Project

```bash
python code.py
```

Enter the paths of two Python files when prompted. The default test pair is:

- `student1.py`
- `student2.py`

The program prints the result in the terminal and saves the report to
`similarity_report.txt`.

## Example

Comparing `student1.py` with `student2.py` produced a similarity score of
**100%**, with all 52 fingerprints matched.

## Requirements

- Python 3
- Standard library only
