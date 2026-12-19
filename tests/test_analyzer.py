import unittest
from WordOrderAnalyzer import WOA

text_to_test = "Is she great? She is great."
reversed_text_to_test = ".taerg si ehS ?taerg ehs si"


class TestAnalyzer(unittest.TestCase):
    def test_fit_working(self):
        analyzer = WOA().fit(text_to_test)
        self.assertEqual(analyzer.isFitted, True)
        self.assertEqual(analyzer.index2Token, {
                         '0': 'great', '1': 'is', '2': 'she'})
        self.assertEqual(analyzer.token2Index, {'great': 0, 'is': 1, 'she': 2})
        self.assertEqual(analyzer.adjacencyMatrix, [
                         [0, 0, 1], [1, 0, 1], [1, 1, 0]])

        # Print fit results for manual evaluation
        print("="*20, "WOA Test Fit", "="*20)
        print(f"Original Text: {text_to_test}")
        print(f"Index to Token: {analyzer.index2Token}")
        print(f"Token to Index: {analyzer.token2Index}")
        print(f"Adjacency Matrix: {analyzer.adjacencyMatrix}")

    def test_sample_fail_when_isfit_false(self):
        analyzer = WOA()
        sample_output = analyzer.sample("She", 3)
        self.assertIsNone(sample_output)

    def test_sample_working(self):
        analyzer = WOA().fit(text_to_test)
        sample_output = analyzer.sample("She", 3)
        self.assertIsNotNone(sample_output)

        # Print sample for manual evaluation
        print("="*20, "WOA Test Sample", "="*20)
        print(f'Sample Generated: {sample_output}')

    def test_reverse_fit_working(self):
        analyzer = WOA(reverse=True).fit(reversed_text_to_test)
        self.assertEqual(analyzer.isFitted, True)
        self.assertEqual(analyzer.index2Token, {
            '0': 'ehs', '1': 'si', '2': 'taerg'})
        self.assertEqual(analyzer.token2Index, {'ehs': 0, 'si': 1, 'taerg': 2})
        self.assertEqual(analyzer.adjacencyMatrix, [
            [0, 1, 1], [1, 0, 1], [1, 0, 0]])

        # Print fit results for manual evaluation
        print("="*20, "WOA Test Fit (Reversed)", "="*20)
        print(f"Original Text: {text_to_test}")
        print(f"Index to Token: {analyzer.index2Token}")
        print(f"Token to Index: {analyzer.token2Index}")
        print(f"Adjacency Matrix: {analyzer.adjacencyMatrix}")

    def test_reverse_sample_working(self):
        analyzer = WOA(reverse=True).fit(reversed_text_to_test)
        sample_output = analyzer.sample("Ehs", 3)
        self.assertIsNotNone(sample_output)

        # Print sample for manual evaluation
        print("="*20, "WOA Test Sample (Reversed)", "="*20)
        print(f'Sample Generated: {sample_output}')


if __name__ == '__main__':
    unittest.main()
