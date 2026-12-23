# [Scored](https://www.codechef.com/START270D/problems/SHOOTSTREAK)

![Difficulty: Medium](https://img.shields.io/badge/Difficulty-Medium-orange)

## Problem Description
Shooting Streak

Chef is playing a game in which he shoots at a target NNN times. You are given a binary string SSS of length NNN, where SiS_iSi​ is `1` if Chef **made** the iii-th shot (hit the target), and `0` if he missed it.

Chef's score is initially 000, and it changes as follows:

- Whenever Chef makes a shot and he also made the previous shot, his score increases by 222.

- Whenever Chef makes a shot, but he missed the previous shot or this is his first shot, his score increases by 111.

- Whenever Chef misses a shot, his score does not change.

Find Chef's final score.

Input Format

- The first line of input will contain a single integer TTT, denoting the number of test cases.

Each test case consists of two lines of input.

- The first line of each test case contains a single integer NNN — the number of shots.

- The second line contains the binary string SSS.

Output Format

For each test case, output on a new line Chef's final score.

Constraints

- 1≤T≤1001 \leq T \leq 1001≤T≤100

- 2≤N≤1002 \leq N \leq 1002≤N≤100

- SSS has length NNN and consists only of the characters `0` and `1`.

Sample 1:
InputOutput
```
3
5
11101
4
0110
3
000
```

```
6
3
0
```

Explanation:

**Test case 111:** Chef gets 111 point for the first shot, since it has no previous shot. He gets 222 points for each of the second and third shots. He misses the fourth shot, so he gets only 111 point for the fifth shot. The final score is 1+2+2+0+1=61 + 2 + 2 + 0 + 1 = 61+2+2+0+1=6.

**Test case 222:** Chef gets 111 point for the second shot and 222 points for the third shot, for a total of 333.

**Test case 333:** Chef misses all the shots, so his score stays 000.
Accepted3292Submissions3761Accuracy90.37Did you like the problem statement?1 user found this helpfulMore InfoTime limit1 secsMemory limit1.5 GBSource Limit50000 BytesContributorsAuthor(s)raysh07_admTester(s)iceknight1093Editorialist(s)iceknight1093
