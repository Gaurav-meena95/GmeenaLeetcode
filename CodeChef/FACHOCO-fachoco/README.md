# [Scored](https://www.codechef.com/DSAMONDAY033/problems/FACHOCO)

![Difficulty: Medium](https://img.shields.io/badge/Difficulty-Medium-orange)

## Problem Description
Fair Chocolates

Chef has **three boxes** of chocolates, containing **AAA**, **BBB** and **CCC** chocolates. He wants to give **all three boxes** to his **two children**, so that **both children get the same number of chocolates**.

Each box must be given **whole** to exactly one child (a box cannot be opened or split), and a child may get more than one box.

Can Chef do it?

Input Format

A single line containing three space-separated integers AAA, BBB and CCC.

Output Format

Print **`YES`** if Chef can give the boxes so that both children get the same number of chocolates, otherwise print **`NO`**.

You may print each letter in either uppercase or lowercase (for example, `yes`, `Yes` and `YES` are all accepted).

Constraints

- 1≤A,B,C≤1001 \le A, B, C \le 1001≤A,B,C≤100

Sample 1:
InputOutput
```
1 2 3
```

```
YES
```

Explanation:

Chef gives the box of 333 to one child and the boxes of 111 and 222 to the other. Both children get 333 chocolates.

Sample 2:
InputOutput
```
2 3 4
```

```
NO
```

Explanation:

The possible splits give the children (2,7)(2, 7)(2,7), (3,6)(3, 6)(3,6), (4,5)(4, 5)(4,5) or (0,9)(0, 9)(0,9) chocolates. None of them is equal, so it is not possible.

Sample 3:
InputOutput
```
4 9 5
```

```
YES
```

Explanation:

Chef gives the box of 999 to one child and the boxes of 444 and 555 to the other. Both children get 999 chocolates.
Accepted573Submissions799Accuracy74.47Did you like the problem statement?1 user found this helpfulMore InfoTime limit1 secsMemory limit1.5 GBSource Limit50000 Bytes
