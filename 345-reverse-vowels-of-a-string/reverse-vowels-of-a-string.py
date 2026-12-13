class Solution:
    def reverseVowels(self, s: str) -> str:
        vowels=['a','A','e','E','i','I','o','O','u','U']
        prev_vowels=[]
        counter=[]
        chars=list(s)
        for index, i in enumerate(s):
            if i in vowels:
                prev_vowels.append(i)
                counter.append(index)
        length=len(prev_vowels)
        prev_vowels.reverse()
        reverse=0
        for i in counter:
            chars[i]=prev_vowels[reverse]
            reverse+=1
        rev_s="".join(chars)
        return rev_s 

            
            





        