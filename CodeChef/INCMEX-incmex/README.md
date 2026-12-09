# [Scored](https://www.codechef.com/START268D/problems/INCMEX)

![Difficulty: Medium](https://img.shields.io/badge/Difficulty-Medium-orange)

## Problem Description
Increasing Max

You are given an array AAA of NNN integers.

For each i=1,2,…,Ni = 1, 2, \ldots, Ni=1,2,…,N, **in this order**, you perform the following operation:

- Choose an integer KKK such that 1≤K≤N−i+11 \leq K \leq N - i + 11≤K≤N−i+1.

- Replace AiA_iAi​ with max⁡(Ai,Ai+1,…,Ai+K−1)\max(A_i, A_{i+1}, \ldots, A_{i+K-1})max(Ai​,Ai+1​,…,Ai+K−1​).

Find the number of different arrays AAA that can be obtained at the end. Since the answer can be large, output it modulo 998244353998244353998244353.

Input Format

- The first line of input will contain a single integer TTT, denoting the number of test cases.

Each test case consists of two lines of input.

- The first line of each test case contains a single integer NNN — the length of the array.

- The second line contains NNN space-separated integers A1,A2,…,ANA_1, A_2, \ldots, A_NA1​,A2​,…,AN​.

Output Format

For each test case, output on a new line the number of different arrays that can be obtained at the end, modulo 998244353998244353998244353.

Constraints

- 1≤T≤1041 \leq T \leq 10^41≤T≤104

- 2≤N≤2⋅1052 \leq N \leq 2 \cdot 10^52≤N≤2⋅105

- 1≤Ai≤N1 \leq A_i \leq N1≤Ai​≤N

- The sum of NNN over all test cases does not exceed 2⋅1052 \cdot 10^52⋅105.

Sample 1:
InputOutput
```
3
3
1 2 3
3
3 1 2
4
2 2 3 1
```

```
6
2
4
```

Explanation:

**Test case 111:** A1A_1A1​ can become 111, 222 or 333, A2A_2A2​ can become 222 or 333, and A3A_3A3​ stays 333. All 666 combinations are possible: [1,2,3][1, 2, 3][1,2,3], [1,3,3][1, 3, 3][1,3,3], [2,2,3][2, 2, 3][2,2,3], [2,3,3][2, 3, 3][2,3,3], [3,2,3][3, 2, 3][3,2,3] and [3,3,3][3, 3, 3][3,3,3].
Accepted1372Submissions2068Accuracy72.34Did you like the problem statement?5 users found this helpfulMore InfoTime limit1 secsMemory limit1.5 GBSource Limit50000 BytesContributorsAuthor(s)raysh07_admTester(s)iceknight1093Editorialist(s)iceknight1093
