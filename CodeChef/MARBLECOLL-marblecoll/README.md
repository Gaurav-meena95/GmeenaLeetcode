# [Scored](https://www.codechef.com/START268D/problems/MARBLECOLL)

![Difficulty: Medium](https://img.shields.io/badge/Difficulty-Medium-orange)

## Problem Description
Marble Collection

Chef wants to collect NNN marbles: one marble of each type 1,2,…,N1, 2, \ldots, N1,2,…,N.

A marble of type iii costs AiA_iAi​, and Chef can buy as many marbles of each type as he likes.

Chef can also make trades. In one trade, he gives away any 222 marbles he owns (they may be of the same type or of different types) and receives 111 marble of any other type. He can make any number of trades.

Find the minimum total amount Chef has to pay to end up with at least one marble of every type.

Input Format

- The first line of input will contain a single integer TTT, denoting the number of test cases.

Each test case consists of two lines of input.

- The first line of each test case contains a single integer NNN — the number of types of marbles.

- The second line contains NNN space-separated integers A1,A2,…,ANA_1, A_2, \ldots, A_NA1​,A2​,…,AN​ — the cost of a marble of each type.

Output Format

For each test case, output on a new line the minimum total amount Chef has to pay.

Constraints

- 1≤T≤1001 \leq T \leq 1001≤T≤100

- 2≤N≤1002 \leq N \leq 1002≤N≤100

- 1≤Ai≤1001 \leq A_i \leq 1001≤Ai​≤100

Sample 1:
InputOutput
```
3
3
4 1 5
2
3 5
4
2 3 10 5
```

```
5
8
13
```

Explanation:

**Test case 111:** Chef buys 555 marbles of type 222, for a total of 555. He keeps one of them, trades two of them for a marble of type 111, and trades the other two for a marble of type 333.

**Test case 222:** Trading is never useful here, so Chef buys one marble of each type for 3+5=83 + 5 = 83+5=8.
Accepted2383Submissions3437Accuracy71.89Did you like the problem statement?5 users found this helpfulMore InfoTime limit1 secsMemory limit1.5 GBSource Limit50000 BytesContributorsAuthor(s)raysh07_admTester(s)iceknight1093Editorialist(s)iceknight1093
