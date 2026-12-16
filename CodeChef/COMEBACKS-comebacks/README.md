# [Scored](https://www.codechef.com/START269D/problems/COMEBACKS)

![Difficulty: Medium](https://img.shields.io/badge/Difficulty-Medium-orange)

## Problem Description
Artist Comebacks

Chef listened to NNN songs on a music streaming service. The iii-th song was by artist AiA_iAi​.

An artist makes a **comeback** whenever Chef listens to them right after listening to a different artist, provided Chef has listened to that artist at least once before.

Formally, index iii (2≤i≤N2 \leq i \leq N2≤i≤N) is a comeback if Ai≠Ai−1A_i \neq A_{i-1}Ai​=Ai−1​ and Ai=AjA_i = A_jAi​=Aj​ for some j<ij \lt ij<i.

Count the total number of comebacks.

Input Format

- The first line of input will contain a single integer TTT, denoting the number of test cases.

Each test case consists of two lines of input.

- The first line of each test case contains a single integer NNN — the number of songs.

- The second line contains NNN space-separated integers A1,A2,…,ANA_1, A_2, \ldots, A_NA1​,A2​,…,AN​ — the artist IDs.

Output Format

For each test case, output on a new line the total number of comebacks.

Constraints

- 1≤T≤1001 \leq T \leq 1001≤T≤100

- 1≤N≤1001 \leq N \leq 1001≤N≤100

- 1≤Ai≤1001 \leq A_i \leq 1001≤Ai​≤100

Sample 1:
InputOutput
```
4
7
1 2 1 1 3 2 1
4
5 5 5 5
5
3 1 4 1 5
6
2 7 2 7 7 2
```

```
3
0
1
3
```

Explanation:

**Test case 1:** The comebacks are at indices 333, 666 and 777.

**Test case 2:** Chef only listened to artist 555, so there are no comebacks.

**Test case 3:** The only comeback is at index 444.

**Test case 4:** The comebacks are at indices 333, 444 and 666.
Accepted568Submissions633Accuracy91.31Did you like the problem statement?More InfoTime limit1 secsMemory limit1.5 GBSource Limit50000 BytesContributorsAuthor(s)nishank_admTester(s)raysh07Editorialist(s)iceknight1093
