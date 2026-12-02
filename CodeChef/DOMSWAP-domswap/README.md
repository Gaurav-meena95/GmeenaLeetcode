# [Scored](https://www.codechef.com/START267D/problems/DOMSWAP)

![Difficulty: Medium](https://img.shields.io/badge/Difficulty-Medium-orange)

## Problem Description
Dominance Swap

There are NNN types of alleles in a lab. Type iii has AiA_iAi​ individual alleles and dominance power BiB_iBi​. The dominance powers are pairwise distinct.

Whenever two alleles combine, the trait of the type with the higher dominance power is expressed.

Two alleles of the same type express the trait of that type.

While recording the data, Alice accidentally interchanged the dominance powers of types XXX and YYY.

How many unordered pairs of distinct individual alleles would express a different trait after this change?

Input Format

- The first line of input will contain a single integer TTT, denoting the number of test cases.

Each test case consists of three lines of input.

- The first line of each test case contains three space-separated integers NNN, XXX and YYY — the number of allele types and the two types whose dominance powers were interchanged.

- The second line contains NNN space-separated integers A1,A2,…,ANA_1, A_2, \ldots, A_NA1​,A2​,…,AN​ — the number of alleles of each type.

- The third line contains NNN space-separated integers B1,B2,…,BNB_1, B_2, \ldots, B_NB1​,B2​,…,BN​ — the dominance powers before the change.

Output Format

For each test case, output on a new line the number of unordered pairs of individual alleles that express a different trait after the change.

Constraints

- 1≤T≤1041 \leq T \leq 10^41≤T≤104

- 2≤N≤2⋅1052 \leq N \leq 2 \cdot 10^52≤N≤2⋅105

- 1≤X<Y≤N1 \leq X \lt Y \leq N1≤X<Y≤N

- 1≤Ai≤501 \leq A_i \leq 501≤Ai​≤50

- BBB is a permutation of 1,2,…,N1, 2, \ldots, N1,2,…,N.

- The sum of NNN over all test cases does not exceed 2⋅1052 \cdot 10^52⋅105.

Sample 1:
InputOutput
```
3
3 1 2
2 3 1
1 3 2
4 3 4
4 1 2 2
2 4 1 3
7 2 6
17 42 8 50 23 36 11
3 1 6 4 2 7 5
```

```
11
20
10014
```

Explanation:

**Test case 1:** The dominance powers of types 111 and 222 change from 111 and 333 to 333 and 111.

- A pair of one allele of type 111 and one of type 222 used to express type 222, and now expresses type 111: 2⋅3=62 \cdot 3 = 62⋅3=6 pairs.

- A pair of one allele of type 111 and one of type 333 used to express type 333, and now expresses type 111: 2⋅1=22 \cdot 1 = 22⋅1=2 pairs.

- A pair of one allele of type 222 and one of type 333 used to express type 222, and now expresses type 333: 3⋅1=33 \cdot 1 = 33⋅1=3 pairs.

In total, 6+2+3=116 + 2 + 3 = 116+2+3=11 pairs change.

**Test case 2:** The dominance powers of types 333 and 444 change from 111 and 333 to 333 and 111. The pairs that change are the 2⋅2=42 \cdot 2 = 42⋅2=4 pairs of types 333 and 444, the 4⋅2=84 \cdot 2 = 84⋅2=8 pairs of types 111 and 333, and the 4⋅2=84 \cdot 2 = 84⋅2=8 pairs of types 111 and 444, so 202020 pairs in total.
Accepted1744Submissions2354Accuracy83.47Did you like the problem statement?9 users found this helpfulMore InfoTime limit1 secsMemory limit1.5 GBSource Limit50000 BytesContributorsAuthor(s)harraboy13Tester(s)raysh07Editorialist(s)iceknight1093
