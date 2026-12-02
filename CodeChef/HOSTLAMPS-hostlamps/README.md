# [Scored](https://www.codechef.com/START267D/problems/HOSTLAMPS)

![Difficulty: Medium](https://img.shields.io/badge/Difficulty-Medium-orange)

## Problem Description
Hostel Lamps

The hostel corridor has NNN lamps, numbered 111 to NNN, and all of them are initially off. At night, the NNN students of the hostel play a game. For k=1,2,…,Nk = 1, 2, \ldots, Nk=1,2,…,N in this order, student kkk does the following:

- Walk down the corridor and toggle every lamp whose number is a multiple of kkk (an off lamp turns on, and an on lamp turns off).

- Then, if lamp kkk is on at that moment, also toggle lamp k+1k + 1k+1 (if lamp k+1k + 1k+1 exists).

After all NNN students have played, how many lamps are on?

Input Format

- The first line of input will contain a single integer TTT, denoting the number of test cases.

- The only line of each test case contains a single integer NNN — the number of lamps and students.

Output Format

For each test case, output on a new line the number of lamps that are on after all NNN students have played.

Constraints

- 1≤T≤1001 \leq T \leq 1001≤T≤100

- 1≤N≤1001 \leq N \leq 1001≤N≤100

Sample 1:
InputOutput
```
5
1
2
3
4
5
```

```
1
2
3
3
3
```

Explanation:

**Test case 5:** The lamps 1,2,3,4,51, 2, 3, 4, 51,2,3,4,5 change as follows, where `1` means on:

- Student 111 toggles every lamp, giving `11111`. Lamp 111 is on, so they toggle lamp 222: `10111`.

- Student 222 toggles lamps 222 and 444, giving `11101`. Lamp 222 is on, so they toggle lamp 333: `11001`.

- Student 333 toggles lamp 333, giving `11101`. Lamp 333 is on, so they toggle lamp 444: `11111`.

- Student 444 toggles lamp 444, giving `11101`. Lamp 444 is off, so nothing else happens.

- Student 555 toggles lamp 555, giving `11100`. Lamp 555 is off, and there is no lamp 666.

In the end, 333 lamps are on.
Accepted1038Submissions1289Accuracy84.02Did you like the problem statement?5 users found this helpfulMore InfoTime limit1 secsMemory limit1.5 GBSource Limit50000 BytesContributorsAuthor(s)shadowsama1234Tester(s)raysh07Editorialist(s)iceknight1093
