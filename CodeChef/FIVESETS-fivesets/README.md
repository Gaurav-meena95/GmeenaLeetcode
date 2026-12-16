# [Scored](https://www.codechef.com/START269D/problems/FIVESETS)

![Difficulty: Medium](https://img.shields.io/badge/Difficulty-Medium-orange)

## Problem Description
Five Setters

A tennis player played NNN matches in a tournament and won all of them. Each match lasted 333, 444 or 555 sets.

You know that SSS sets were played in total across all NNN matches.

Find the **minimum** possible number of matches that went to 555 sets.

Input Format

- The first and only line of input will contain two space-separated integers NNN and SSS — the number of matches and the total number of sets.

Output Format

Output a single integer: the minimum possible number of matches that lasted 555 sets.

Constraints

- 1≤N≤71 \leq N \leq 71≤N≤7

- 3N≤S≤5N3N \leq S \leq 5N3N≤S≤5N

Sample 1:
InputOutput
```
3 13
```

```
1
```

Explanation:

One possibility is for the matches to have lasted 555, 444 and 444 sets, a total of 131313. It can be shown that at least one match must have gone to 555 sets.

Sample 2:
InputOutput
```
4 14
```

```
0
```

Explanation:

One possibility is for the matches to have lasted 444, 333, 333 and 444 sets, a total of 141414, with no match going to 555 sets.
Accepted739Submissions926Accuracy83.59Did you like the problem statement?7 users found this helpfulMore InfoTime limit1 secsMemory limit1.5 GBSource Limit50000 BytesContributorsAuthor(s)nishank_admTester(s)raysh07Editorialist(s)iceknight1093
