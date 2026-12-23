# [Scored](https://www.codechef.com/START270D/problems/SUMOFDIST)

![Difficulty: Medium](https://img.shields.io/badge/Difficulty-Medium-orange)

## Problem Description
Sum of Distances

You are given 222 points on the X-axis, at coordinates AAA and BBB. Find the number of integer coordinates XXX such that ∣X−A∣+∣X−B∣=D|X - A| + |X - B| = D∣X−A∣+∣X−B∣=D.

Note that XXX can be negative, and it can be equal to AAA or BBB.

Input Format

- The first line of input will contain a single integer TTT, denoting the number of test cases.

- The first and only line of each test case contains three space-separated integers AAA, BBB and DDD.

Output Format

For each test case, output on a new line the number of integer coordinates XXX that satisfy the condition.

Constraints

- 1≤T≤1041 \leq T \leq 10^41≤T≤104

- 0≤A,B,D≤1080 \leq A, B, D \leq 10^80≤A,B,D≤108

Sample 1:
InputOutput
```
4
2 5 3
2 5 7
2 5 4
4 4 2
```

```
4
2
0
2
```

Explanation:

**Test case 111:** The possible values of XXX are 2,3,42, 3, 42,3,4 and 555. For example, for X=3X = 3X=3 we have ∣3−2∣+∣3−5∣=1+2=3|3 - 2| + |3 - 5| = 1 + 2 = 3∣3−2∣+∣3−5∣=1+2=3.

**Test case 222:** The possible values of XXX are 000 and 777. For X=0X = 0X=0 we have ∣0−2∣+∣0−5∣=2+5=7|0 - 2| + |0 - 5| = 2 + 5 = 7∣0−2∣+∣0−5∣=2+5=7, and for X=7X = 7X=7 we have ∣7−2∣+∣7−5∣=5+2=7|7 - 2| + |7 - 5| = 5 + 2 = 7∣7−2∣+∣7−5∣=5+2=7.

**Test case 333:** No integer XXX satisfies the condition.

**Test case 444:** The possible values of XXX are 333 and 555.
Accepted2688Submissions4542Accuracy61.38Did you like the problem statement?10 users found this helpfulMore InfoTime limit1 secsMemory limit1.5 GBSource Limit50000 BytesContributorsAuthor(s)raysh07_admTester(s)iceknight1093Editorialist(s)iceknight1093
