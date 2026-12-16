
import hashlib  # Used to generate hash values from code chunks
import os       # Helps work with file paths


def length(obj):
    # Returns the length of a string, list, or set
    return len(obj)


def minimum(lst):
    # Finds the smallest hash value in a window
    return min(lst)


def read_lines_safely(filepath):
    # Reads the Python file line by line
    with open(filepath, "r", encoding="utf-8") as file:
        return file.readlines()


def clean_code(lines):
    # Removes comments, blank lines and unnecessary spaces
    clean_lines = []

    for line in lines:
        stripped = line.strip()

        # Skip empty lines and full-line comments
        if stripped == "" or stripped.startswith("#"):
            continue

        # Remove inline comments
        if "#" in stripped:
            stripped = stripped.split("#")[0].strip()

            if stripped != "":
                clean_lines.append(stripped)
        else:
            clean_lines.append(stripped)

    # Convert code to lowercase and remove whitespace
    joined_text = "".join(clean_lines).lower()
    joined_text = "".join(joined_text.split())

    return clean_lines, joined_text


def make_kgrams(text, kdx=5):
    # Divides the cleaned code into overlapping K-grams
    if kdx <= 0:
        raise ValueError("kdx must be greater than zero.")

    if length(text) == 0:
        return []

    if length(text) < kdx:
        return [text]

    chunks = []

    # Moves one character at a time to create each chunk
    for index in range(length(text) - kdx + 1):
        chunks.append(text[index:index + kdx])

    return chunks


def make_hashes(chunks):
    # Converts each K-gram into a numerical hash value
    hashes = []

    for chunk in chunks:
        digest = hashlib.md5(chunk.encode("utf-8")).hexdigest()
        hashes.append(int(digest, 16))

    return hashes


def winnow(hashes, window_size=4):
    # Selects the smallest hash from each sliding window
    if window_size <= 0:
        raise ValueError("window_size must be greater than zero.")

    if length(hashes) == 0:
        return set()

    if length(hashes) <= window_size:
        return {minimum(hashes)}

    fingerprints = set()

    for index in range(length(hashes) - window_size + 1):
        # Creates a window of consecutive hash values
        window = hashes[index:index + window_size]

        # Stores the smallest hash as a fingerprint
        smallest = minimum(window)
        fingerprints.add(smallest)

    return fingerprints


def calculate_similarity(fp1, fp2):
    # Handles cases where one or both fingerprint sets are empty
    if length(fp1) == 0 and length(fp2) == 0:
        return 100.0

    if length(fp1) == 0 or length(fp2) == 0:
        return 0.0

    # Finds common and unique fingerprints
    shared = fp1.intersection(fp2)
    total_unique = fp1.union(fp2)

    # Calculates similarity using the Jaccard formula
    return (length(shared) / length(total_unique)) * 100


def get_verdict(similarity):
    # Classifies the result based on the similarity score
    if similarity >= 70:
        return "HIGH SIMILARITY (Possible Plagiarism)"
    elif similarity >= 40:
        return "MODERATE SIMILARITY (Partial Overlap)"
    else:
        return "LOW SIMILARITY (Likely Independent)"


def find_exact_line_matches(clean_lines1, clean_lines2):
    # Finds identical cleaned lines in both files
    set2 = set(clean_lines2)
    matches = []

    for line in clean_lines1:
        if line in set2 and line not in matches:
            matches.append(line)

    return matches


