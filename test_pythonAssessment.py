"""
Unit tests for pythonAssessment.py

Run tests with:
python -m unittest test_pythonAssessment.py
"""

import unittest
from pythonAssessment import (
    count_specific_word,
    identify_most_common_word,
    calculate_average_word_length,
    count_paragraphs,
    count_sentences
)


class TestTextAnalysis(unittest.TestCase):

    def setUp(self):
        """Sample text used for testing"""
        self.sample_text = (
            "AI is powerful. AI is growing fast!\n\n"
            "Machine learning is part of AI?"
        )
        self.empty_text = ""


    # ==========================
    # count_specific_word Tests
    # ==========================

    def test_count_specific_word_normal(self):
        self.assertEqual(count_specific_word(self.sample_text, "AI"), 3)

    def test_count_specific_word_case_insensitive(self):
        self.assertEqual(count_specific_word(self.sample_text, "ai"), 3)

    def test_count_specific_word_not_found(self):
        self.assertEqual(count_specific_word(self.sample_text, "python"), 0)

    def test_count_specific_word_empty_text(self):
        self.assertEqual(count_specific_word(self.empty_text, "AI"), 0)


    # ==========================
    # identify_most_common_word Tests
    # ==========================

    def test_identify_most_common_word_normal(self):
        self.assertEqual(identify_most_common_word(self.sample_text), "ai")

    def test_identify_most_common_word_empty(self):
        self.assertIsNone(identify_most_common_word(self.empty_text))


    # ==========================
    # calculate_average_word_length Tests
    # ==========================

    def test_average_word_length_normal(self):
        result = calculate_average_word_length(self.sample_text)
        self.assertTrue(result > 0)

    def test_average_word_length_empty(self):
        self.assertEqual(calculate_average_word_length(self.empty_text), 0)


    # ==========================
    # count_paragraphs Tests
    # ==========================

    def test_count_paragraphs_normal(self):
        self.assertEqual(count_paragraphs(self.sample_text), 2)

    def test_count_paragraphs_empty(self):
        self.assertEqual(count_paragraphs(self.empty_text), 1)


    # ==========================
    # count_sentences Tests
    # ==========================

    def test_count_sentences_normal(self):
        self.assertEqual(count_sentences(self.sample_text), 3)

    def test_count_sentences_empty(self):
        self.assertEqual(count_sentences(self.empty_text), 1)


if __name__ == "__main__":
    unittest.main()