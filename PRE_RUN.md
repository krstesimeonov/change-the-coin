# What I expect, written before the program exists

Part 1 was written on 28 December 2026, before one line of `run.py` was written. It uses only formulas and
logarithms. Part 2 (at the end) was added after the run. Part 1 was not changed after the run.

## Part 1. Expected by hand

Logarithms used: ln 1.1 = 0.0953101798, ln 0.9 = -0.1053605157, ln 1.2 = 0.1823215568, ln 0.8 = -0.2231435513,
ln 1.5 = 0.4054651081, ln 2 = 0.6931471806, ln 10 = 2.302585093.

### The numbers marked * in the brief

| no. | number | how I get it | expected |
|---|---|---|---|
| 1 | S1: best share f_best | slope p/(1+f) - q/(1-f) = 0 gives f = p - q | 0.2 |
| 2 | S1: G at the best share | 0.6 x 0.1823215568 - 0.4 x 0.2231435513 | 0.0201355 (about +2.03 % per flip) |
| 3 | S1: share where growth is zero again | G(0.39) = -0.00013628, slope there -0.22408, one corrected Newton step | 0.38939 |
| 4 | S1: G(0.1) / G(0.2) | 0.0150419 / 0.0201355 | 0.7470 |
| 5 | S2: ten flips, 6 wins, f = 0.5, from 100 dollars | 100 x 1.5^6 x 0.5^4 | 71.19 dollars |
| 6 | S2: ten flips, 6 wins, f = 0.2, from 100 dollars | 100 x 1.2^6 x 0.8^4 | 122.31 dollars |
| 7 | S2: ten flips, chance to end below the start, f = 0.5 | needs 7 wins or more to be ahead (10 ln2/ln3 = 6.31) | 0.61772 |
| 8 | S2: ten flips, chance to end below the start, f = 0.2 | needs 6 wins or more to be ahead (5.503) | 0.36690 |
| 9 | S3: 300 flips, f = 0.2, median, from 25 dollars | 180 wins: 25 x exp(300 x 0.0201355) | about 10,504 dollars |
| 10 | S3: 300 flips, f = 0.2, average, from 25 dollars | 25 x 1.04^300 | about 3.22 million dollars |
| 11 | S5: f = 0.2, share of players at the cap | a drifting random walk must climb ln 10 in 300 steps; formula for Brownian motion, wall moved by 0.5826 step sizes | 0.936 (0.942 without the moved wall) |
| 12 | S5: f = 1.0, share with nothing left | 25, 50, 100, 200, cap: four heads in a row or nothing: 1 - 0.6^4 | 0.8704 |
| 13 | S7: G at f = 0.2 when the true chance is 0.55 | 0.55 x 0.1823215568 - 0.45 x 0.2231435513 | -0.000138 (a hair below zero) |

### More guesses, so that the test has more chances to prove me wrong

| no. | number | how I get it | expected |
|---|---|---|---|
| 14 | S5: f = 0.1, share at the cap | same formula as no. 11 | 0.939 |
| 15 | S5: f = 0.15, share at the cap | same formula | 0.951 |
| 16 | S5: which share reaches the cap most often | from 11, 14 and 15: NOT 0.2 but less | near 0.15 |
| 17 | S5: f = 0.2, share with nothing left | must fall to a few cents first | under 0.0002 |
| 18 | S5: 5 dollars on every flip, share with nothing left | gambler's ruin, 5 units, (2/3)^5 | about 0.13 |
| 19 | S5: 5 dollars on every flip, share at the cap | needs 45 more wins than losses in 300 flips | about 0.75 |
| 20 | S5: doubling after a loss, share with nothing left | four losses in a row kill at 25 dollars, seven near 250; risks added up by hand | about 0.40 |
| 21 | S5: groups of 61 at f = 0.2, average number at the cap | 61 x 0.936 | about 57 |
| 22 | S6: f = 0.2, share ever below half of the start | Brownian formula, wall moved as in no. 11 | 0.43 |
| 23 | S6: f = 0.2, share with a 50 % drawdown | average waiting time for such a fall is about 22 flips | almost everybody (over 0.99) |
| 24 | S6: f = 0.2, share with an 80 % drawdown | average waiting time about 149 flips: 1 - exp(-300/149) | about 0.87 |
| 25 | S6: f = 0.1, share with a 50 % drawdown | average waiting time about 150 flips | about 0.87 |
| 26 | S6: f = 0.1, share with an 80 % drawdown | average waiting time about 3,700 flips | under 0.08 |
| 27 | S7: 25 flips watched, share of players betting above f_zero | needs 18 heads or more of 25, normal curve | about 0.15 |
| 28 | S7: 100 flips watched, the same | needs 70 heads or more of 100, normal curve | about 0.026 |
| 29 | S9: 1 + p log2 p + q log2 q | must equal G(f_best) / ln 2 = 0.0201355 / 0.693147 | 0.02905 |

