# [Scored](https://www.codechef.com/START270D/problems/TWOCOUPONS)

![Difficulty: Medium](https://img.shields.io/badge/Difficulty-Medium-orange)

## Problem Description
Two Coupons

Chef is eating at a restaurant, and his bill comes to XXX rupees.

Chef has two discount coupons:

- The first coupon gives a **10%10\%10% discount**: it reduces the amount to be paid by 10%10\%10% of its current value. For example, an amount of 200200200 rupees becomes 200−20=180200 - 20 = 180200−20=180 rupees.

- The second coupon gives a **flat discount of YYY rupees**: it reduces the amount to be paid by exactly YYY rupees. For example, if Y=30Y = 30Y=30, an amount of 200200200 rupees becomes 200−30=170200 - 30 = 170200−30=170 rupees.

Chef can use both coupons on the same bill, each at most once, and in any order he likes. The coupon used second is applied to the amount that is left after using the first one.

Find the **minimum** amount Chef needs to pay. It is guaranteed XXX is divisible by 101010. It can be shown that this amount is always an integer.

Input Format

- The first and only line of input will contain two space-separated integers XXX and YYY — the bill amount and the value of the flat discount, in rupees.

Output Format

Output a single integer: the minimum amount Chef needs to pay, in rupees.

Constraints

- 100≤X≤500100 \leq X \leq 500100≤X≤500

- 1≤Y≤501 \leq Y \leq 501≤Y≤50

- XXX is divisible by 101010.

Sample 1:
InputOutput
```
100 20
```

```
70
```

Explanation:

Chef uses the 10%10\%10% coupon first, which reduces the bill from 100100100 to 909090 rupees. Then he uses the flat discount of 202020 rupees and pays 90−20=7090 - 20 = 7090−20=70 rupees. It is not possible to pay less.

Sample 2:
InputOutput
```
250 45
```

```
180
```

Explanation:

Chef can reduce the bill from 250250250 to 225225225 rupees with the first coupon, and then to 225−45=180225 - 45 = 180225−45=180 rupees with the second one.
Accepted6146Submissions7726Accuracy86.88Did you like the problem statement?9 users found this helpfulMore InfoTime limit1 secsMemory limit1.5 GBSource Limit50000 BytesContributorsAuthor(s)raysh07_admTester(s)iceknight1093Editorialist(s)iceknight1093
