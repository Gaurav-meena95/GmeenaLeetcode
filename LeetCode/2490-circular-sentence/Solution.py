class Solution:
    def isCircularSentence(self, sentence: str) -> bool:
        arr = list(sentence.split(' '))
        n = len(arr)
        for i in range(n):
            if arr[i][-1]  != arr[(i + 1) % n][0]:
                return False
        return True