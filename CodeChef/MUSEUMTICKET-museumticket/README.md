# [Scored](https://www.codechef.com/START268D/problems/MUSEUMTICKET)

![Difficulty: Medium](https://img.shields.io/badge/Difficulty-Medium-orange)

## Problem Description
Museum Tickets

Chef wants to visit the same museum on each of the next NNN days.

The museum sells tickets every day. A ticket bought on day iii costs AiA_iAi​, and it can be used on day iii or on any later day. Each ticket can be used for only one visit, and Chef can buy any number of tickets on any day.

Find the minimum total amount Chef has to pay to visit the museum on all NNN days.

Input Format

- The first line of input will contain a single integer TTT, denoting the number of test cases.

Each test case consists of two lines of input.

- The first line of each test case contains a single integer NNN — the number of days.

- The second line contains NNN space-separated integers A1,A2,…,ANA_1, A_2, \ldots, A_NA1​,A2​,…,AN​ — the price of a ticket on each day.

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
3 1 2
4
2 7 3 5
5
4 6 2 7 1
```

```
5
8
13
```

Explanation:

**Test case 111:** Chef buys one ticket on day 111 for 333. On day 222 he buys two tickets for 111 each: he uses one on day 222 and keeps the other for day 333. The total is 3+1+1=53 + 1 + 1 = 53+1+1=5.

**Test case 222:** Chef buys all 444 tickets on day 111, for 222 each. The total is 4⋅2=84 \cdot 2 = 84⋅2=8.
Accepted2871Submissions3306Accuracy92.35Did you like the problem statement?6 users found this helpfulMore InfoTime limit1 secsMemory limit1.5 GBSource Limit50000 BytesContributorsAuthor(s)raysh07_admTester(s)iceknight1093Editorialist(s)iceknight1093
