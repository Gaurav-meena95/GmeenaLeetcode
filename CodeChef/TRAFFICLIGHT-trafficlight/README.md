# [Scored](https://www.codechef.com/START268D/problems/TRAFFICLIGHT)

![Difficulty: Medium](https://img.shields.io/badge/Difficulty-Medium-orange)

## Problem Description
Traffic Light

A traffic light works in a cycle: it is green for GGG seconds, and then red for RRR seconds. After that, it turns green again, and the cycle repeats forever.

The light turned green at time 000 seconds.

You arrive at the traffic light at time TTT seconds. Find the colour of the light when you arrive.

**Note:** At the exact moment the light changes colour, it already shows the new colour.

Input Format

- The first and only line of input will contain three space-separated integers GGG, RRR, and TTT — the number of seconds the light stays green, the number of seconds it stays red, and the time at which you arrive.

Output Format

Output `GREEN` if the light is green when you arrive, and `RED` otherwise.

You may print each character of the string in uppercase or lowercase (for example, the strings `GREEN`, `green`, `Green`, and `gReEn` will all be treated as identical).

Constraints

- 1≤G,R,T≤1001 \leq G, R, T \leq 1001≤G,R,T≤100

Sample 1:
InputOutput
```
5 3 5
```

```
RED
```

Explanation:

The light is green from time 000 until time 555, when it turns red. You arrive at exactly time 555, so the light is red.

Sample 2:
InputOutput
```
3 4 9
```

```
GREEN
```

Explanation:

The light is green from time 000 until time 333, red from time 333 until time 777, and green again from time 777 until time 101010. You arrive at time 999, so the light is green.
Accepted2098Submissions3132Accuracy70.63Did you like the problem statement?3 users found this helpfulMore InfoTime limit1 secsMemory limit1.5 GBSource Limit50000 BytesContributorsAuthor(s)raysh07_admTester(s)iceknight1093Editorialist(s)iceknight1093
