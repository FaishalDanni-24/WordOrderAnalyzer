# WordOrderAnalyzer

**WordOrderAnalyzer** (Shortened to **WOA**) is a package containing a python script that allows user to analyze the word ordering in a text data.

This package is developed using only the built-in python library. So there are no external dependencies to get this program working.

## Relevant QA:

### How it works?

When you feed a text data **(currently only supported a string data type)**. **WOA** will first create three data collections (uniqueToken, index2Token, token2Index). 

After that, it will use these collections to analyze each token and it's next token based on the rule you gave (You can keep the original or modify it accordingly using regex) on the whole text. Creating a 2D `n x n` adjacency Matrix for each word order connections (Note: `n` refers to the amount of token in the data).

### Does it only work on English Words?

Nope, although outside of the scope. You can adjust both the tokenPattern and reverse argument when instantiating a WOA to fit whatever language you intend to analyze.

As example: `tokenPattern = r"\w"` and `reverse=True` for a char level with a reverse order analysis.

### Can i contribute?

Yes, you can. Although due to the small scale of the project, it will not be maintained actively. But, feel free to create an issue if you've found bugs or improvements i can fix or implement!

## Installation

The installation process is really simple, all you need to do is:

```
pip install WordOrderAnalyzer@git+https://github.com/FaishalDanni-24/WordOrderAnalyzer
```

After installing, feel free to test it with the code below:
```
from WordOrderAnalyzer import WOA

example_text = "Is she great? She is great."

woa = WOA().fit(example_text)

print("="*50, "WOA Test", "="*50)
print(f"Original Text: {example_text}")
print(f"Index to Token: {woa.index2Token}")
print(f"Token to Index: {woa.token2Index}")
print(f"Adjacency Matrix: {woa.adjacencyMatrix}")
print(f'Sample Generated: {woa.sample(startToken="is", maxToken=3, randomSeed=100, reverse=False, combine=" ")}')
```

## Developer Details

This is a personal project of mine, developed by Faishal Danni (Github Username: FaishalDanni-24)

### AI Use Disclosure
This project was developed by a human (from idea to testing) without the assistance of any AI Coding tools.