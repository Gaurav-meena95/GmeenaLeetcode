# [Scored](https://www.codechef.com/DSAMONDAY033/problems/CELEB?tab=submissions)

![Difficulty: Medium](https://img.shields.io/badge/Difficulty-Medium-orange)

## Problem Description
Find the Celebrity

There are NNN people at a party, numbered from 000 to N−1N - 1N−1.

A person ccc is called a **celebrity** if:

- **every other person knows ccc**, and

- **ccc does not know any other person**.

The relationships are given by an N×NN \times NN×N matrix MMM, where M[i][j]=1M[i][j] = 1M[i][j]=1 means person iii **knows** person jjj, and M[i][j]=0M[i][j] = 0M[i][j]=0 means person iii **does not know** person jjj.

So person ccc is a celebrity if, for **every** i≠ci \ne ci=c:

- M[i][c]=1M[i][c] = 1M[i][c]=1, and

- M[c][i]=0M[c][i] = 0M[c][i]=0.

The **diagonal entries** M[i][i]M[i][i]M[i][i] are **irrelevant and must be ignored**.

Find the **index of the celebrity**. If there is no celebrity, print −1-1−1. (It can be shown that there is **at most one** celebrity. If N=1N = 1N=1, the only person is the celebrity.)

Input Format

- The first line contains an integer NNN: the number of people.

- Each of the next NNN lines contains a **binary string of length NNN** (no spaces), representing one row of MMM. The jjj-th character of the iii-th string is M[i][j]M[i][j]M[i][j], where rows and characters are numbered from 000.

Output Format

Print a **single integer**: the **index (starting from 000)** of the celebrity, or −1-1−1 if there is none.

Constraints

- 1≤N≤401 \le N \le 401≤N≤40

- M[i][j]∈{0,1}M[i][j] \in \{0, 1\}M[i][j]∈{0,1}

- The diagonal entries M[i][i]M[i][i]M[i][i] may be 000 or 111 and are ignored.

Sample 1:
InputOutput
```
3
010
000
010
```

```
1
```

Explanation:

The matrix is

M=(010000010)M = \begin{pmatrix} 0 & 1 & 0 \\ 0 & 0 & 0 \\ 0 & 1 & 0 \end{pmatrix}M=​000​101​000​​

Person 111 knows nobody, and persons 000 and 222 both know person 111. So person **111** is the celebrity.

Sample 2:
InputOutput
```
3
011
101
110
```

```
-1
```

Explanation:

Everyone knows everyone else. A celebrity must not know anyone, so **nobody** qualifies, and the answer is **−1-1−1**.

Sample 3:
InputOutput
```
3
101
011
001
```

```
2
```

Explanation:

The diagonal entries are 111 but are **ignored**. Persons 000 and 111 both know person 222 (M[0][2]=M[1][2]=1M[0][2] = M[1][2] = 1M[0][2]=M[1][2]=1), and person 222 knows nobody (M[2][0]=M[2][1]=0M[2][0] = M[2][1] = 0M[2][0]=M[2][1]=0). So person **222** is the celebrity.
Accepted210Submissions310Accuracy70.32Did you like the problem statement?More InfoTime limit1 secsMemory limit1.5 GBSource Limit50000 Bytes
