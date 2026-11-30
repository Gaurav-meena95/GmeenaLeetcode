# [Scored](https://www.codechef.com/DSAMONDAY031/problems/CHSWTCH)

![Difficulty: Medium](https://img.shields.io/badge/Difficulty-Medium-orange)

## Problem Description
Channel Switching

There are two TV channels, numbered 111 and 222. Channel 111 has NNN events at times F1,F2,…,FNF_1, F_2, \ldots, F_NF1​,F2​,…,FN​, and channel 222 has MMM events at times C1,C2,…,CMC_1, C_2, \ldots, C_MC1​,C2​,…,CM​.

You are watching channel 111 before any events occur. Whenever an event occurs on the channel you are not watching, you immediately switch to that channel. If an event occurs on the channel you are watching, you do not switch.

You stay on a channel until an event makes you switch. The times for each channel are given in strictly increasing order, and no two events occur at the same time.

Find the **total number of channel switches** after all events have occurred.

Input Format

- The first line contains an integer TTT, the number of test cases.

- The first line of each test case contains two space-separated integers NNN and MMM, the number of events on channels 111 and 222.

- The second line of each test case contains NNN space-separated integers F1,F2,…,FNF_1, F_2, \ldots, F_NF1​,F2​,…,FN​.

- The third line of each test case contains MMM space-separated integers C1,C2,…,CMC_1, C_2, \ldots, C_MC1​,C2​,…,CM​.

Output Format

For each test case, print the total number of channel switches on a separate line.

Constraints

- 1≤T≤2×1051 \le T \le 2 \times 10^51≤T≤2×105

- 1≤N,M≤250001 \le N, M \le 250001≤N,M≤25000

- 1≤Fi,Cj≤1091 \le F_i, C_j \le 10^91≤Fi​,Cj​≤109

- The event times in each array are strictly increasing.

- No event time appears in both arrays.

- The sum of NNN over all test cases does not exceed 2×1052 \times 10^52×105.

- The sum of MMM over all test cases does not exceed 2×1052 \times 10^52×105.

Sample 1:
InputOutput
```
3
3 3
2 7 9
3 5 10
2 2
6 8
1 4
2 1
1 3
5
```

```
3
2
1
```

Explanation:

- **Test case `1`:** You switch to channel `2` at time `3`, back to channel `1` at time `7`, and to channel `2` again at time `10`. The total number of switches is `3`.

- **Test case `2`:** You switch to channel `2` at time `1` and back to channel `1` at time `6`. The total number of switches is `2`.

- **Test case `3`:** You watch both events on channel `1`, then switch to channel `2` at time `5`. The total number of switches is `1`.

Accepted1136Submissions1610Accuracy75.47Did you like the problem statement?5 users found this helpfulMore InfoTime limit1 secsMemory limit1.5 GBSource Limit50000 Bytes
