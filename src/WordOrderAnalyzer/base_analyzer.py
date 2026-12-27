import random


class BaseWOA():
    """
    # Base Word Order Analyzer (BaseWOA)
    This is the parent class for WOA classes, common attributes and methods were inherited from here.
    Implementation itself was done exclusively on the inherited classes.
    BaseWOA(tokenPattern, reverse)

    Default parameters:
        - tokenPattern='\\w+'
        - reverse=False

    ## Attributes:
        - tokenPattern | Regex pattern to split a string into multiple separate tokens
        - reverse | Order of reading the string (left to right or right to left)
        - isFitted | Indicator of a fitted WOA instance

    ## Methods:
        - getTokenPattern() | Return a value of the instantiated token pattern
        - isReversed() | Return a boolean value of the instantiated reverse
        - isFitted() | Return a boolean fit status of the instance
        - fit() | Fit the analyzer to the string data
        - sample() | Generate random sentence
    """

    # Init method
    def __init__(self, tokenPattern=r'\w+', reverse=False):
        # Backwards compatibility (Deprecated)
        self.tokenPattern = tokenPattern
        self.reverse = reverse
        self.isFitted = False

        # The new one, used internally
        self._tokenPattern = tokenPattern
        self._reverse = reverse
        self._setFit(False)

    # Encap methods
    def getTokenPattern(self):
        return self._tokenPattern

    def isReversed(self):
        return self._reverse

    def isFit(self):
        return self._isFitted

    def _setFit(self, value):
        self._isFitted = value

    # Public methods (Polymorphism)
    def fit(self):
        self._setFit(True)
        print("Model is Fitted!")

        return self

    def sample(self):
        if self.isFit() is False:
            return None

        output = "SAMPLE"
        print(output)

        return output
