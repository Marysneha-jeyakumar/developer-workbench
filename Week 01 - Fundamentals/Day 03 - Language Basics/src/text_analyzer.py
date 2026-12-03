
import string
import re


# Helper function: Clean text and separate words
def _get_words(text: str) -> list[str]:

    # Convert text to lowercase
    text = text.lower()

    # Replace punctuation with spaces
    cleaned_text = text.translate(
        str.maketrans({
            character: " "
            for character in string.punctuation
        })
    )

    # Separate text into words
    return cleaned_text.split()


# 1. Count total characters
def count_characters(text: str) -> int:
    return len(text)


# 2. Count total words
def count_words(text: str) -> int:
    words = _get_words(text)
    return len(words)


# 3. Count total sentences
def count_sentences(text: str) -> int:

    # Find sentence-ending punctuation groups
    sentences = re.findall(r"[.!?]+", text)

    return len(sentences)


# 4. Calculate word frequency
def word_frequency(text: str) -> dict[str, int]:

    words = _get_words(text)

    frequency = {}

    # Count occurrences of each word
    for word in words:

        frequency[word] = frequency.get(word, 0) + 1

    return frequency


# Helper function: Find the most common word
def _find_most_common(
    frequency: dict[str, int]
) -> tuple[str, int]:

    most_common = ""
    highest_count = 0

    for word, count in frequency.items():

        if count > highest_count:
            most_common = word
            highest_count = count

    return most_common, highest_count


# 5. Find the most frequently used word
def most_common_word(text: str) -> tuple[str, int]:

    frequency = word_frequency(text)

    return _find_most_common(frequency)


# 6. Generate complete analysis report
def generate_report(text: str) -> None:

    # Handle empty input
    if not text.strip():
        print("\nNo text available for analysis.")
        return

    # Calculate statistics
    characters = count_characters(text)
    words = count_words(text)
    sentences = count_sentences(text)

    frequency = word_frequency(text)

    common_word, common_count = _find_most_common(frequency)

    # Display report heading
    print("\n" + "=" * 40)
    print("       TEXT ANALYSIS REPORT")
    print("=" * 40)

    # Overall summary
    print("\nOVERALL SUMMARY")

    print(f"Total Characters: {characters}")
    print(f"Total Words: {words}")
    print(f"Total Sentences: {sentences}")

    # Display word frequency
    print("\nWORD FREQUENCY")
    print("-" * 40)

    for word, count in frequency.items():
        print(f"{word:<15}: {count}")

    # Display most common word
    print("\nMOST COMMON WORD")
    print("-" * 40)

    print(f"Word: {common_word or 'None'}")
    print(f"Frequency: {common_count}")

    print("\n" + "=" * 40)


# Application entry point
if __name__ == "__main__":

    paragraph = """
    Python is easy. Python is powerful.
    I love Python.
    """

    generate_report(paragraph)

