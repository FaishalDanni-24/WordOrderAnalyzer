import unittest
from WordOrderAnalyzer import WOA

text_to_test = "Is she great? She is great."

class TestAnalyzer(unittest.TestCase):
    def test_fit_working(self):
        analyzer = WOA().fit(text_to_test)
        self.assertEqual(analyzer.isFitted, True)
        self.assertIsNotNone(analyzer.index2Token)
        self.assertIsNotNone(analyzer.token2Index)
        self.assertIsNotNone(analyzer.adjacencyMatrix)

    def test_sample_working(self):
        analyzer = WOA().fit(text_to_test)
        self.assertIsNotNone(analyzer.sample("She", 3))


if __name__ == '__main__':
    unittest.main()