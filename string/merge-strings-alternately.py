class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        x = 0
        y = 0
        result = []
        while x <= len(word1) - 1 or y<= len(word2) - 1:
            if x <= len(word1) - 1:
                result.append(word1[x])
            if y<= len(word2) - 1:
                result.append(word2[y])
            x += 1
            y += 1
        return "".join(result)

        