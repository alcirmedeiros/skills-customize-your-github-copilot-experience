from collections import Counter


def normalize_line(line):
    """Return a cleaned version of one line of text."""
    # TODO: remove leading/trailing spaces
    # TODO: convert to lowercase
    # TODO: remove basic punctuation
    return line


def tokenize(text):
    """Split text into words and remove empty tokens."""
    # TODO: split text into words and filter empty values
    return []


def count_words(tokens):
    """Count token frequency."""
    return Counter(tokens)


def process_file(input_path):
    """Read file, normalize lines, and return full cleaned text."""
    # TODO: read file content with UTF-8 encoding
    # TODO: normalize each line using normalize_line
    # TODO: join lines into one text
    return ""


def save_frequency_report(counter, output_path, top_n=10):
    """Save word frequency report to disk."""
    # TODO: write sorted frequency data in the format: word: count
    pass


def main():
    input_file = "input.txt"
    output_file = "word-frequency.txt"

    cleaned_text = process_file(input_file)
    tokens = tokenize(cleaned_text)
    counter = count_words(tokens)

    print("Top words:")
    for word, count in counter.most_common(10):
        print(f"{word}: {count}")

    save_frequency_report(counter, output_file)
    print(f"Report saved to {output_file}")


if __name__ == "__main__":
    main()
