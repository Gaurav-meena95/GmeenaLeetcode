# [Scored](https://www.codechef.com/START267D/problems/STRONGPWD)

![Difficulty: Medium](https://img.shields.io/badge/Difficulty-Medium-orange)

## Problem Description
Strong Password

Aaryan and Kshitij are taking part in Shaastra's Reverse Coding contest.

To sign in, Aaryan needs the randomly generated password sent to his smail, but Kshitij may have made a typo while noting it down.

The portal only accepts a password if no letter appears three times in a row. For example, `abbab` and `aabbaa` are accepted, but `abbbc` and `zzzz` are not.

You are given the noted password SSS of length NNN. In one operation, you may replace any character of SSS with any lowercase English letter. Find the minimum number of operations needed to make SSS acceptable.

Input Format

- The first line of input will contain a single integer TTT, denoting the number of test cases.

Each test case consists of two lines of input.

- The first line of each test case contains a single integer NNN — the length of the password.

- The second line contains the string SSS.

Output Format

For each test case, output on a new line the minimum number of operations needed to make the password acceptable.

Constraints

- 1≤T≤1001 \leq T \leq 1001≤T≤100

- 1≤N≤1001 \leq N \leq 1001≤N≤100

- ∣S∣=N|S| = N∣S∣=N

- SSS consists of lowercase English letters.

Sample 1:
InputOutput
```
4
6
aaabbb
5
abcde
7
aaaaaaa
10
xxxxyyzzzz
```

```
2
0
2
2
```

Explanation:

**Test case 1:** Two operations can turn `aaabbb` into `acacbb`, which is accepted. It can be shown that one operation is not enough.

**Test case 2:** `abcde` is already accepted.

**Test case 3:** Two operations can turn `aaaaaaa` into `abaabaa`. It can be shown that one operation is not enough.

**Test case 4:** Two operations can turn `xxxxyyzzzz` into `xaxxyyzazz`. It can be shown that one operation is not enough.
Accepted2591Submissions3465Accuracy78.07Did you like the problem statement?4 users found this helpfulMore InfoTime limit1 secsMemory limit1.5 GBSource Limit50000 BytesContributorsAuthor(s)shadowsama1234Tester(s)raysh07Editorialist(s)iceknight1093
