# [Scored](https://www.codechef.com/DSAMONDAY031/problems/MAXREC1)

![Difficulty: Medium](https://img.shields.io/badge/Difficulty-Medium-orange)

## Problem Description
Maximum Area

Bob has a rectangular garden represented by a grid with **NNN rows** and **MMM columns**. Each cell has an **area of 111**. Some cells contain grass, while the others are bare.

Bob has hired a gardener, Dev, who agrees to work for free under the following conditions:

- Dev will cut the grass in at most one rectangle.

- The rectangle must consist of all the cells lying in a set of **consecutive rows** and a set of consecutive columns.

- Every cell in the rectangle must **contain grass**.

Find the **maximum area of grass** that Dev can cut. The area of a rectangle is the **number of cells** in it. If the garden has no grass, the answer is **000**.

Input Format

- The first line contains two space-separated integers NNN and MMM, the number of rows and columns.

Each of the next NNN lines contains MMM space-separated integers. The jjj-th integer on the iii-th of these lines is grid[i][j]grid[i][j]grid[i][j].

- grid[i][j]=1grid[i][j] = 1grid[i][j]=1 means the cell contains grass.

- grid[i][j]=0grid[i][j] = 0grid[i][j]=0 means the cell is bare.

Output Format

Print a single integer: the maximum area of grass that Dev can cut.

Constraints

- 1≤N,M≤20001 \le N, M \le 20001≤N,M≤2000

- grid[i][j]∈{0,1}grid[i][j] \in \{0, 1\}grid[i][j]∈{0,1}

Subtasks

- 30 points : 1≤N,M≤2001 \leq N,M \leq 2001≤N,M≤200

- 70 points : 1≤N,M≤20001 \leq N,M \leq 20001≤N,M≤2000

Sample 1:
InputOutput
```
2 2
1 0 
0 1
```

```
1
```

Explanation:

The cells containing grass, (0,0)(0, 0)(0,0) and (1,1)(1, 1)(1,1), touch only at a corner. No rectangle can contain both without also containing a bare cell. Dev can cut either one, for an area of 111.

Sample 2:
InputOutput
```
4 5
1 0 0 0 0 
1 1 1 1 1 
1 0 0 1 1 
1 0 0 1 1
```

```
6
```

Explanation:

The largest rectangle has its top-left cell at (1,3)(1, 3)(1,3) and its bottom-right cell at (3,4)(3, 4)(3,4). It has 333 rows and 222 columns, so its area is 666.

Sample 3:
InputOutput
```
2 3
0 0 0
0 0 0
```

```
0
```

Explanation:

There is no grass to cut.
Accepted515Submissions887Accuracy63.47Did you like the problem statement?1 user found this helpfulMore InfoTime limit1 secsMemory limit1.5 GBSource Limit50000 Bytes