def build_report(file1, file2, stats):
    # Prepares the comparison results in a readable format
    report_lines = [
        "=" * 55,
        "       CODE SIMILARITY REPORT (WINNOWING ALGORITHM)",
        "=" * 55,
        f"File 1                : {file1}",
        f"File 2                : {file2}",
        f"kdx-gram size (kdx)   : {stats['kdx']}",
        f"Window size (w)       : {stats['window_size']}",
        "-" * 55,
        f"Cleaned lines (File 1): {stats['lines1_count']}",
        f"Cleaned lines (File 2): {stats['lines2_count']}",
        f"kdx-grams generated   : {stats['kgrams1_count']} vs {stats['kgrams2_count']}",
        f"Fingerprints (File 1) : {stats['fp1_count']}",
        f"Fingerprints (File 2) : {stats['fp2_count']}",
        f"Matching fingerprints : {stats['shared_count']}",
        f"Similarity Score      : {round(stats['similarity'], 2)}%",
        f"Verdict               : {stats['verdict']}",
        "-" * 55,
        "Sample Matching Cleaned Lines:",
    ]

    # Adds up to five matching lines to the report
    if stats["matched_lines"]:
        for idx, line in enumerate(stats["matched_lines"][:5], start=1):
            report_lines.append(f"  {idx}. {line}")
    else:
        report_lines.append("  None found.")

    report_lines.append("=" * 55)

    return "\n".join(report_lines)


def save_report(report_text, output_filename="similarity_report.txt"):
    # Saves the final report as a text file
    with open(output_filename, "w", encoding="utf-8") as out_file:
        out_file.write(report_text + "\n")

    return output_filename


def get_file_input(prompt_text, default_name):
    # Takes a file path from the user or uses the default name
    user_input = input(
        f"{prompt_text} [default: {default_name}]: "
    ).strip()

    return user_input if user_input else default_name


def run_comparison():
    # Gets the two Python files that need to be compared
    file1 = get_file_input("Enter first Python file path", "student1.py")
    file2 = get_file_input("Enter second Python file path", "student2.py")

    # Sets the K-gram and window sizes
    kdx = 5
    window_size = 4

    try:
        # Reads both source-code files
        raw_lines1 = read_lines_safely(file1)
        raw_lines2 = read_lines_safely(file2)

    # Handles common file-reading errors
    except FileNotFoundError as err:
        print(f"\n[Error] Could not find file: {err.filename}")
        return

    except PermissionError:
        print("\n[Error] Permission denied while trying to read one of the files.")
        return

    except UnicodeDecodeError:
        print("\n[Error] Unable to decode file text. Make sure it is a valid text/Python file.")
        return

    # Cleans both files before comparison
    clean_lines1, text1 = clean_code(raw_lines1)
    clean_lines2, text2 = clean_code(raw_lines2)

    # Generates K-grams from the cleaned code
    kgrams1 = make_kgrams(text1, kdx=kdx)
    kgrams2 = make_kgrams(text2, kdx=kdx)

    # Converts K-grams into hash values
    hashes1 = make_hashes(kgrams1)
    hashes2 = make_hashes(kgrams2)

    # Applies Winnowing to generate fingerprints
    fp1 = winnow(hashes1, window_size=window_size)
    fp2 = winnow(hashes2, window_size=window_size)

    # Compares fingerprints and calculates similarity
    shared_fp = fp1.intersection(fp2)
    similarity = calculate_similarity(fp1, fp2)

    # Generates the verdict and finds exact matching lines
    verdict = get_verdict(similarity)
    matched_lines = find_exact_line_matches(clean_lines1, clean_lines2)

    # Stores all comparison results in one dictionary
    stats = {
        "kdx": kdx,
        "window_size": window_size,
        "lines1_count": length(clean_lines1),
        "lines2_count": length(clean_lines2),
        "kgrams1_count": length(kgrams1),
        "kgrams2_count": length(kgrams2),
        "fp1_count": length(fp1),
        "fp2_count": length(fp2),
        "shared_count": length(shared_fp),
        "similarity": similarity,
        "verdict": verdict,
        "matched_lines": matched_lines,
    }

    # Builds and displays the final comparison report
    report = build_report(file1, file2, stats)
    print("\n" + report)

    # Saves the report and displays its location
    saved_path = save_report(report)
    print(f"\nReport saved to '{os.path.abspath(saved_path)}'")


def main():
    # Main loop allows multiple file comparisons
    print("=== Code Plagiarism & Similarity Checker (Winnowing) ===")

    while True:
        run_comparison()

        again = input(
            "\nCompare another pair of files? (yes/no): "
        ).strip().lower()

        if again != "yes":
            print("Exiting program. Good luck with your project!")
            break


# Runs the program when this file is executed directly
if __name__ == "__main__":
    main()
