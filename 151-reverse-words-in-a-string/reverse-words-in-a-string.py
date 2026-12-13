class Solution:
    def reverseWords(self, s: str) -> str:
        word = ""
        l = []

        for i in s:
            if i != " ":
                word += i
            elif word != "":
                l.append(word)
                word = ""

        if word != "":
            l.append(word)

        l.reverse()

        return " ".join(l)
        