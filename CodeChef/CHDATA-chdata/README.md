# [Scored](https://www.codechef.com/DSAMONDAY032/problems/CHDATA)

![Difficulty: Medium](https://img.shields.io/badge/Difficulty-Medium-orange)

## Problem Description
Cheaper Plan

Chef needs **GGG** GB of mobile data and can choose one of two plans:

- **Plan A:** pay a fixed amount of **FFF** coins for any amount of data.

- **Plan B:** pay **CCC** coins for each GB used.

Which plan is cheaper for Chef?

Input Format

A single line containing three space-separated integers FFF, CCC and GGG.

Output Format

Print **`A`** if Plan A is cheaper, **`B`** if Plan B is cheaper, or **`EQUAL`** if both plans cost the same.

You may print each letter in either uppercase or lowercase (for example, `equal`, `Equal` and `EQUAL` are all accepted).

Constraints

- 1≤F≤100001 \le F \le 100001≤F≤10000

- 1≤C≤1001 \le C \le 1001≤C≤100

- 1≤G≤1001 \le G \le 1001≤G≤100

Sample 1:
InputOutput
```
500 20 10
```

```
B
```

Explanation:

Plan B costs 20⋅10=20020 \cdot 10 = 20020⋅10=200 coins, which is less than 500500500.

Sample 2:
InputOutput
```
100 10 50
```

```
A
```

Explanation:

Plan B costs 10⋅50=50010 \cdot 50 = 50010⋅50=500 coins, which is more than 100100100.

Sample 3:
InputOutput
```
300 30 10
```

```
EQUAL
```

Explanation:

Plan B costs 30⋅10=30030 \cdot 10 = 30030⋅10=300 coins, the same as Plan A.
Accepted2893Submissions4208Accuracy75.4Did you like the problem statement?5 users found this helpfulMore InfoTime limit1 secsMemory limit1.5 GBSource Limit50000 Bytes
