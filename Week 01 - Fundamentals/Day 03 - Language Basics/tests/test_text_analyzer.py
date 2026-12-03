
from src.text_analyzer import (
    count_characters,
    count_words,
    count_sentences,
    word_frequency,
    most_common_word
)


# Test 1: Character counter
def test_count_characters():
    assert count_characters("python") == 6


# Test 2: Word counter
def test_count_words():
    assert count_words("python is easy to learn") == 5


# Test 3: Sentence counter
def test_count_sentences():
    text = "Python is easy. I love coding! Do you?"

    assert count_sentences(text) == 3


# Test 4: Word frequency
def test_word_frequency():
    text = "Python is easy. python is powerful."

    result = word_frequency(text)

    assert result["python"] == 2
    assert result["is"] == 2
    assert result["easy"] == 1
    assert result["powerful"] == 1


# Test 5: Most common word
def test_most_common_word():
    text = "python is easy. python is powerful. i love python."

    word, count = most_common_word(text)

    assert word == "python"
    assert count == 3


# Test 6: Empty string
def test_empty_string():
    assert count_characters("") == 0
    assert count_words("") == 0
    assert count_sentences("") == 0
    assert word_frequency("") == {}
    assert most_common_word("") == ("", 0)


# Test 7: Punctuation only
def test_punctuation_only():
    assert count_words("!!! ??? ...") == 0
    assert word_frequency("!!! ??? ...") == {}


# Test 8: Case insensitivity
def test_case_insensitivity():
    result = word_frequency("Python python PYTHON")

    assert result["python"] == 3


# Test 9: Punctuation between words
def test_punctuation_handling():
    result = word_frequency("Python,easy.python!")

    assert result["python"] == 2
    assert result["easy"] == 1

