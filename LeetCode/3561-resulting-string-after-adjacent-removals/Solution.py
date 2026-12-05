class Solution:
    def resultingString(self, s: str) -> str:
        i = 1
        while i < len(s):
            if abs(ord(s[i]) - ord(s[i - 1])) == 1 or abs(ord(s[i]) - ord(s[i - 1])) == 25:
                s = s[:i - 1] + s[i + 1:]  
                i = max(i - 1, 1) 
            else:
                i += 1
        return s