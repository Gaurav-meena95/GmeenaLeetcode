# [Scored](https://www.codechef.com/DSAMONDAY031/problems/CHRIDE)

![Difficulty: Medium](https://img.shields.io/badge/Difficulty-Medium-orange)

## Problem Description
Ferris Wheel Rides

Chef wants to take **XXX** rides on a Ferris wheel. Each ride costs **PPP** coins. If Chef takes **5 or more** rides, **one ride is free**. Chef has **MMM** coins.

Can Chef take all XXX rides?

Input Format

A single line containing three space-separated integers XXX, PPP and MMM.

Output Format

Print **`YES`** if Chef can take all XXX rides, otherwise print **`NO`**. Print in **uppercase**.

Constraints

- 1≤X≤1001 \le X \le 1001≤X≤100

- 1≤P≤1001 \le P \le 1001≤P≤100

- 0≤M≤100000 \le M \le 100000≤M≤10000

Sample 1:
InputOutput
```
3 10 30
```

```
YES
```

Explanation:

Fewer than 5 rides, so no free ride. The cost is 3⋅10=303 \cdot 10 = 303⋅10=30, and Chef has 303030 coins.

Sample 2:
InputOutput
```
4 20 70
```

```
NO
```

Explanation:

Fewer than 5 rides, so no free ride. The cost is 4⋅20=804 \cdot 20 = 804⋅20=80, which is more than 707070.

Sample 3:
InputOutput
```
6 10 50
```

```
YES
```

Explanation:

Chef takes 6 rides, so one is free. He pays for 555 rides: 5⋅10=505 \cdot 10 = 505⋅10=50, and he has 505050 coins.
Accepted2157Submissions4227Accuracy57.06Did you like the problem statement?2 users found this helpfulMore InfoTime limit1 secsMemory limit1.5 GBSource Limit50000 Bytes
