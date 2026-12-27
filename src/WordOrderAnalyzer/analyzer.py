import random
from WordOrderAnalyzer import base_analyzer
from WordOrderAnalyzer import utils


class WOA(base_analyzer.BaseWOA):
    """
    # Word Order Analyzer (WOA)
    Analyze a string of text while preserving the exact order of each word using adjacencyMatrix.
    For large text data, you can use EfficientWOA.
    WOA(tokenPattern, reverse)

    Default parameters:
        - tokenPattern='\\w+'
        - reverse=False

    ## Attributes:
        - tokenPattern | Regex pattern to split a string into multiple separate tokens
        - reverse | Order of reading the string (left to right or right to left)
        - isFitted | Indicator of a fitted WOA instance
        - index2Token | Dict containing the string and index for fast access token
        - token2Index | Dict containing the string and token for fast access index
        - adjacencyMatrix | 2D array for containing the relation matrix

    ## Methods:
        - getTokenPattern() | Return a value of the instantiated token pattern
        - isReversed() | Return a boolean value of the instantiated reverse
        - isFitted() | Return a boolean fit status of the instance
        - fit(text, log) | Fit the analyzer to the string data
            Default:
                - log=False
        - sample(startToken, maxToken, randomSeed, combine, weighted) | Generate random sentence 
            Default:
                - randomSeed=None
                - combine=" "
                - weighted=False
    """

    # Init method
    def __init__(self, tokenPattern=r'\w+', reverse=False):
        super().__init__(tokenPattern, reverse)

    # Util methods (only for this class)
    def _getAdjacencyMatrix(self, uniqueToken, tokenizedTextList):
        # Create empty matrix
        token_size = len(uniqueToken)
        adjMat = [[0 for _ in range(token_size)] for _ in range(token_size)]

        # Read the Text and automatically fill the value based on these rules
        # 0: if no word A didn't happen before word B or vice versa
        # +1: if word A did happen before word B or vice versa
        if self._reverse:
            for text_index in range(len(tokenizedTextList)-1, 0, -1):
                # Get the token_index and add to the matrix
                token_index_curr = self.token2Index[tokenizedTextList[text_index]]
                token_index_m1 = self.token2Index[tokenizedTextList[text_index-1]]
                adjMat[token_index_curr][token_index_m1] += 1
        else:
            for text_index in range(0, len(tokenizedTextList)-1, 1):
                # Get the token_index and add to the matrix
                token_index_curr = self.token2Index[tokenizedTextList[text_index]]
                token_index_p1 = self.token2Index[tokenizedTextList[text_index+1]]
                adjMat[token_index_curr][token_index_p1] += 1

        return adjMat

    def _getValidTokenIndex(self, currTokenIndex):
        validTokenIndex = []  # Empty the index array for the next one
        for i in range(len(self.adjacencyMatrix[currTokenIndex])):
            if self.adjacencyMatrix[currTokenIndex][i] > 0:
                validTokenIndex.append(i)
            else:
                continue

        return validTokenIndex

    def _getTokenWeight(self, currTokenIndex, validTokenIndex):
        tokenWeight = [self.adjacencyMatrix[currTokenIndex][_]
                       for _ in validTokenIndex]

        return tokenWeight

    def _selectNewToken(self, currTokenIndex, validTokenIndex, weighted):
        if weighted is True:
            tokenWeight = self._getTokenWeight(
                currTokenIndex=currTokenIndex, validTokenIndex=validTokenIndex)
            newTokenIndex = random.choices(
                population=validTokenIndex, weights=tokenWeight, k=len(validTokenIndex))
            newTokenIndex = newTokenIndex[0]
            newToken = self.index2Token[str(newTokenIndex)]
        else:
            newTokenIndex = random.choice(seq=validTokenIndex)
            newToken = self.index2Token[str(newTokenIndex)]

        return newTokenIndex, newToken

    # Public methods (Method Overriding)
    def fit(self, text, log=False):
        # Process the text data
        lowerText = utils.lowercase(text=text)
        tokenizedTextList = utils.splitToken(
            tokenPattern=self.tokenPattern, text=lowerText)
        uniqueToken = utils.getUniqueToken(tokenizedTextList=tokenizedTextList)

        # Create index2Token, token2Index, and adjacencyMatrix
        self.index2Token = utils.getIndex2Token(uniqueToken=uniqueToken)
        self.token2Index = utils.getToken2Index(uniqueToken=uniqueToken)
        self.adjacencyMatrix = self._getAdjacencyMatrix(
            uniqueToken=uniqueToken, tokenizedTextList=tokenizedTextList)

        # Set isFitted to true
        self._setFit(True)

        # Display the fitting results
        if log is True:
            print("="*20, "Statistics", "="*20)
            print(f"Total token trained on: {len(tokenizedTextList)}")
            print(f"Total unique token: {len(uniqueToken)}")

        return self

    def sample(self, startToken, maxToken, randomSeed=None, combine=" ", weighted=False):
        # Check whether the analyzer instance has been fitted or not
        if self.isFit() is False:
            return None

        # Random or not?
        random.seed(a=randomSeed)

        # Create the first token
        currToken = utils.lowercase(startToken)
        currTokenIndex = self.token2Index[currToken]
        generatedSample = ["" for _ in range(maxToken)]

        # Find the new token
        if self._reverse:
            generatedSample[maxToken-1] = currToken
            stringIndex = maxToken - 2
            while stringIndex > -1:
                validTokenIndex = self._getValidTokenIndex(
                    currTokenIndex=currTokenIndex)

                # Write the new token
                if len(validTokenIndex) > 0:
                    newTokenIndex, newToken = self._selectNewToken(currTokenIndex=currTokenIndex,
                                                                   validTokenIndex=validTokenIndex, weighted=weighted)
                    # Add new one
                    generatedSample[stringIndex] = newToken

                    # Update the index to the generated string and current sampled token
                    stringIndex -= 1
                    currTokenIndex = newTokenIndex
                    currToken = newToken
                else:
                    break
        else:
            generatedSample[0] = currToken
            stringIndex = 1
            while stringIndex < maxToken:
                validTokenIndex = self._getValidTokenIndex(
                    currTokenIndex=currTokenIndex)

                # Write the new token
                if len(validTokenIndex) > 0:
                    newTokenIndex, newToken = self._selectNewToken(currTokenIndex=currTokenIndex,
                                                                   validTokenIndex=validTokenIndex, weighted=weighted)
                    # Add new one
                    generatedSample[stringIndex] = newToken

                    # Update the index to the generated string and current sampled token
                    stringIndex += 1
                    currTokenIndex = newTokenIndex
                    currToken = newToken
                else:
                    break

        return combine.join(generatedSample)
