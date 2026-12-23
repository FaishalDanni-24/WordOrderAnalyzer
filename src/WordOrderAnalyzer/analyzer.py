import random
import re


class WOA():
    """
    # WORD ORDER ANALYZER (WOA)
    Analyze a string of text while preserving the exact order of each word.
    WordOrderAnalyzer(tokenPattern, reverse)

    Default parameters:
        - tokenPattern='\\w+'
        - reverse=False

    ## Parameters:
        - tokenPattern | regex pattern to split a string into multiple separate tokens
        - reverse | order of reading the string (left to right or right to left)
        - isFitted | indicator of a fitted WOA instance

    ## Attributes (Deprecated, they are all intended to be replaced by adjacencyTable):
        - index2Token | dict containing the string and index for fast access token
        - token2Index | dict containing the string and token for fast access index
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

    # Util methods
    def _lowercase(self, text):
        return text.lower()

    def _splitText(self, text):
        tokenizedTextList = re.findall(pattern=self._tokenPattern, string=text)
        return tokenizedTextList

    def _getUniqueToken(self, tokenizedTextList):
        uT = list(set(tokenizedTextList))
        uT.sort(reverse=False)
        return uT

    def _getIndex2Token(self, uniqueToken):
        return {str(token_index): token for token_index, token in enumerate(uniqueToken)}

    def _getToken2Index(self, uniqueToken):
        return {token: token_index for token_index, token in enumerate(uniqueToken)}

    def _getAdjacencyMatrix(self, uniqueToken, tokenizedTextList):
        # Create empty matrix
        token_size = len(uniqueToken)
        adjMat = [[0 for _ in range(token_size)] for _ in range(token_size)]

        # Read the Text and automatically fill the value based on these rules
        # 0: if no word A didn't happen before word B or vice versa
        # +1: if word A did happen before word B or vice versa
        if self._reverse:
            for text_index in range(len(tokenizedTextList)-1, 0, -1):
                # Get the token_index
                token_index_curr = self.token2Index[tokenizedTextList[text_index]]
                token_index_m1 = self.token2Index[tokenizedTextList[text_index-1]]
                adjMat[token_index_curr][token_index_m1] += 1
        else:
            for text_index in range(0, len(tokenizedTextList)-1, 1):
                # Get the token_index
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
            currTokenIndex = random.choices(
                population=validTokenIndex, weights=tokenWeight, k=len(validTokenIndex))
            currTokenIndex = currTokenIndex[0]
            newToken = self.index2Token[str(currTokenIndex)]
        else:
            currTokenIndex = random.choice(seq=validTokenIndex)
            newToken = self.index2Token[str(currTokenIndex)]

        return currTokenIndex, newToken

    # Public methods
    def fit(self, text, log=False):
        # Fit to the data
        lowerText = self._lowercase(text=text)
        tokenizedTextList = self._splitText(text=lowerText)
        uniqueToken = self._getUniqueToken(tokenizedTextList=tokenizedTextList)
        self.index2Token = self._getIndex2Token(uniqueToken=uniqueToken)
        self.token2Index = self._getToken2Index(uniqueToken=uniqueToken)
        self.adjacencyMatrix = self._getAdjacencyMatrix(
            uniqueToken=uniqueToken, tokenizedTextList=tokenizedTextList)
        self._setFit(True)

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
        currToken = startToken.lower()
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
                    currTokenIndex, newToken = self._selectNewToken(currTokenIndex=currTokenIndex,
                                                                    validTokenIndex=validTokenIndex, weighted=weighted)
                    # Add new one
                    generatedSample[stringIndex] = newToken

                    # Update the index to the generated string and current sampled token
                    stringIndex -= 1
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
                    currTokenIndex, newToken = self._selectNewToken(currTokenIndex=currTokenIndex,
                                                                    validTokenIndex=validTokenIndex, weighted=weighted)
                    # Add new one
                    generatedSample[stringIndex] = newToken

                    # Update the index to the generated string and current sampled token
                    stringIndex += 1
                    currToken = newToken
                else:
                    break

        return combine.join(generatedSample)
