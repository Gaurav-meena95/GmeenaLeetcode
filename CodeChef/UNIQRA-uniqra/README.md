# [Scored](https://www.codechef.com/DSAMONDAY033/problems/UNIQRA)

![Difficulty: Medium](https://img.shields.io/badge/Difficulty-Medium-orange)

## Problem Description
Unique Ratings

There are **NNN players** in a tournament. The iii-th player has an initial rating of **AiA_iAi​**.

The organizer wants **every player to end up with a different rating**, and every rating must be **between 111 and NNN (inclusive)**.

In one operation, the organizer chooses **any player** and **increases** their rating by **111**. Ratings **can never be decreased**. He may perform any number of operations, including zero (the number of operations does not matter).

Determine whether it is **possible** to reach the required ratings.

Input Format

- The first line contains an integer TTT, the number of test cases.

Each test case is described as follows:

- The first line contains an integer NNN: the number of players.

- The second line contains NNN space-separated integers A1,A2,…,ANA_1, A_2, \ldots, A_NA1​,A2​,…,AN​: the initial ratings.

Output Format

For each test case, print on a **separate line** `YES` if it is possible to give every player a different rating between 111 and NNN, otherwise print `NO`.

You may print each letter in either uppercase or lowercase (for example, `yes`, `Yes` and `YES` are all accepted).

Constraints

- 1≤T≤1001 \le T \le 1001≤T≤100

- 1≤N≤1001 \le N \le 1001≤N≤100

- 1≤Ai≤N1 \le A_i \le N1≤Ai​≤N

Sample 1:
InputOutput
```
5
5
2 1 3 1 4
4
2 2 3 4
3
1 1 1
5
1 2 4 4 5
1
1
```

```
YES
NO
YES
NO
YES
```

Explanation:

- **Test case 1:** Increase the fourth player's rating from 111 to 555. The ratings become [2,1,3,5,4][2, 1, 3, 5, 4][2,1,3,5,4], which are all different and lie between 111 and 555.

- **Test case 2:** It is not possible to reach the required ratings.

- **Test case 3:** Increase the second player's rating to 222 and the third player's rating to 333. The ratings become [1,2,3][1, 2, 3][1,2,3].

- **Test case 4:** It is not possible to reach the required ratings.

- **Test case 5:** There is only one player, and the rating 111 already lies between 111 and 111.

Accepted315Submissions460Accuracy69.78Did you like the problem statement?2 users found this helpfulMore InfoTime limit1 secsMemory limit1.5 GBSource Limit50000 Bytes
