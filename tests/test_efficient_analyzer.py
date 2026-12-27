import unittest
from WordOrderAnalyzer import EfficientWOA


text_to_test = "Is she great? She is great."
reversed_text_to_test = ".taerg si ehS ?taerg ehs si"
weighted_text_to_test = "Everything is bad... it is bad right? Please don't tell me that this is good."
reversed_weighted_text_to_test = ".doog si siht taht em llet t'nod esaelP ?thgir dab si ti ...dab si gnihtyrevE"


class TestEfficientAnalyzer(unittest.TestCase):
    # TODO: Change these tests when finished the EfficientWOA implementation
    def test_fit_working(self):
        analyzer = EfficientWOA().fit(text_to_test)
        self.assertEqual(first=analyzer.getTokenPattern(), second=r'\w+')
        self.assertEqual(first=analyzer.isReversed(), second=False)
        self.assertEqual(first=analyzer.isFit(), second=True)
        self.assertEqual(first=analyzer.adjacencyTable, second={'great': {'she': 1}, 'is': {
                         'great': 1, 'she': 1}, 'she': {'great': 1, 'is': 1}})

        # Print fit results for manual evaluation
        print("="*20, "EfficientWOA Test Fit", "="*20)
        print(f"Original Text: {text_to_test}")
        print(f"Adjacency Table: {analyzer.adjacencyTable}")

    def test_sample_fail_when_isfit_false(self):
        analyzer = EfficientWOA()
        sample_output = analyzer.sample(startToken="She", maxToken=3)
        self.assertIsNone(obj=sample_output)

    def test_sample_working(self):
        analyzer = EfficientWOA().fit(text=text_to_test)
        sample_output = analyzer.sample(startToken="She", maxToken=3)
        self.assertIsNotNone(obj=sample_output)

        # Print sample for manual evaluation
        print("="*20, "EfficientWOA Test Sample", "="*20)
        print(f'Sample Generated: {sample_output}')

    def test_weighted_sample_working(self):
        analyzer = EfficientWOA().fit(text=weighted_text_to_test)
        sample_output = analyzer.sample(
            startToken="is", maxToken=20, weighted=True)
        self.assertIsNotNone(obj=sample_output)

        # Print sample for manual evaluation
        print("="*20, "EfficientWOA Test Sample (Weighted)", "="*20)
        print(f'Sample Generated: {sample_output}')

    def test_reverse_fit_working(self):
        analyzer = EfficientWOA(reverse=True).fit(text=reversed_text_to_test)
        self.assertEqual(first=analyzer.getTokenPattern(), second='\w+')
        self.assertEqual(first=analyzer.isReversed(), second=True)
        self.assertEqual(first=analyzer.isFit(), second=True)
        self.assertEqual(first=analyzer.adjacencyTable, second={'ehs': {
                         'si': 1, 'taerg': 1}, 'si': {'ehs': 1, 'taerg': 1}, 'taerg': {'ehs': 1}})

        # Print fit results for manual evaluation
        print("="*20, "EfficientWOA Test Fit (Reversed)", "="*20)
        print(f"Original Text: {text_to_test}")
        print(f"Adjacency Matrix: {analyzer.adjacencyTable}")

    def test_reverse_sample_working(self):
        analyzer = EfficientWOA(reverse=True).fit(text=reversed_text_to_test)
        sample_output = analyzer.sample("Ehs", 3)
        self.assertIsNotNone(obj=sample_output)

        # Print sample for manual evaluation
        print("="*20, "EfficientWOA Test Sample (Reversed)", "="*20)
        print(f'Sample Generated: {sample_output}')

    def test_reverse_weighted_sample_working(self):
        analyzer = EfficientWOA(reverse=True).fit(
            text=reversed_weighted_text_to_test)
        sample_output = analyzer.sample(
            startToken="si", maxToken=20, weighted=True)
        self.assertIsNotNone(obj=sample_output)

        # Print fit and sample for manual evaluation
        print("="*20, "EfficientWOA Test Sample (Reversed & Weighted)", "="*20)
        print(f'Sample Generated: {sample_output}')

    def test_example_code(self):
        from WordOrderAnalyzer import EfficientWOA

        example_text = "Is she great? She is great."

        woa = EfficientWOA(tokenPattern=r'\w+',
                           reverse=False).fit(text=example_text, log=True)

        print("="*50, "WOA Results", "="*50)
        print(f"Original Text: {example_text}")
        print(f"Token Pattern: {woa.getTokenPattern()}")
        print(f"Token Pattern: {woa.isReversed()}")
        print(f"Token Pattern: {woa.isFit()}")
        print(f"Index to Token: {woa.adjacencyTable}")
        print(
            f'Sample Generated: {woa.sample(startToken="is", maxToken=3, randomSeed=100, combine=" ", weighted=False)}')


if __name__ == '__main__':
    unittest.main()
