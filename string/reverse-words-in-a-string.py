class Solution:
    def reverseWords(self, s: str) -> str:
        store = []
        j = 0

        word = ""
        while j < len(s):
            if s[j] != " ":
                word += s[j]
            else:
                store.append(word)
                word = ""
            j += 1
        store.append(word)

        new = []
        for k in range(len(store)):
            if store[k] != "":
                new.append(store[k])

        return " ".join(reversed(new))
        