# [Scored](https://www.codechef.com/START268D/problems/CAKEQUEUE)

![Difficulty: Medium](https://img.shields.io/badge/Difficulty-Medium-orange)

## Problem Description
Cake Queue

Chef is selling cakes today. There are NNN customers, numbered 111 to NNN, lined up in this order in front of his bakery.

The iii-th customer wants AiA_iAi​ cakes. However, Chef has a rule: he sells only 111 cake at a time. The customer at the front of the queue buys one cake, and then, if they still want more cakes, goes back to the end of the queue.

Once a customer has received all the cakes they want, they leave the queue.

Find the order in which the customers leave the queue.

Input Format

- The first line of input will contain a single integer TTT, denoting the number of test cases.

Each test case consists of two lines of input.

- The first line of each test case contains a single integer NNN — the number of customers.

- The second line contains NNN space-separated integers A1,A2,…,ANA_1, A_2, \ldots, A_NA1​,A2​,…,AN​ — the number of cakes each customer wants.

Output Format

For each test case, output on a new line NNN space-separated integers: the numbers of the customers, in the order in which they leave the queue.

Constraints

- 1≤T≤1041 \leq T \leq 10^41≤T≤104

- 2≤N≤2⋅1052 \leq N \leq 2 \cdot 10^52≤N≤2⋅105

- 1≤Ai≤1091 \leq A_i \leq 10^91≤Ai​≤109

- The sum of NNN over all test cases does not exceed 2⋅1052 \cdot 10^52⋅105.

Sample 1:
InputOutput
```
3
4
2 1 3 1
3
5 5 5
2
3 1
```

```
2 4 1 3
1 2 3
2 1
```

Explanation:

**Test case 111:** The queue is [1,2,3,4][1, 2, 3, 4][1,2,3,4].

- Customer 111 buys a cake and goes to the back: [2,3,4,1][2, 3, 4, 1][2,3,4,1].

- Customer 222 buys their only cake and leaves: [3,4,1][3, 4, 1][3,4,1].

- Customer 333 buys a cake and goes to the back: [4,1,3][4, 1, 3][4,1,3].

- Customer 444 buys their only cake and leaves: [1,3][1, 3][1,3].

- Customer 111 buys their second cake and leaves: [3][3][3].

- Customer 333 buys their last two cakes and leaves.

So the customers leave in the order 2,4,1,32, 4, 1, 32,4,1,3.
Accepted3409Submissions5112Accuracy73.16Did you like the problem statement?6 users found this helpfulMore InfoTime limit1 secsMemory limit1.5 GBSource Limit50000 BytesContributorsAuthor(s)raysh07_admTester(s)iceknight1093Editorialist(s)iceknight1093