Where I am least sure: 11, 14, 15, 20 and 22 to 26. They come from a smooth approximation of a walk that moves in jumps.


The first worker was stopped by accident. I am the second one. I changed nothing above this line. When I wrote this
block, `run.py` had no code for S4b and S10. The first worker's `results.json` and `flips_1000.json` were on the
disk; I had not opened them.

**S4b, the hill found by the machine.** The group's mean growth depends on one number only: w, the share of heads in
all its 300,000 flips. Its standard error is root(0.24 / 300,000) = 0.00089. The group's own hill has its top at 2w - 1.
The median player has about 180 wins of 300. That is exactly 60 %, so this player's curve is then exactly G(f).

| no. | number | how I get it | expected |
|---|---|---|---|
| 30 | S4b: share where the group's mean growth is largest | 2w - 1 = 0.2, standard error 0.0018, table step 0.01 | 0.20 |
| 31 | S4b: mean growth per flip at f = 0.2 | 0.0201355, standard error ln 1.5 x 0.00089 | 0.0201 give or take 0.0004 |
| 32 | S4b: first share above it where the median player ends below the start | 180 wins: just above 0.38939. With 179 wins it would be 0.38, with 181 wins 0.41 | 0.39 |
| 33 | S4b: largest gap between the group's mean and G(f), for f up to 0.5 | at f = 0.5: ln 3 x 0.00089 is one standard error | about 0.001, under 0.003 |

**S10, a made-up list of trades.** The list, chosen by hand, in per cent of the stake:
+4, -2, +7, +1, -5, +3, +12, -3, +2, -9, +6, +8, -1, +5, -4, +2, +9, -6, +4, -3.
Twelve gains (sum 63), eight losses (sum 33). Squares: 449 + 181 = 630.

| no. | number | how I get it | expected |
|---|---|---|---|
| 34 | S10: mean return m | 30 / 20 = 1.5 % | 0.015 |
| 35 | S10: mean squared return s2 | 630 / 20 / 10,000 | 0.00315 |
| 36 | S10: sketch of the best L, m / s2 | 0.015 / 0.00315 | 4.7619 |
| 37 | S10: best L | slope at L = 5 summed by hand over 20 trades (+0.0015046), one Newton step (curve -0.06698) | 5.022 |
| 38 | S10: growth per trade at the best L | 20 logarithms at L = 5 summed: 0.7604382 / 20, plus a tiny step | 0.038023 |
| 39 | S10: L with zero growth | 20 logarithms at L = 9 sum to +0.0275707, slope -0.47926, curve -0.27312, one corrected step | 9.057 |
| 40 | S10: sketch of that L, 2 x m / s2 | 2 x 4.7619 | 9.5238 |
| 41 | S10: L at which the worst trade takes everything | 1 / 0.09 | 11.111 |
| 42 | S10: the coin as a list: m, s2, sketches | (6 - 4) / 10, 10 / 10, m / s2, 2 x m / s2 | 0.2, 1, 0.2, 0.4 |
| 43 | S10: the coin as a list: best L, growth there, L with zero growth | must be the same as no. 1, 2 and 3 | 0.2, 0.0201355, 0.38939 |

