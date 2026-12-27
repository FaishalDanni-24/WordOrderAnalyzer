# WordOrderAnalyzer

## Description

**WordOrderAnalyzer** (Shortened to **WOA**) is a python package that allows user to analyze the word order in a text. There are two classes available: `WOA` & `EfficientWOA`.

This package is developed using only the built-in python library. So there are no external dependencies to get this program working.

## Relevant QA

### How it works?

When instantiated, **WOA** will first set the `tokenPattern` and `reverse` parameter based on the argument you've passed (it's has a default).

After feeding a text data **(specifically a `str` data type)** through the `fit()` method. It will then create two temporary data collections (`tokenizedTextList`, `uniqueToken`) and three instance attribute data collections (`index2Token`, `token2Index`, `adjacencyMatrix`).

`tokenizedTextList` is a list containing all of the splitted token. It is used only once during the creation of `adjacencyMatrix`. `uniqueToken` is a sorted list of all the unique token found from the string. It is also used only once when creating the `index2Token` and `token2Index`. Both `index2Token` and `token2Index` contain the  key value pairs of each other and it is used internally for encoding and decoding.

After that, it will use these collections to analyze each token and it's next token based on the rule you gave on the whole text. Creating a directed graph (digraph) represented by a 2D `n x n adjacencyMatrix` for each word order connections.

*Note: `n` refers to the amount of `uniqueToken` in the data.*

The method `sample()` works by using the `startToken` you've passed to find the next possible token. To ensure the output is more varied, python `random` module is used. If you need to lock and ensure repeatable output, you can pass any valid seed value to the `randomSeed` parameter. There's also the parameter `weighted`, which if set to `True`. It will use the actual weight found on the `adjacencyMatrix` to get a more similar sampling distribution from the training data. All of this process is then repeated until one of the condition below is triggered:

1. No valid token found for the next one.
2. The limit `maxToken` parameter has been reached by the sampling.

*Note: `startToken` must be a valid token, i.e. the token must exists in both the `index2Token` and `token2Index`*

### Does it only work on English Words?

Nope, although it is outside of the intended scope. You can adjust both the `tokenPattern` and `reverse` argument when instantiating a **WOA** to fit whatever language you intend to analyze. Feel free to test them out!

As an example, for a char level with a reverse order analysis. You can set the argument `tokenPattern=r'\w'` and `reverse=True` when instantiating it.

### How long does it ran?

I can't determine the exact value. But from my testing of various texts, i've found that when the total token found on the string is less than or around 20000 with the amount of `uniqueToken` also less than or around 2000, then it will take a less than 1 second for both fit and sample to be finished.

*Note: In some cases, the total time for sampling can take longer than fitting, especially when the `maxToken` is almost or larger than the size of `uniqueToken`.*

**TL;DR:** In general, both method `fit()` and `sample()` are really fast.

### Can i contribute?

Yes, you absolutely can. Although due to the small scale of the project, it will not be maintained actively by me. But, if you've found bugs or improvements that i can fix or implement, feel free to create an issue on my repository page!

## Getting started

1. Ensure your python version is above or equal the requirement listed on the PyPI page.
2. The installation process is really simple, all you need to do is:

    ```
    pip install WordOrderAnalyzer
    ```

3. After installing it, you can immediately try it with the example code below:
    ```
    from WordOrderAnalyzer import WOA

    example_text = "Is she great? She is great."

    woa = WOA(tokenPattern=r'\w+',
                reverse=False).fit(text=example_text, log=True)

    print("="*50, "WOA Results", "="*50)
    print(f"Original Text: {example_text}")
    print(f"Token Pattern: {woa.getTokenPattern()}")
    print(f"Token Pattern: {woa.isReversed()}")
    print(f"Token Pattern: {woa.isFit()}")
    print(f"Index to Token: {woa.index2Token}")
    print(f"Token to Index: {woa.token2Index}")
    print(f"Adjacency Matrix: {woa.adjacencyMatrix}")
    print(
        f'Sample Generated: {woa.sample(startToken="is", maxToken=3, randomSeed=100, combine=" ", weighted=False)}')
    ```

4. Alternatively, you can also try the example code below:
    ```
    
    ```

## Developer Details

This is a personal project of mine, developed by Faishal Danni (Github Username: FaishalDanni-24)

If you have any question, you may contact me through email.

### AI Use Disclosure
This project was developed by a real human (from idea to testing) without the assistance of any AI Coding tools.
