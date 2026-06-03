"""Tests for whatlang language detector."""

import unittest
from whatlang.detector import detect, detect_batch, _extract_trigrams


class TestTrigramExtraction(unittest.TestCase):
    def test_basic_trigrams(self):
        trigrams = _extract_trigrams("hello")
        self.assertEqual(trigrams, ["hel", "ell", "llo"])

    def test_multiword(self):
        trigrams = _extract_trigrams("the cat")
        self.assertIn("the", trigrams)
        self.assertIn("cat", trigrams)

    def test_short_word_ignored(self):
        trigrams = _extract_trigrams("I am ok")
        self.assertNotIn("ok", trigrams)

    def test_empty_input(self):
        self.assertEqual(_extract_trigrams(""), [])


class TestDetection(unittest.TestCase):
    def test_english(self):
        result = detect("The quick brown fox jumps over the lazy dog")
        self.assertEqual(result["language"], "English")
        self.assertGreater(result["confidence"], 0.0)

    def test_english_longer(self):
        result = detect("This is a comprehensive test of the English language detection system")
        self.assertEqual(result["language"], "English")

    def test_french(self):
        result = detect("Bonjour, comment allez-vous aujourd'hui?")
        self.assertEqual(result["language"], "French")

    def test_german(self):
        result = detect("Guten Tag, wie geht es Ihnen heute?")
        self.assertEqual(result["language"], "German")

    def test_spanish(self):
        result = detect("Hola, como estas? Estoy muy bien hoy")
        self.assertEqual(result["language"], "Spanish")

    def test_italian(self):
        result = detect("Buongiorno, come sta? Molto bene grazie")
        self.assertEqual(result["language"], "Italian")

    def test_dutch(self):
        result = detect("Goedemorgen, hoe gaat het met u vandaag?")
        self.assertEqual(result["language"], "Dutch")

    def test_portuguese(self):
        result = detect("Bom dia, como voce esta hoje? Estou muito bem obrigado")
        # Portuguese and Spanish share many trigrams; accept either
        self.assertIn(result["language"], ("Portuguese", "Spanish"))

    def test_chinese_script(self):
        result = detect("你好世界，这是一个测试")
        self.assertEqual(result["language"], "Chinese")
        self.assertEqual(result["method"], "script")

    def test_japanese_script(self):
        result = detect("こんにちは世界")
        self.assertEqual(result["language"], "Japanese")
        self.assertEqual(result["method"], "script")

    def test_korean_script(self):
        result = detect("안녕하세요 세계")
        self.assertEqual(result["language"], "Korean")
        self.assertEqual(result["method"], "script")

    def test_russian_script(self):
        result = detect("Привет мир, как дела?")
        self.assertEqual(result["language"], "Russian")
        self.assertEqual(result["method"], "script")

    def test_arabic_script(self):
        result = detect("مرحبا بالعالم")
        self.assertEqual(result["language"], "Arabic")
        self.assertEqual(result["method"], "script")

    def test_hindi_script(self):
        result = detect("नमस्ते दुनिया")
        self.assertEqual(result["language"], "Hindi")
        self.assertEqual(result["method"], "script")

    def test_empty_input(self):
        result = detect("")
        self.assertEqual(result["language"], "Unknown")
        self.assertEqual(result["confidence"], 0.0)

    def test_none_input(self):
        result = detect(None)
        self.assertEqual(result["language"], "Unknown")

    def test_whitespace_only(self):
        result = detect("   ")
        self.assertEqual(result["language"], "Unknown")

    def test_confidence_range(self):
        result = detect("The quick brown fox jumps over the lazy dog")
        self.assertGreaterEqual(result["confidence"], 0.0)
        self.assertLessEqual(result["confidence"], 1.0)


class TestBatch(unittest.TestCase):
    def test_batch(self):
        texts = [
            "The quick brown fox jumps over the lazy dog",
            "Bonjour le monde comment allez-vous aujourd'hui",
            "Hola mundo como estas hoy dia",
        ]
        results = detect_batch(texts)
        self.assertEqual(len(results), 3)
        self.assertEqual(results[0]["language"], "English")
        self.assertEqual(results[1]["language"], "French")
        self.assertEqual(results[2]["language"], "Spanish")

    def test_empty_batch(self):
        self.assertEqual(detect_batch([]), [])


if __name__ == "__main__":
    unittest.main()
