# [Scored](https://www.codechef.com/DSAMONDAY032/problems/GEVILY19)

![Difficulty: Medium](https://img.shields.io/badge/Difficulty-Medium-orange)

## Problem Description
Pen Switch

A teacher writes NNN numbers A1,A2,…,ANA_1, A_2, \ldots, A_NA1​,A2​,…,AN​ on a whiteboard, in this order. She writes each odd number with a green pen and each even number with a red pen.

A switch from green to red happens when she writes an odd number and the next number she writes is even. Switches from red to green are not counted, and picking up the first pen is not a switch.

Find the number of switches from green to red.

Input Format

- The first line contains an integer NNN, the number of integers.

- The second line contains NNN space-separated integers A1,A2,…,ANA_1, A_2, \ldots, A_NA1​,A2​,…,AN​.

Output Format

Print a single integer: the number of switches from green to red.

Constraints

- 1≤N≤1051 \le N \le 10^51≤N≤105

- 1≤Ai≤1091 \le A_i \le 10^91≤Ai​≤109

Sample 1:
InputOutput
```
5
1 2 3 4 5
```

```
2
```

Explanation:

The colors are green, red, green, red, green. The green-to-red switches happen from 111 to 222 and from 333 to 444.

Sample 2:
InputOutput
```
7
3 5 2 4 6 1 8
```

```
2
```

Explanation:

The colors are green, green, red, red, red, green, red. The green-to-red switches happen from 555 to 222 and from 111 to 888.

Sample 3:
InputOutput
```
4
2 4 6 8
```

```
0
```

Explanation:

Every number is written in red, so there are no switches.
Accepted2536Submissions3538Accuracy77.13Did you like the problem statement?4 users found this helpfulMore InfoTime limit1 secsMemory limit1.5 GBSource Limit50000 Bytes
