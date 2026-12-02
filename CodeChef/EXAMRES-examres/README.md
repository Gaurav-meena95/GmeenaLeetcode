# [Scored](https://www.codechef.com/START267D/problems/EXAMRES)

![Difficulty: Medium](https://img.shields.io/badge/Difficulty-Medium-orange)

## Problem Description
Exam Result

Chef wrote exams in three subjects and scored AAA, BBB and CCC marks, each out of 100100100.

Chef passes only if they scored **at least** 353535 marks in every subject, **and** at least 120120120 marks in total. Otherwise, Chef fails.

Determine whether Chef passes.

Input Format

- The first and only line of input will contain three space-separated integers AAA, BBB and CCC — the marks in the three subjects.

Output Format

Output `PASS` if Chef passes, and `FAIL` otherwise.

Each letter of `PASS` and `FAIL` may be printed in either uppercase or lowercase.

Constraints

- 0≤A,B,C≤1000 \leq A, B, C \leq 1000≤A,B,C≤100

Sample 1:
InputOutput
```
35 50 35
```

```
PASS
```

Explanation:

Every subject has at least 353535 marks, and the total is 35+50+35=12035 + 50 + 35 = 12035+50+35=120, which is at least 120120120. So Chef passes.

Sample 2:
InputOutput
```
90 90 30
```

```
FAIL
```

Explanation:

The total is 210210210, but the third subject has only 303030 marks, which is less than 353535. So Chef fails.

Sample 3:
InputOutput
```
35 35 35
```

```
FAIL
```

Explanation:

Every subject has at least 353535 marks, but the total is 105105105, which is less than 120120120. So Chef fails.
Accepted2852Submissions3805Accuracy78.48Did you like the problem statement?1 user found this helpfulMore InfoTime limit1 secsMemory limit1.5 GBSource Limit50000 BytesContributorsAuthor(s)shadowsama1234Tester(s)raysh07Editorialist(s)iceknight1093
