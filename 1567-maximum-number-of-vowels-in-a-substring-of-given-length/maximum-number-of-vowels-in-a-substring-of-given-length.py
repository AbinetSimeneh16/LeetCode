class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        arr = ['a', 'e', 'i', 'o', 'u']

        count = sum(1 for char in s[:k] if char in arr)
        maximum = count

        for i in range(k, len(s)):
            if s[i] in arr:
                count += 1

            if s[i-k] in arr:
                count -= 1

            maximum = max(maximum, count)

        return maximum
        