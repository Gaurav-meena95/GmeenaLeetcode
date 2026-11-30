
# cook your dish here
def fact(n):
    f = 1
    for i in range(1,n+1):
        f *= i
    return f
s = input()
vowel = {'A','E','I','O','U'}
count = 0
for i in s:
    if not i in vowel:
        count += 1
print(fact(count))
        
    