# [Scored](https://www.codechef.com/DSAMONDAY033/problems/EXMSCHD)

![Difficulty: Medium](https://img.shields.io/badge/Difficulty-Medium-orange)

## Problem Description
Exam Scheduling

A university needs to schedule exams for **NNN courses**, numbered from 111 to NNN, in **two time slots**: morning and afternoon.

There are **MMM pairs** of courses that have at least one student enrolled in both. The exams of the two courses in **each such pair must be in different time slots**.

Each exam must be scheduled in **exactly one** time slot, and there is **no limit** on the number of exams in a slot.

Determine whether it is **possible** to schedule all the exams without any conflict.
Input Format

- The first line contains an integer TTT, the number of test cases.

Each test case is described as follows:

- The first line contains two space-separated integers NNN and MMM: the number of courses and the number of conflicting pairs.

- Each of the next MMM lines contains two space-separated integers uuu and vvv, meaning the exams of courses uuu and vvv must be in **different** time slots.

Output Format

For each test case, print on a **separate line** `YES` if all the exams can be scheduled without any conflict, otherwise print `NO`.

You may print each letter in either uppercase or lowercase (for example, `yes`, `Yes` and `YES` are all accepted).
Constraints

- 1≤T≤101 \le T \le 101≤T≤10

- 1≤N≤20001 \le N \le 20001≤N≤2000

- 0≤M≤100000 \le M \le 100000≤M≤10000

- 1≤u<v≤N1 \le u < v \le N1≤u<v≤N

Sample 1:
InputOutput
```
2
5 4
1 2
2 3
3 4
4 5
4 4
1 2
2 3
1 3
3 4
```

```
YES
NO
```

Explanation:

- **Test case 1:** Courses 1,3,51, 3, 51,3,5 can be in the morning and courses 2,42, 42,4 in the afternoon. Every conflicting pair is in different slots.

- **Test case 2:** Courses 1,2,31, 2, 31,2,3 all conflict with each other, so they would need three different slots, but only two are available. No valid schedule exists.

Accepted430Submissions709Accuracy64.46Did you like the problem statement?4 users found this helpfulMore InfoTime limit1 secsMemory limit1.5 GBSource Limit50000 Bytes
