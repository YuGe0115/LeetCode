class Solution:
    def closeStrings(self, word1: str, word2: str) -> bool:
        hash1 = {}
        hash2 = {}

        for char in word1:
            if char not in hash1:
                hash1[char] = 1
            else:
                hash1[char] += 1
        
        for char in word2:
            if char not in hash2:
                hash2[char] = 1
            else:
                hash2[char] += 1
        # swap. so the position does not really matter

        if set(hash1) == set(hash2):
            pass
        else:
            return False

        if sorted(hash1.values()) == sorted(hash2.values()):
            return True
        else:
            return False
        

        