class Solution:
    def replaceDigits(self, s: str) -> str:
        n = len(s)
        chars = list(s)
        for i in range(1,len(chars),2):
            ch = chars[i-1]
            curr = chars[i]
            chars[i] = chr(ord(ch) + int(curr))
        return ''.join(chars)