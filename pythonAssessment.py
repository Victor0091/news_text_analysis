"""
pythonAssessment.py

A text analysis program that performs various operations on a news article.

Author: Your Name
Date: YYYY-MM-DD
"""

import string
from collections import Counter




def read_file(file_path):
    """
    Reads the contents of a text file and returns it as a string.
    """
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            return file.read()
    except FileNotFoundError:
        print("Error: File not found.")
        return ""




def count_specific_word(text, search_word):
    """
    Counts occurrences of a specific word in text.
    Case-insensitive.
    Returns integer count.
    """
    if not text or not search_word:
        return 0

    
    text = text.lower()
    search_word = search_word.lower()

    words = text.split()
    count = sum(1 for word in words if word.strip(string.punctuation) == search_word)

    return count


def identify_most_common_word(text):
    """
    Returns the most common word in the text.
    Returns None if text is empty.
    """
    if not text.strip():
        return None

    
    translator = str.maketrans("", "", string.punctuation)
    cleaned_text = text.translate(translator).lower()
    words = cleaned_text.split()

    if not words:
        return None

    word_counts = Counter(words)
    most_common_word = word_counts.most_common(1)[0][0]

    return most_common_word


def calculate_average_word_length(text):
    """
    Calculates average word length excluding punctuation.
    Returns float.
    Returns 0 for empty string.
    """
    if not text.strip():
        return 0

    translator = str.maketrans("", "", string.punctuation)
    cleaned_text = text.translate(translator)
    words = cleaned_text.split()

    if not words:
        return 0

    total_length = sum(len(word) for word in words)
    average = total_length / len(words)

    return round(average, 2)


def count_paragraphs(text):
    """
    Counts number of paragraphs based on empty lines.
    Returns integer.
    Returns 1 for empty string.
    """
    if not text.strip():
        return 1

    paragraphs = [p for p in text.split("\n\n") if p.strip()]
    return len(paragraphs)


def count_sentences(text):
    """
    Counts sentences based on '.', '!', '?'.
    Returns integer.
    Returns 1 for empty string.
    """
    if not text.strip():
        return 1

    sentence_count = 0
    for char in text:
        if char in ".!?":
            sentence_count += 1

    return sentence_count




def main():
    print("\n===== NEWS ARTICLE TEXT ANALYSIS =====\n")

    file_path = "news_article.txt"
    text = read_file(file_path)

    if not text:
        print("No content available for analysis.")
        return

    print("Article successfully loaded.\n")

    
    search_word = input("Enter a word to count: ")
    word_count = count_specific_word(text, search_word)
    print(f"\nThe word '{search_word}' appears {word_count} times.\n")

    
    most_common = identify_most_common_word(text)
    print(f"Most common word: {most_common}\n")

    
    average_length = calculate_average_word_length(text)
    print(f"Average word length: {average_length}\n")

    
    paragraph_count = count_paragraphs(text)
    print(f"Number of paragraphs: {paragraph_count}\n")


    sentence_count = count_sentences(text)
    print(f"Number of sentences: {sentence_count}\n")

    print("===== END OF ANALYSIS =====\n")


if __name__ == "__main__":
    main()