n = int(input())
s = input()
vowel = {'a','e','i','o','u'}
ans  = 0
for i in s:
    if i in vowel:
        ans += 1
print(ans)