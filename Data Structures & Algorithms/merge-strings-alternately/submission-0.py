class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        index = 0
        end = min(len(word1), len(word2))
        s = ""

        while (index < end):
            s += word1[index] + word2[index]
            index += 1
        if len(word1) > index:
            s += word1[index:len(word1)]
        if len(word2) > index:
            s += word2[index:len(word2)]
        return s