# [Scored](https://www.codechef.com/DSAMONDAY032/problems/DEDET)

![Difficulty: Medium](https://img.shields.io/badge/Difficulty-Medium-orange)

## Problem Description
Delivery Detour

A city is laid out as an n×nn \times nn×n grid of blocks. The block in row xxx and column yyy is denoted by (x,y)(x, y)(x,y), where both xxx and yyy range from 111 to nnn.

A delivery rider starts at block (sx,sy)(s_x, s_y)(sx​,sy​) and must deliver a parcel to block (ex,ey)(e_x, e_y)(ex​,ey​). One block, (bx,by)(b_x, b_y)(bx​,by​), is closed for road work. These three blocks are distinct.

In one move, the rider goes to a neighbouring block above, below, to the left or to the right. The rider cannot leave the city, and cannot enter the closed block.

Find the minimum number of moves the rider needs to reach the destination. It is always possible.

Input Format

- The first line contains an integer TTT, the number of test cases.

- Each test case consists of a single line containing seven space-separated integers n,sx,sy,ex,ey,bx,byn, s_x, s_y, e_x, e_y, b_x, b_yn,sx​,sy​,ex​,ey​,bx​,by​.

Output Format

For each test case, print the minimum number of moves on a separate line.

Constraints

- 1≤T≤10001 \le T \le 10001≤T≤1000

- 2≤n≤202 \le n \le 202≤n≤20

- 1≤sx,sy,ex,ey,bx,by≤n1 \le s_x, s_y, e_x, e_y, b_x, b_y \le n1≤sx​,sy​,ex​,ey​,bx​,by​≤n

- The blocks (sx,sy)(s_x, s_y)(sx​,sy​), (ex,ey)(e_x, e_y)(ex​,ey​) and (bx,by)(b_x, b_y)(bx​,by​) are pairwise distinct.

Sample 1:
InputOutput
```
3
4 2 1 2 4 2 3
3 1 1 3 3 2 2
5 1 3 5 3 3 3
```

```
5
4
6
```

Explanation:

In the diagrams, `S` is the start, `D` is the destination, `X` is the closed block and `.` is any other block.

**Test case 1:** The city has 444 rows and 444 columns.
. . . .
S . X D
. . . .
. . . .

The rider cannot go straight along row 222. One shortest route is (2,1)→(1,1)→(1,2)→(1,3)→(1,4)→(2,4)(2, 1) \to (1, 1) \to (1, 2) \to (1, 3) \to (1, 4) \to (2, 4)(2,1)→(1,1)→(1,2)→(1,3)→(1,4)→(2,4), which takes 555 moves.

**Test case 2:** The city has 333 rows and 333 columns.
S . .
. X .
. . D

The closed block is in the middle, but the rider can go around it. One shortest route is (1,1)→(1,2)→(1,3)→(2,3)→(3,3)(1, 1) \to (1, 2) \to (1, 3) \to (2, 3) \to (3, 3)(1,1)→(1,2)→(1,3)→(2,3)→(3,3), which takes 444 moves.

**Test case 3:** The city has 555 rows and 555 columns.
. . S . .
. . . . .
. . X . .
. . . . .
. . D . .

The rider cannot go straight down column 333. One shortest route is (1,3)→(1,4)→(2,4)→(3,4)→(4,4)→(5,4)→(5,3)(1, 3) \to (1, 4) \to (2, 4) \to (3, 4) \to (4, 4) \to (5, 4) \to (5, 3)(1,3)→(1,4)→(2,4)→(3,4)→(4,4)→(5,4)→(5,3), which takes 666 moves.
Accepted1829Submissions2850Accuracy70.07Did you like the problem statement?10 users found this helpfulMore InfoTime limit1 secsMemory limit1.5 GBSource Limit50000 Bytes
