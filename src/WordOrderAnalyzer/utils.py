import re

# Public methods (can be called by either WOA or EfficientWOA)


def lowercase(text):
    return text.lower()


def splitToken(tokenPattern, text):
    tokenizedTextList = re.findall(pattern=tokenPattern, string=text)
    return tokenizedTextList


def getUniqueToken(tokenizedTextList):
    uT = list(set(tokenizedTextList))
    uT.sort(reverse=False)
    return uT


def getIndex2Token(uniqueToken):
    return {str(token_index): token for token_index, token in enumerate(uniqueToken)}


def getToken2Index(uniqueToken):
    return {token: token_index for token_index, token in enumerate(uniqueToken)}
