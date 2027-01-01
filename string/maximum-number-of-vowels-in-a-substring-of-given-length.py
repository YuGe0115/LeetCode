class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        Vowel = {"a","e","i","o","u"}
        count = 0
        result = []

        for j in range(k):
            if s[j] in Vowel:
                count += 1
            result.append(count)

        for i in range(k,len(s)):
            if s[i] in Vowel:
                count += 1
            if s[i-k] in Vowel:
                count -= 1
            result.append(count)
        
        return max(result)

        