import random
from WordOrderAnalyzer import base_analyzer
from WordOrderAnalyzer import utils


class EfficientWOA(base_analyzer.BaseWOA):
    """
    # Efficient Word Order Analyzer (EfficientWOA)
    Analyze a string of text while preserving the exact order of each word using adjacencyTable.
    This is the memory efficient version implementation, highly recommended for large text data.
    BaseWOA(tokenPattern, reverse)

    Default parameters:
        - tokenPattern='\\w+'
        - reverse=False

    ## Attributes:
        - tokenPattern | Regex pattern to split a string into multiple separate tokens
        - reverse | Order of reading the string (left to right or right to left)
        - isFitted | Indicator of a fitted WOA instance
        - adjacencyTable | Nested Dictionary containing a key value pair of adjacent relation of each token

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

    # Util methods (Only for this class)
    def _getAdjacencyTable(self, uniqueToken, tokenizedTextList):
        adjTable = {token: {} for token in uniqueToken}

        if self._reverse:
            for text_index in range(len(tokenizedTextList)-1, 0, -1):
                token_curr = tokenizedTextList[text_index]
                token_m1 = tokenizedTextList[text_index-1]
                curr_weight = adjTable[token_curr].get(token_m1, 0)
                adjTable[token_curr][token_m1] = curr_weight + 1
        else:
            for text_index in range(0, len(tokenizedTextList)-1, 1):
                token_curr = tokenizedTextList[text_index]
                token_p1 = tokenizedTextList[text_index+1]
                curr_weight = adjTable[token_curr].get(token_p1, 0)
                adjTable[token_curr][token_p1] = curr_weight + 1

        return adjTable

    def _getTokenWeight(self, currToken):
        tokenWeight = list(self.adjacencyTable[currToken].values())
        return tokenWeight

    def _selectNewToken(self, currToken, validToken, weighted):
        if weighted is True:
            tokenWeight = self._getTokenWeight(
                currToken=currToken)
            newToken = random.choices(
                population=validToken, weights=tokenWeight, k=len(validToken))
            newToken = newToken[0]
        else:
            newToken = random.choice(seq=validToken)

        return newToken

    # Public methods (Method Overriding)
    def fit(self, text, log=False):
        # Process the text data
        lowerText = utils.lowercase(text=text)
        tokenizedTextList = utils.splitToken(
            tokenPattern=self.tokenPattern, text=lowerText)
        uniqueToken = utils.getUniqueToken(tokenizedTextList=tokenizedTextList)

        # Create adjacencyTable
        self.adjacencyTable = self._getAdjacencyTable(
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
        if self.isFit() is False:
            return None

        # Random or not?
        random.seed(a=randomSeed)

        # Create the first token
        currToken = utils.lowercase(startToken)
        generatedSample = ["" for _ in range(maxToken)]

        if self._reverse:
            generatedSample[maxToken-1] = currToken
            stringIndex = maxToken - 2

            while stringIndex > -1:
                validToken = list(self.adjacencyTable[currToken].keys())

                # Write a new token
                if len(validToken) > 0:
                    newToken = self._selectNewToken(
                        currToken=currToken, validToken=validToken, weighted=weighted)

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
                validToken = list(self.adjacencyTable[currToken].keys())

                # Write a new token
                if len(validToken) > 0:
                    newToken = self._selectNewToken(
                        currToken=currToken, validToken=validToken, weighted=weighted)
                    # Add new one
                    generatedSample[stringIndex] = newToken

                    # Update the index to the generated string and current sampled token
                    stringIndex += 1
                    currToken = newToken
                else:
                    break

        return combine.join(generatedSample)
