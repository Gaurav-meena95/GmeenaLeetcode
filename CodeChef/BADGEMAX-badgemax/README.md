# [Scored](https://www.codechef.com/START269D/problems/BADGEMAX)

![Difficulty: Medium](https://img.shields.io/badge/Difficulty-Medium-orange)

## Problem Description
Anonymous Badges

There are NNN people at a party, and person iii wears a badge with the integer AiA_iAi​ written on it.

A person is *anonymous* if at least one other person has the same integer written on their badge.

You may change the integer on **at most one** person's badge to any positive integer.

What is the maximum possible number of anonymous people?

Input Format

- The first line of input will contain a single integer TTT, denoting the number of test cases.

Each test case consists of two lines of input.

- The first line of each test case contains a single integer NNN — the number of people.

- The second line contains NNN space-separated integers A1,A2,…,ANA_1, A_2, \ldots, A_NA1​,A2​,…,AN​ — the integers written on the badges.

Output Format

For each test case, output on a new line the maximum possible number of anonymous people.

Constraints

- 1≤T≤1001 \leq T \leq 1001≤T≤100

- 2≤N≤1002 \leq N \leq 1002≤N≤100

- 1≤Ai≤N1 \leq A_i \leq N1≤Ai​≤N

Sample 1:
InputOutput
```
3
5
1 1 1 2 3
4
1 2 3 4
6
4 4 5 5 5 6
```

```
5
2
6
```

Explanation:

**Test case 1:** Change the 222 to a 333. All five people are now anonymous.

**Test case 2:** Change the 444 to a 111. The two people with 111 on their badges are now anonymous, and it can be shown that no single change does better.

**Test case 3:** Change the 666 to a 444. All six people are now anonymous.
Accepted1276Submissions2212Accuracy61.12Did you like the problem statement?1 user found this helpfulMore InfoTime limit1 secsMemory limit1.5 GBSource Limit50000 BytesContributorsAuthor(s)nishank_admTester(s)raysh07Editorialist(s)iceknight1093
