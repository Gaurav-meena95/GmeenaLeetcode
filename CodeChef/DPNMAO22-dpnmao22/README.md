# [Scored](https://www.codechef.com/DSAMONDAY031/problems/DPNMAO22)

![Difficulty: Medium](https://img.shields.io/badge/Difficulty-Medium-orange)

## Problem Description
Fixed Vowel Permutations

You are given a string SSS of uppercase English letters. Keeping all vowels (AAA, EEE, III, OOO, UUU) fixed, rearrange the consonants among the remaining positions.

Treat every consonant occurrence as distinct, even if some letters are the same. Find the number of possible arrangements.

Input Format

- A single line containing the string SSS.

Output Format

- Print a single integer: the number of possible arrangements.

Constraints

- 1≤∣S∣≤121 \leq |S| \leq 121≤∣S∣≤12

- SSS contains only uppercase English letters.

Sample 1:
InputOutput
```
ABC
```

```
2
```

Explanation:

The vowel AAA stays in its position. The valid arrangements are:

- `ABC`

- `ACB`

Sample 2:
InputOutput
```
AEIOU
```

```
1
```

Explanation:

There are no consonants to rearrange, so there is exactly 111 arrangement.

Sample 3:
InputOutput
```
BANANA
```

```
6
```

Explanation:

All three occurrences of AAA stay in their positions. To tell the two occurrences of NNN apart, they are labelled `N1` and `N2`. The numbers are only labels and are not part of the string.

The valid arrangements are:

- `B A N1 A N2 A`

- `B A N2 A N1 A`

- `N1 A B A N2 A`

- `N1 A N2 A B A`

- `N2 A B A N1 A`

- `N2 A N1 A B A`

Accepted1903Submissions2560Accuracy80.55Did you like the problem statement?3 users found this helpfulMore InfoTime limit1 secsMemory limit1.5 GBSource Limit50000 Bytes
