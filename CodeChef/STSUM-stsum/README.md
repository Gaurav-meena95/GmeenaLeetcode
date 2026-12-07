# [Scored](https://www.codechef.com/DSAMONDAY032/problems/STSUM)

![Difficulty: Medium](https://img.shields.io/badge/Difficulty-Medium-orange)

## Problem Description
Subtree Sum

You are given a tree with NNN nodes, numbered from 111 to NNN, **rooted at node 111**.

The **subtree** of a node iii consists of node iii and **all of its descendants**. The **subtree sum** of node iii is the **sum of the numbers (labels) of all nodes in its subtree**.

Find the subtree sum of **every** node.

Input Format

- The first line contains a single integer NNN: the number of nodes.

- Each of the next N−1N - 1N−1 lines contains two space-separated integers uiu_iui​ and viv_ivi​, denoting an **undirected edge** between nodes uiu_iui​ and viv_ivi​.

Output Format

Print **one line** with NNN space-separated integers: the subtree sums of nodes 1,2,…,N1, 2, \ldots, N1,2,…,N, **in this order**.

The answer can be as large as about 5⋅1095 \cdot 10^{9}5⋅109, so use a **64-bit integer**.

Constraints

- 1≤N≤1051 \le N \le 10^{5}1≤N≤105

- 1≤ui,vi≤N1 \le u_i, v_i \le N1≤ui​,vi​≤N

- The given edges **form a valid tree** (it is connected, with no repeated edges and no self-loops).

Sample 1:
InputOutput
```
7 
1 2
1 4
2 5
2 3
2 6
4 7
```

```
28 16 3 11 5 6 7
```

Explanation:

- Node 111: all nodes, 1+2+3+4+5+6+7=281+2+3+4+5+6+7 = \mathbf{28}1+2+3+4+5+6+7=28.

- Node 222: nodes 2,3,5,62, 3, 5, 62,3,5,6, so 16\mathbf{16}16.

- Node 444: nodes 4,74, 74,7, so 11\mathbf{11}11.

- Nodes 3,5,6,73, 5, 6, 73,5,6,7 are leaves, so each subtree sum is the node's own number.

Sample 2:
InputOutput
```
4
1 2
2 3
3 4
```

```
10 9 7 4
```

Explanation:

The tree is a path 1−2−3−41 - 2 - 3 - 41−2−3−4. The subtree of node 222 is {2,3,4}\{2, 3, 4\}{2,3,4}, giving 999, and so on.

Sample 3:
InputOutput
```
1
```

```
1
```

Explanation:

There is a single node and no edges. Its subtree sum is 1\mathbf{1}1.
Accepted960Submissions1488Accuracy70.5Did you like the problem statement?More InfoTime limit1 secsMemory limit1.5 GBSource Limit50000 Bytes