So I expect the sketch to be close but not exact: about 5 % too low for the best L, about 5 % too high for the zero.

## Part 2. What the program gave (added after the run, 28 December 2026)

Rounded here for reading; every digit is in `results.json`. After my first run I added one more output to S5 ("bust" as
the paper counts it: under 2 dollars). I made no prediction for it. No number in this table changed. "Played" = random flips, "exact" = calculated without
randomness. "Yes" = as expected.

| no. | expected | the program | as expected? |
|---|---|---|---|
| 1 | 0.2 | 0.2 | yes |
| 2 | 0.0201355 | 0.0201355 (+2.034 % per flip) | yes |
| 3 | 0.38939 | 0.389391 | yes |
| 4 | 0.7470 | 0.74703 | yes |
| 5 | 71.19 | 71.1914 | yes |
| 6 | 122.31 | 122.3059 | yes |
| 7 | 0.61772 | 0.617719 | yes |
| 8 | 0.36690 | 0.366897 | yes |
| 9 | about 10,504 | 10,504.19 | yes |
| 10 | about 3.22 million | 3,220,637 | yes |
| 11 | 0.936 | played 0.93833, exact 0.93827 | nearly: 0.002 too low, see A |
| 12 | 0.8704 | played 0.87057, exact 0.8704 | yes |
| 13 | -0.000138 | -0.00013774 | yes |
| 14 | 0.939 | played 0.94189, exact 0.94168 | nearly: 0.003 too low, see A |
| 15 | 0.951 | played 0.95320, exact 0.95244 | nearly: 0.001 too low, see A |
| 16 | near 0.15, not 0.2 | 0.15 | yes |
| 17 | under 0.0002 | played 0.00018, exact 0.000205 | NO, by a hair, see B |
| 18 | about 0.13 | played 0.13127, exact 0.13168 | yes |
| 19 | about 0.75 | played 0.76637, exact 0.76593 | nearly: 0.016 too low, see C |
| 20 | about 0.40 | played 0.46202, exact 0.46491 | NO, see D |
| 21 | about 57 | played 57.21, exact 57.23 | yes |
| 22 | 0.43 | played 0.45283, exact 0.45067 | NO, 0.02 too low, see A |
| 23 | over 0.99 | played 1.0, exact 0.999999 | yes |
| 24 | about 0.87 | played 0.86275, exact 0.86206 | nearly: 0.008 too high, see E |
| 25 | about 0.87 | played 0.84448, exact 0.84307 | nearly: 0.027 too high, see E |
| 26 | under 0.08 | played 0.06735, exact 0.06652 | yes |
| 27 | about 0.15 | played 0.15214, exact 0.15355 | yes |
| 28 | about 0.026 | played 0.02592, exact 0.02478 | yes (the normal curve is a little too high) |
| 29 | 0.02905 | 0.0290494, both ways | yes |
| 30 | 0.20 | 0.20 (the group's own top is 0.19823) | yes |
| 31 | 0.0201 give or take 0.0004 | 0.019776 | yes: 0.99 standard errors low (59.911 % heads) |
| 32 | 0.39 | 0.39 (the median player has 180 wins) | yes |
| 33 | about 0.001, under 0.003 | 0.000974 | yes |
| 34, 35 | 0.015 and 0.00315 | 0.015 and 0.00315 | yes |
| 36, 40 | 4.7619 and 9.5238 | 4.7619 and 9.5238 | yes |
| 37 | 5.022 | 5.02243 | yes |
| 38 | 0.038023 | 0.0380228 | yes |
| 39 | 9.057 | 9.05660 | yes |
| 41 | 11.111 | 11.1111 | yes |
| 42 | 0.2, 1, 0.2, 0.4 | 0.2, 1, 0.2, 0.4 | yes |
| 43 | 0.2, 0.0201355, 0.38939 | 0.2, 0.0201355, 0.389391 | yes |

**Why the differences.** I tested A, D and E with extra code that is not part of `run.py`.

- **A (11, 14, 15, 22).** The formula moves the wall by 0.5826 step sizes. That number belongs to steps that follow a
  bell curve. The coin has only two steps, one up and one down. Test: I played walks with bell-curve steps of the same
  average and spread. They gave 0.936, 0.940, 0.950 and 0.432, which is what the formula says. So the formula is right for
  another kind of walk, and the coin is a little different.
- **B (17).** "Under 0.0002" was a rough guess without a formula. The exact value is 0.000205.
- **C (19).** A rough sum by hand. The exact calculation and a separate small program (0.7656) agree with each other.
- **D (20).** The sum by hand forgot something. When the money no longer covers the doubled bet, the player bets what is
  left. If that bet wins, the player is NOT back where the losing row began, but far below. Test without a time limit:
  if such a win paid everything back, 0.3999 would lose all; with the real rule it is 0.4650.
- **E (24, 25).** My average waiting times (149 and 150 flips) were too short; played, they are about 159 and 168. The
  curve 1 - exp(-300 / waiting time) is also only a sketch: a deep fall cannot happen in the first few flips.


I am the third worker. I add two sections, S1b and S5b. I changed nothing above this line. When I wrote this block,
`run.py` had no code for S1b and S5b. More logarithms used: none; ln 1.5 and ln 2 stand in Part 1.

| no. | number | how I get it | expected |
|---|---|---|---|
| 44 | S1b: step up after a win, f = 0.2 | ln 1.2 | 0.182322 |
| 45 | S1b: step down after a loss, f = 0.2 | -ln 0.8 | 0.223144 |
| 46 | S1b: step up after a win, f = 0.5 | ln 1.5 | 0.405465 |
| 47 | S1b: step down after a loss, f = 0.5 | -ln 0.5 = ln 2 | 0.693147 |
| 48 | S1b: one point more at f = 0.1, net of ten flips | 0.06 / 1.1 - 0.04 / 0.9 = 0.0545455 - 0.0444444 | +0.010101 |
| 49 | S1b: one point more at f = 0.2, net of ten flips | 0.06 / 1.2 - 0.04 / 0.8 = 0.05 - 0.05 | exactly 0 |
| 50 | S1b: one point more at f = 0.3, net of ten flips | 0.06 / 1.3 - 0.04 / 0.7 = 0.0461538 - 0.0571429 | -0.010989 |
| 51 | S1b: the exact change next to these three nets | the net, plus half the curve of G x 0.01 squared x 10 (curve -0.98969, -1.04167, -1.17136), plus a tiny third step | +0.009606, -0.000522, -0.011578 |
| 52 | S5b: 119 flips, f = 0.1, share at the cap | formula of no. 11 with 119 in place of 300; normal curve from a calculator | 0.382 |
| 53 | S5b: 119 flips, f = 0.15, share at the cap | same formula | 0.590 |
| 54 | S5b: 119 flips, f = 0.2, share at the cap | same formula | 0.651 |

What I expect from this: with 300 flips, 0.15 reaches the cap most often of these three. With 119 flips it is 0.2: less
time asks for a bigger bet. The formula was 0.001 to 0.003 too low at 300 flips (see A); I expect a gap of that kind
here too, perhaps a little larger, because at 119 flips many more players are still close to the cap.


| no. | expected | the program | as expected? |
|---|---|---|---|
| 44, 45 | 0.182322; 0.223144 | 0.182322; 0.223144 | yes |
| 46, 47 | 0.405465; 0.693147 | 0.405465; 0.693147 | yes |
| 48 | +0.010101 | +0.010101 | yes |
| 49 | exactly 0 | 0.0 | yes, see F |
| 50 | -0.010989 | -0.010989 | yes |
| 51 | +0.009606, -0.000522, -0.011578 | +0.009606, -0.000522, -0.011578 | yes |
| 52 | 0.382 | played 0.40355, exact 0.40134 | NO, 0.019 too low, see G |
| 53 | 0.590 | played 0.60271, exact 0.60152 | NO, 0.012 too low, see G |
| 54 | 0.651 | played 0.65939, exact 0.65817 | nearly: 0.007 too low, see G |

- **F (49).** My first run gave 0.000000000000000007, because a computer rounds in the 17th digit. I now reckon the simple
  sums of S1b in fractions, and zero is zero. This is the only thing I changed after my first run.
- **G (52 to 54).** The order is as I expected (of these three, 0.2 is best with 119 flips and 0.15 with 300), but the gap is
  larger than I expected. The reason is the one in A. Test with extra code: walks with bell-curve steps gave 0.385, 0.591 and
  0.651, which is what the formula says; walks with the coin's two steps gave 0.402, 0.601 and 0.659, as the program does.


I am the fourth worker. I add four sections: S1c, S3b, S5c, S6b. I changed nothing above this line. When I wrote this
block, `run.py` had no code for them. **What I had already seen:** the old `results.json`, and the two reviews of the
script. They name some of these numbers from their own sums: "230 heads, 1 player in 1.3 billion" for 99 % of the
average, "near 245 heads", 209 heads for the luckiest stored player, player 988, 69.7 steps, 14.7 halvings, and
48 / 52 / 35 % for no. 65. So no. 60 is not a free guess. The others I worked out myself, as the table says.

One word in my brief cannot be meant as written: "the smallest k such that the players with k heads or more carry at
least half" is always 0, because all players together carry everything. I take the LARGEST such k.

Tool for no. 55 to 57: weigh every player by the end sum. A bet of half turns the chances 0.6 and 0.4 into 0.6 x 1.5 = 0.9
and 0.4 x 0.5 = 0.2, so the heads of the weighted players follow a coin with chance 0.9 / 1.1 = 9/11. In 300 flips:
average 245.45, spread 6.680.

| no. | number | how I get it | expected |
|---|---|---|---|
| 55 * | S3b: heads where the average lives | most likely number of heads of the 9/11 coin: 301 x 9/11 = 246.27, rounded down | 246 |
| 56 * | S3b: heads needed for 99 % of the average | normal curve with a correction for the lean: 230 or more carry 0.9898, 229 or more about 0.993 | 229 (230 just misses) |
| 57 * | S3b: chance of that many heads; one player in | Stirling: chance of exactly 230 is 4.34e-10, of exactly 229 is 9.4e-10; the tail above 230 adds a factor of 1.80 | 1.7e-9; one in about 580 million (for 230: one in about 1.3 billion) |
| 58 | S3b: heads needed for half of the average | normal curve with the same correction: 246 or more carry 0.504 | 246, by a hair |
| 59 | S3b: end sum at 246 heads | ln 25 + 246 ln 1.5 - 54 ln 2 = 65.5333 | 2.89e28 dollars |
| 60 * | S3b: most heads among the 1,000 | normal curve: about 207; the reviews counted 209 | 209 |
| 61 * | S6b: end sum of the chosen player at 0.2 | 180 heads, so S3's median x 25 | 10,504.19 |
| 62 | S6b: which player the rule chooses | a review gives 988 falls of 90 % and 61 %, the same as S6's middle | probably 988 |
| 63 * | S1c: steps of one per cent in a doubling | 0.6931472 / 0.00995033 | 69.661 |
| 64 * | S1c: halvings or doublings of the middle player, bets 0.5, 0.2, 0.1 | 300 x (-0.0339798, 0.0201355, 0.0150419) / 0.6931472 | -14.707, +8.715, +6.510 |
| 65 | S5c: of those who reach 250: above 250 at the end, bets 0.2 and 0.4 | S3's chance above ten times / S5's share at the cap: 0.8684 / 0.9383, 0.3412 / 0.7026 | 0.925 and 0.486 |
| 66 | S5c: of those who reach 250: below the start at the end | (S3's chance below the start - S5's share under the start) / S5's share at the cap | 0.013 and 0.339 |
| 67 * | S1c: the twin of 0.30 left of the top | G(0.3) = 0.0147486, G(0.1) is 0.0002933 higher; slope at 0.1 is 0.10101, curve -0.98969 | 0.09714 |
| 68 * | S5c: median end sum of all players without a maximum, bets 0.2 and 0.4 | S3's median x 25; whole cents may move it a little, more at 0.4, where the sums are small | 10,504 within 0.2 %; 12.00 within 1 % |


| no. | expected | the program | as expected? |
|---|---|---|---|
| 55 * | 246 | 246 | yes |
| 56 * | 229 (230 just misses) | 229 carry 0.99311; 230 carry 0.98991 | yes |
| 57 * | 1.7e-9; one in about 580 million (230: 1.3 billion) | 1.7199e-9; one in 581,435,066 (230: 1,274,666,890) | yes |
| 58 | 246, by a hair | 246 (they carry 0.50364) | yes |
| 59 | 2.89e28 | 2.8891e28 | yes |
| 60 * | 209 | 209 (player 816, the only one) | yes, but I had read it |
| 61 * | 10,504.19 | 10,504.19 | yes |
| 62 | probably 988 | 988, first of 56 candidates | yes |
| 63 * | 69.661 | 69.6607 | yes |
| 64 * | -14.707, +8.715, +6.510 | -14.7067, +8.7148, +6.5103 | yes |
| 65 | 0.925 and 0.486 | 0.92549 and 0.48120 | the second nearly: 0.005 too high, see H |
| 66 | 0.013 and 0.339 | 0.01229 and 0.35592 | the second NO, 0.017 too low, see H |
| 67 * | 0.09714 | 0.0971363 | yes |
| 68 * | 10,504 within 0.2 %; 12.00 within 1 % | 10,504.37 (+0.002 %); 11.86 (-1.16 %) | the first yes; the second NO, by a hair, see H |

- **H (65, 66, 68, only at a bet of 0.4).** I divided numbers of two different games: S3 knows no smallest coin, S5 plays in whole
  cents and the smallest bet is 1 cent. At a bet of 0.4 many players sink to a few cents, and there a bet of 1 cent takes a
  large part or all. Test with extra code: without cents, exact, 0.7079 of the players reach 250 dollars; of these 0.4821 end
  above it and 0.3503 below the start. In whole cents, on the played flips, 27 % of all players have nothing left at flip 300,
  also 8.6 % of those with exactly 180 heads. That pulls the median from 12.00 down to 11.86. At 0.2 the cents do not matter.
- After my first run I changed only line breaks in `run.py`. No number changed.


I am the fifth worker. I add two sections, S8b and S1d, both exact, without random flips. I changed nothing above this
line. When I wrote this block, `run.py` had no code for them. **What I had already seen:** the old `results.json`, and my
brief, which itself names the numbers of no. 77, 79 and 80. I worked them out again by hand, but they are not free guesses.
q = 1 - p. The three bets: A = (chance 0.5, pays 2, bet 0.25), B = (0.25, 5, 0.10), C = (0.6, 1, 0.20).

| no. | number | how I get it | expected: A; B; C |
|---|---|---|---|
| 69 * | S8b: win takes 1 to, before | 1 + b f | 1.50; 1.50; 1.20 |
| 70 * | S8b: win takes 1 to, after | 1 + b (f + 0.01) | 1.52; 1.55; 1.21 |
| 71 * | S8b: each win larger by | 0.02 / 1.50; 0.05 / 1.50; 0.01 / 1.20 | 0.0133333; 0.0333333; 0.0083333 |
| 72 * | S8b: each loss deeper by | 0.01 / 0.75; 0.01 / 0.90; 0.01 / 0.80 | 0.0133333; 0.0111111; 0.0125 |
| 73 * | S8b: wins side per flip | p x no. 71 | 0.0066667; 0.0083333; 0.005 |
| 74 * | S8b: losses side per flip | q x no. 72 | 0.0066667; 0.0083333; 0.005 |
| 75 * | S8b: net per flip | 73 - 74 | exactly 0, three times |
| 76 | S8b: exact change of growth per flip | half the curve of G x 0.01 squared (curve -1.777778, -3.703704, -1.041667), plus the third step (0, +0.00000274, about 0) | -0.00008890; -0.00018252; -0.0000522 |

| no. | number | how I get it | expected |
|---|---|---|---|
| 77 * | S1d: in hundredths at 0.5: up, down, 0.6 of up, 0.4 of down, average | 100 x (ln 1.5, ln 2), then 0.6 x 40.5465 and 0.4 x 69.3147 | 40.55, 69.31, 24.33, 27.73, -3.40 |
| 78 * | S1d: flips of average growth that one loss costs, at 0.20 | 0.2231436 / 0.0201355 | 11.082 |
| 79 * | S1d: the toll at 20 %: win, short by, loss, long by, together | 100 x ln 1.2 = 18.2322; -100 x ln 0.8 = 22.3144; together also -100 x ln 0.96 | 18.23, 1.77, 22.31, 2.31, 4.08 |
| 80 * | S1d: the corner; half of it | 100 x 0.2 x 0.2; half | 4.00; 2.00 |
| 81 | S1d: flips one loss costs, at 0.05, 0.10, 0.30 | 0.0512933 / 0.0087568; 0.1053605 / 0.0150419; 0.3566749 / 0.0147486 | 5.858; 7.004 or 7.005; 24.18 |
| 82 | S1d: flips one win gives, at 0.05, 0.10, 0.20, 0.30 | the same with ln(1 + f); check: 0.6 x this - 0.4 x the flips of a loss = 1 | 5.572; 6.336; 9.055; 17.79 |
| 83 | S1d: in hundredths at 0.2 and at 0.1 | as no. 77 | 18.23, 22.31, 10.94, 8.93, 2.01; and 9.53, 10.54, 5.72, 4.21, 1.50 |

What I expect to need care: sums of rounded numbers. At 0.1 the rounded parts give 5.72 - 4.21 = 1.51, but the true average
rounds to 1.50. And 0.4 x the rounded 69.31 is 27.724, which rounds to 27.72, not to 27.73.


| no. | expected | the program | as expected? |
|---|---|---|---|
| 69, 70 * | 1.50, 1.50, 1.20; 1.52, 1.55, 1.21 | the same | yes |
| 71 * | 0.0133333; 0.0333333; 0.0083333 | 0.0133333; 0.0333333; 0.0083333 | yes |
| 72 * | 0.0133333; 0.0111111; 0.0125 | 0.0133333; 0.0111111; 0.0125 | yes |
| 73, 74 * | 0.0066667; 0.0083333; 0.005, on both sides | the same, on both sides | yes |
| 75 * | exactly 0, three times | 0.0, three times | yes (reckoned in fractions, see F) |
| 76 | -0.00008890; -0.00018252; -0.0000522 | -0.00008890; -0.00018252; -0.00005223 | yes |
| 77 * | 40.55, 69.31, 24.33, 27.73, -3.40 | 40.5465, 69.3147, 24.3279, 27.7259, -3.3980; rounded the same | yes |
| 78 * | 11.082 | 11.0821 | yes |
| 79 * | 18.23, 1.77, 22.31, 2.31, 4.08 | 18.2322, 1.7678, 22.3144, 2.3144, 4.0822; rounded the same | yes |
| 80 * | 4.00; 2.00 | 4.0; 2.0 | yes |
| 81 | 5.858; 7.004 or 7.005; 24.18 | 5.8576; 7.0045; 24.1837 | yes |
| 82 | 5.572; 6.336; 9.055; 17.79 | 5.5717; 6.3363; 9.0547; 17.7891 | yes |
| 83 | 18.23, 22.31, 10.94, 8.93, 2.01; 9.53, 10.54, 5.72, 4.21, 1.50 | the same, rounded | yes |

After my first two runs I changed one line break in `run.py`, and ran it twice more. No number changed.
