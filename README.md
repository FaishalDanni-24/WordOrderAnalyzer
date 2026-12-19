# WordOrderAnalyzer

## Description

**WordOrderAnalyzer** (Shortened to **WOA**) is a package containing a python script that allows user to analyze the word ordering in a text data.

This package is developed using only the built-in python library. So there are no external dependencies to get this program working.

## Relevant QA

### How it works?

When you feed a text data **(specifically a `str` data type)**. When instantiated, **WOA** will first set the `tokenPattern` and `reverse` parameter based ont he argument (it's modifiable and has default too). 

Then it create three data collections (`uniqueToken`, `index2Token`, `token2Index`). `uniqueToken` contain sorted list of all the token from the sring. It is temporarily created for `index2Token` and `token2Index` creation.

After that, it will use these collections to analyze each token and it's next token based on the rule you gave on the whole text. Creating a 2D `n x n` `adjacencyMatrix` for each word order connections (Note: `n` refers to the amount of token in the data).

The sampling works by using the `startToken` you've given (Note: It must be a valid token, i.e. exists in the index2Token or token2Index) to find the next possible token. There's also the parameter `weighted`, which if set to `True`, it will use the actual weight found on the `adjacencyMatrix` to get a more accurate distribution from the training data. All of this process is then repeated until one of this condition is triggered:

1. No valid token found for the next one.
2. The limit `maxToken` parameter has been reached by the sampling.

### Does it only work on English Words?

Nope, although outside of the scope. You can adjust both the tokenPattern and reverse argument when instantiating a WOA to fit whatever language you intend to analyze.

As example: `tokenPattern = r"\w"` and `reverse=True` for a char level with a reverse order analysis.

## How long does it ran?

Based on my personal testing of various text, i can't determine the exact value. But in general:

When the token on the string is less than or around 20000 with the `uniqueToken` count also less than or around 2000, then it will take a less than 1 secon* to both fit and sample.

Note: sampling can take longer than fitting, if the `maxToken` is almost or larger than the size of `uniqueToken`.

TL;DR: In general, it's really fast.

### Can i contribute?

Yes, you absolutely can. Although due to the small scale of the project, it will not be maintained actively by me. But, feel free to create an issue on my repository page if you've found bugs or improvements that i can fix or implement!

## Installation

The installation process is really simple, all you need to do is:

```
pip install WordOrderAnalyzer
```

After installing, feel free to test it with the code below:
```
from WordOrderAnalyzer import WOA

example_text = "Is she great? She is great."

woa = WOA(tokenPattern=r'\w+', reverse=False).fit(text=example_text, log=True)

print("="*50, "WOA Results", "="*50)
print(f"Original Text: {example_text}")
print(f"Index to Token: {woa.index2Token}")
print(f"Token to Index: {woa.token2Index}")
print(f"Adjacency Matrix: {woa.adjacencyMatrix}")
print(f'Sample Generated: {woa.sample(startToken="is", maxToken=3, randomSeed=100, combine=" ", weighted=False)}')
```

## Developer Details

This is a personal project of mine, developed by Faishal Danni (Github Username: FaishalDanni-24)

### AI Use Disclosure
This project was developed by a human (from idea to testing) without the assistance of any AI Coding tools.
