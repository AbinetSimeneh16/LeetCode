class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        a = 0

        for j in range(len(t)):
            if a == len(s):
                return True

            if s[a] == t[j]:
                a += 1

        return a == len(s)
        