import random
import re


class WOA():
    """
    # WORD ORDER ANALYZER (WOA)
    Analyze a string of text while preserving the exact order of each word.
    WordOrderAnalyzer(tokenPattern) | default = ('\\w+')

    ## Attributes:
        - tokenPattern | regex for capturing token
        - index2Token | dict containing the string of index for fast access token
        - token2Index | dict containing the string of token for fast access index
        - AdjacencyMatrix | 2D array for containing the relation matrix

    ## Methods:
        - fit(text) | Fit the analyzer to the string data
        - sample(startToken, maxToken, randomSeed) | Generate random sentence | default = (randomSeed = None)
    """

    # Initialize the object
    def __init__(self, tokenPattern=r'\w+', reverse=False):
        self.isFitted = False
        self.tokenPattern = tokenPattern
        self.reverse = reverse

    # Functions used
    def _lowercase(self, text):
        return text.lower()

    def _splitText(self, text):
        tokenizedTextList = re.findall(self.tokenPattern, text)
        return tokenizedTextList

    def _getUniqueToken(self, tokenizedTextList):
        uT = list(set(tokenizedTextList))
        uT.sort()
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
        if self.reverse:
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

    def _isFit(self):
        if self.isFitted is True:
            return 
        else:
            return False

    def fit(self, text, log=False):
        # Fit to the data
        lowerText = self._lowercase(text)
        tokenizedTextList = self._splitText(lowerText)
        uniqueToken = self._getUniqueToken(tokenizedTextList)
        self.index2Token = self._getIndex2Token(uniqueToken)
        self.token2Index = self._getToken2Index(uniqueToken)
        self.adjacencyMatrix = self._getAdjacencyMatrix(
            uniqueToken, tokenizedTextList)
        self.isFitted = True

        if log is True:
            print("="*20, "Statistics", "="*20)
            print(f"Total token trained on: {len(tokenizedTextList)}")
            print(f"Total unique token: {len(uniqueToken)}")

        return self

    def sample(self, startToken, maxToken, randomSeed=None, combine=" "):
        # Check whether the analyzer instance has been fitted or not
        if self._isFit() is False:
            return None

        # Random or not?
        random.seed(randomSeed)
        # Create the first token
        newToken = startToken.lower()
        newTokenIndex = self.token2Index[newToken]
        generated_sample = ["" for _ in range(maxToken)]

        # Find the new token
        if self.reverse:
            generated_sample[maxToken-1] = newToken
            stringIndex = maxToken - 2
            validTokenIndex = []
            while stringIndex > -1:
                validTokenIndex = []  # Empty the index array for the next one
                for i in range(len(self.adjacencyMatrix[newTokenIndex])):
                    if self.adjacencyMatrix[newTokenIndex][i] > 0:
                        validTokenIndex.append(i)
                    else:
                        continue

                # Select the next word
                if len(validTokenIndex) > 0:
                    newTokenIndex = random.choice(validTokenIndex)
                    newToken = self.index2Token[str(newTokenIndex)]
                    # Add new one
                    generated_sample[stringIndex] = newToken

                    # Update the index to the generated string
                    stringIndex -= 1
                else:
                    break
        else:
            generated_sample[0] = newToken
            stringIndex = 1
            validTokenIndex = []
            while stringIndex < maxToken - 1:
                validTokenIndex = []  # Empty the index array for the next one
                for i in range(len(self.adjacencyMatrix[newTokenIndex])):
                    if self.adjacencyMatrix[newTokenIndex][i] > 0:
                        validTokenIndex.append(i)
                    else:
                        continue

                # Select the next word
                if len(validTokenIndex) > 0:
                    newTokenIndex = random.choice(validTokenIndex)
                    newToken = self.index2Token[str(newTokenIndex)]
                    # Add new one
                    generated_sample[stringIndex] = newToken

                    # Update the index to the generated string
                    stringIndex += 1
                else:
                    break

        return combine.join(generated_sample)
