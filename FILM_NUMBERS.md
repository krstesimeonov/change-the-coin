# Every number of the film, checked

Written by `film_numbers.py` from `results.json` and `flips_1000.json`. Do not edit it: run `python3 film_numbers.py`.

- **In the film:** the words of the voice, or `(screen)` and what stands on the screen.
- **Value:** what the sum in the next column gives, up to ten digits. `results.json` holds all digits.
- **Where it comes from:** a key of `results.json`, or a small sum with such keys. `x` is times, `^` is to the power of.
  `[share_bet=0.4, flips=300]` picks the row of a table. A page number: the number stands in that paper.
- **Rounded to:** the last place the film says. "under", "over" and "between" are the film's own words ("just under
  thirty-nine", "over twenty-five thousand", "four or five"): then the value must also lie on that side.
  0.5 and 0.25 mean the nearest half or quarter, where the film says "three and a half" or "one and a quarter".
- Hundredths: a place on the film's ruler (the logarithm) times 100.
- Not listed: what a question starts with (a bet size on the dial, a hundred dollars, ten flips), the marks of the
  scales, heights that are drawn without a number, and a number that is only repeated a moment later.


## The hook and the question

| no. | in the film | film | value | where it comes from | rounded to | agrees |
|---|---|---|---|---|---|---|
| 1 | Sixty-one people | 61 | in the paper | Haghani and Dewey 2016, p. 1 | | |
| 2 | twenty-eight percent of them went broke | 28 % | in the paper | Haghani and Dewey 2016, p. 3 | | |
| 3 | (screen) seventeen red dots of 61: our count, the paper prints only 28 % | 28 | 27.86885246 | `100 x 17 / 61` | 1 | yes |
| 4 | heads, sixty percent of the time | 60 %, in bold | in the paper | Haghani and Dewey 2016, p. 1 | | |
| 5 | twenty-five dollars | $25 | in the paper | Haghani and Dewey 2016, p. 1 | | |
| 6 | half an hour | thirty minutes | in the paper | Haghani and Dewey 2016, p. 2 | | |
| 7 | under two dollars left | less than $2 | in the paper | Haghani and Dewey 2016, p. 3, footnote 7 | | |
| 8 | A dollar on heads wins sixty times in a hundred | 60 | 60 | `100 x S0_meta.rules.chance_of_heads` | 1 | yes |
| 9 | loses forty | 40 | 40 | `100 - 100 x S0_meta.rules.chance_of_heads` | 1 | yes |
| 10 | on average it earns twenty cents | 20 | 20 | `100 x S2_small_cases.bet_everything_from_1[flips=1].average_end_sum - 100` | 1 | yes |
| 11 | every dollar held back is twenty cents thrown away | 20 | 20 | `100 x S2_small_cases.bet_everything_from_1[flips=1].average_end_sum - 100` | 1 | yes |
| 12 | (screen) a bet of $5 gains +$1 on average | 1 | 1 | `5 x (2 x S0_meta.rules.chance_of_heads - 1)` | 1 | yes |
| 13 | (screen) a bet of $10 gains +$2 on average | 2 | 2 | `10 x (2 x S0_meta.rules.chance_of_heads - 1)` | 1 | yes |
| 14 | (screen) a bet of $15 gains +$3 on average | 3 | 3 | `15 x (2 x S0_meta.rules.chance_of_heads - 1)` | 1 | yes |
| 15 | (screen) a bet of $25 gains +$5 on average | 5 | 5 | `25 x (2 x S0_meta.rules.chance_of_heads - 1)` | 1 | yes |
| 16 | (screen) still in the game after flip 1: 600 | 600 | 600 | `1000 x S2_small_cases.bet_everything_from_1[flips=1].chance_to_still_have_money` | 1 | yes |
| 17 | (screen) still in the game after flip 2: 360 | 360 | 360 | `1000 x S2_small_cases.bet_everything_from_1[flips=2].chance_to_still_have_money` | 1 | yes |
| 18 | (screen) still in the game after flip 3: 216 | 216 | 216 | `1000 x S2_small_cases.bet_everything_from_1[flips=3].chance_to_still_have_money` | 1 | yes |
| 19 | (screen) still in the game after flip 4: 130 | 130 | 129.6 | `1000 x S2_small_cases.bet_everything_from_1[flips=4].chance_to_still_have_money` | 1 | yes |
| 20 | (screen) still in the game after flip 5: 78 | 78 | 77.76 | `1000 x S2_small_cases.bet_everything_from_1[flips=5].chance_to_still_have_money` | 1 | yes |
| 21 | (screen) still in the game after flip 6: 47 | 47 | 46.656 | `1000 x S2_small_cases.bet_everything_from_1[flips=6].chance_to_still_have_money` | 1 | yes |
| 22 | (screen) still in the game after flip 7: 28 | 28 | 27.9936 | `1000 x S2_small_cases.bet_everything_from_1[flips=7].chance_to_still_have_money` | 1 | yes |
| 23 | (screen) still in the game after flip 8: 17 | 17 | 16.79616 | `1000 x S2_small_cases.bet_everything_from_1[flips=8].chance_to_still_have_money` | 1 | yes |
| 24 | (screen) still in the game after flip 9: 10 | 10 | 10.077696 | `1000 x S2_small_cases.bet_everything_from_1[flips=9].chance_to_still_have_money` | 1 | yes |
| 25 | Of a thousand players, about six make it | 6 | 6.0466176 | `1000 x S2_small_cases.bet_everything_from_1[flips=10].chance_to_still_have_money` | 1 | yes |
| 26 | over twenty-five thousand dollars | 25,000 | 25,600 | `25 x S2_small_cases.bet_everything_from_1[flips=10].end_sum_if_so` | 1000, over | yes |
| 27 | (screen) $25,600 | 25,600 | 25,600 | `25 x S2_small_cases.bet_everything_from_1[flips=10].end_sum_if_so` | 1 | yes |
| 28 | (screen) the rest: 994 | 994 | 993.9533824 | `1000 - 1000 x S2_small_cases.bet_everything_from_1[flips=10].chance_to_still_have_money` | 1 | yes |
| 29 | About six times what they started with | 6 | 6.191736422 | `S2_small_cases.bet_everything_from_1[flips=10].average_end_sum` | 1 | yes |
| 30 | (screen) average: $155 | 155 | 154.7934106 | `25 x S2_small_cases.bet_everything_from_1[flips=10].average_end_sum` | 1 | yes |
| 31 | Eighteen of the sixty-one did: everything, on a single flip | 18 | in the paper | Haghani and Dewey 2016, p. 3 | | |
| 32 | at about twice that size, the typical player loses | 2 | 1.946953417 | `S1_one_flip.coin_60.share_with_zero_growth / S1_one_flip.coin_60.best_share` | 1 | yes |

## Money multiplies

| no. | in the film | film | value | where it comes from | rounded to | agrees |
|---|---|---|---|---|---|---|
| 33 | A hundred fifty | 150 | 150 | `S2_small_cases.two_flips_half_bet_from_100.orders[order=HT].money_after_each_flip[0]` | 1 | yes |
| 34 | then seventy-five | 75 | 75 | `S2_small_cases.two_flips_half_bet_from_100.orders[order=HT].money_after_each_flip[1]` | 1 | yes |
| 35 | (screen) the loss first: $50 | 50 | 50 | `S2_small_cases.two_flips_half_bet_from_100.orders[order=TH].money_after_each_flip[0]` | 1 | yes |
| 36 | (screen) then the win: $75 | 75 | 75 | `S2_small_cases.two_flips_half_bet_from_100.orders[order=TH].money_after_each_flip[1]` | 1 | yes |
| 37 | fifteen times five, seventy-five | 75 | 75 | `15 x 5` | 1 | yes |
| 38 | one corner, five by five (25 of 100 small squares) | 25 | 25 | `100 - S2_small_cases.one_win_one_loss_from_100[0.5]` | 1 | yes |
| 39 | Bet a tenth: the corner is a hundredth | 1 | 1 | `100 - S2_small_cases.one_win_one_loss_from_100[0.1]` | 1 | yes |
| 40 | Bet a fifth: four hundredths | 4 | 4 | `100 - S2_small_cases.one_win_one_loss_from_100[0.2]` | 1 | yes |
| 41 | The most likely result: six heads | 6 | 6 | `heads_with_the_largest_chance(S2_small_cases.ten_flips_from_100[0.5].rows)` | 1 | yes |
| 42 | A hundred dollars become seventy-one | 71 | 71.19140625 | `S2_small_cases.ten_flips_from_100[0.5].end_sum_for_6_wins` | 1 | yes |
| 43 | you lost twenty-nine percent | 29 | 28.80859375 | `100 - S2_small_cases.ten_flips_from_100[0.5].end_sum_for_6_wins` | 1 | yes |
| 44 | each pair costs a quarter | 0.25 | 0.25 | `1 - S1c_counting_steps.six_wins_and_four_losses_at_half.one_pair_leaves` | 0.01 | yes |
| 45 | (screen) two pairs leave 56 | 56 | 56.25 | `100 x S1c_counting_steps.six_wins_and_four_losses_at_half.one_pair_leaves ^ 2` | 1 | yes |
| 46 | (screen) three pairs leave 42 | 42 | 42.1875 | `100 x S1c_counting_steps.six_wins_and_four_losses_at_half.one_pair_leaves ^ 3` | 1 | yes |
| 47 | (screen) four pairs leave 32 | 32 | 31.640625 | `100 x S1c_counting_steps.six_wins_and_four_losses_at_half.four_pairs_leave` | 1 | yes |
| 48 | (screen) one more win: 47 | 47 | 47.4609375 | `100 x S1c_counting_steps.six_wins_and_four_losses_at_half.four_pairs_leave x 1.5` | 1 | yes |
| 49 | (screen) two more wins: 71 | 71 | 71.19140625 | `100 x S1c_counting_steps.six_wins_and_four_losses_at_half.together` | 1 | yes |
| 50 | sixty-two players in a hundred end below their start | 62 | 61.77193984 | `100 x S2_small_cases.ten_flips_from_100[0.5].chance_to_end_below_the_start` | 1 | yes |
| 51 | (screen) no win in ten flips: $0.10 | 0.10 | 0.09765625 | `S2_small_cases.ten_flips_from_100[0.5].rows[wins=0].end_sum` | 0.01 | yes |
| 52 | (screen) ten wins in ten flips: $5,767 | 5,767 | 5,766.503906 | `S2_small_cases.ten_flips_from_100[0.5].rows[wins=10].end_sum` | 1 | yes |
| 53 | the average is two point six times your money | 2.6 | 2.59374246 | `S2_small_cases.ten_flips_from_100[0.5].average_end_sum / 100` | 0.1 | yes |
| 54 | (screen) the average: $259 | 259 | 259.374246 | `S2_small_cases.ten_flips_from_100[0.5].average_end_sum` | 1 | yes |
| 55 | (screen) the lucky few: 17 of 100 | 17 | 16.72897536 | `100 x (S2_small_cases.ten_flips_from_100[0.5].rows[wins=8].chance + S2_small_cases.ten_flips_from_100[0.5].rows[wins=9].chance + S2_small_cases.ten_flips_from_100[0.5].rows[wins=10].chance)` | 1 | yes |
| 56 | three hundred multiplications in a row | 300 | 300 | `S0_meta.rules.most_flips` | 1 | yes |

## The right ruler

| no. | in the film | film | value | where it comes from | rounded to | agrees |
|---|---|---|---|---|---|---|
| 57 | one mark from one to two | 1 | 1 | `2 - 1` | 1 | yes |
| 58 | four from four to eight | 4 | 4 | `8 - 4` | 1 | yes |
| 59 | One percent up is a tiny step: call it one hundredth | 1 | 0.9950330853 | `100 x S1b_steps_and_nudge.steps_table[share_bet=0.01].step_up_after_a_win` | 1 | yes |
| 60 | How many gains of one percent make a doubling? ... about seventy | 70 | 69.66071689 | `S1c_counting_steps.one_percent_steps_in_a_doubling` | 1 | yes |
| 61 | (screen) 10 gains of 1 % make 1.10 | 1.10 | 1.104622125 | `1.01 ^ 10` | 0.01 | yes |
| 62 | (screen) 30 gains of 1 % make 1.35 | 1.35 | 1.347848915 | `1.01 ^ 30` | 0.01 | yes |
| 63 | (screen) 50 gains of 1 % make 1.64 | 1.64 | 1.644631822 | `1.01 ^ 50` | 0.01 | yes |
| 64 | (screen) 70 gains of 1 % make 2.01 | 2.01 | 2.006763368 | `1.01 ^ 70` | 0.01 | yes |
| 65 | a doubling is about seventy hundredths | 70 | 69.31471806 | `100 x S1b_steps_and_nudge.steps_table[share_bet=0.5].step_down_after_a_loss` | 10 | yes |
| 66 | More exactly sixty-nine | 69 | 69.31471806 | `100 x S1b_steps_and_nudge.steps_table[share_bet=0.5].step_down_after_a_loss` | 1 | yes |
| 67 | (screen) 69.3 | 69.3 | 69.31471806 | `100 x S1b_steps_and_nudge.steps_table[share_bet=0.5].step_down_after_a_loss` | 0.1 | yes |
| 68 | a one percent step is a hair short of a hundredth | 1 | 0.9950330853 | `100 x S1b_steps_and_nudge.steps_table[share_bet=0.01].step_up_after_a_win` | 1, under | yes |
| 69 | only forty and a half hundredths | 40.5 | 40.54651081 | `100 x S1b_steps_and_nudge.steps_table[share_bet=0.5].step_up_after_a_win` | 0.1 | yes |
| 70 | (screen) $1.50 after forty-one steps of 1 % | 1.50 | 1.503752371 | `1.01 ^ 41` | 0.01 | yes |
| 71 | a whole doubling down, sixty-nine | 69 | 69.31471806 | `100 x S1b_steps_and_nudge.steps_table[share_bet=0.5].step_down_after_a_loss` | 1 | yes |
| 72 | (screen) the lost quarter, as a length: 28.8 | 28.8 | 28.76820725 | `-100 x S1b_steps_and_nudge.steps_table[share_bet=0.5].one_win_and_one_loss_together` | 0.1 | yes |
| 73 | eighteen up | 18 | 18.23215568 | `100 x S1b_steps_and_nudge.steps_table[share_bet=0.2].step_up_after_a_win` | 1 | yes |
| 74 | (screen) 18.2 | 18.2 | 18.23215568 | `100 x S1b_steps_and_nudge.steps_table[share_bet=0.2].step_up_after_a_win` | 0.1 | yes |
| 75 | twenty-two down | 22 | 22.31435513 | `100 x S1b_steps_and_nudge.steps_table[share_bet=0.2].step_down_after_a_loss` | 1 | yes |
| 76 | (screen) 22.3 | 22.3 | 22.31435513 | `100 x S1b_steps_and_nudge.steps_table[share_bet=0.2].step_down_after_a_loss` | 0.1 | yes |
| 77 | (screen) the step down at a bet of 60 %: 92 | 92 | 91.62907319 | `100 x S1b_steps_and_nudge.steps_table[share_bet=0.6].step_down_after_a_loss` | 1 | yes |
| 78 | (screen) the step down at a bet of 80 %: 161 | 161 | 160.9437912 | `100 x S1b_steps_and_nudge.steps_table[share_bet=0.8].step_down_after_a_loss` | 1 | yes |
| 79 | (screen) the step down at a bet of 90 %: 230 | 230 | 230.2585093 | `100 x S1b_steps_and_nudge.steps_table[share_bet=0.9].step_down_after_a_loss` | 1 | yes |
| 80 | (screen) the step down at a bet of 95 %: 300 | 300 | 299.5732274 | `100 x S1b_steps_and_nudge.steps_table[share_bet=0.95].step_down_after_a_loss` | 1 | yes |
| 81 | (screen) the step down at a bet of 99 %: 461 | 461 | 460.5170186 | `100 x S1b_steps_and_nudge.steps_table[share_bet=0.99].step_down_after_a_loss` | 1 | yes |
| 82 | In every ten, about six go up (stored player 81, first ten flips) | 6 | 6 | `heads_of_player(81, 10)` | 1 | yes |
| 83 | six tenths of the up step | 0.6 | 0.6 | `S0_meta.rules.chance_of_heads` | 0.1 | yes |
| 84 | minus four tenths of the down step | 0.4 | 0.4 | `1 - S0_meta.rules.chance_of_heads` | 0.1 | yes |
| 85 | the up steps bring a little over twenty-four | 24 | 24.32790649 | `S1d_more_counts.in_hundredths[share_bet=0.5].six_tenths_of_the_up_step` | 1, over | yes |
| 86 | (screen) 24.3 | 24.3 | 24.32790649 | `S1d_more_counts.in_hundredths[share_bet=0.5].six_tenths_of_the_up_step` | 0.1 | yes |
| 87 | the down steps take nearly twenty-eight | 28 | 27.72588722 | `S1d_more_counts.in_hundredths[share_bet=0.5].four_tenths_of_the_down_step` | 1, under | yes |
| 88 | (screen) 27.7 | 27.7 | 27.72588722 | `S1d_more_counts.in_hundredths[share_bet=0.5].four_tenths_of_the_down_step` | 0.1 | yes |
| 89 | The walk loses nearly three and a half hundredths a flip | 3.5 | 3.397980736 | `-100 x S1_one_flip.growth_at[0.5]` | 0.5, under | yes |
| 90 | (screen) -3.4 | -3.4 | -3.397980736 | `100 x S1_one_flip.growth_at[0.5]` | 0.1 | yes |
| 91 | Three hundred flips lose about a thousand hundredths | 1,000 | 1,019.394221 | `-300 x 100 x S1_one_flip.growth_at[0.5]` | 100 | yes |
| 92 | (screen) 300 x 3.4 = 1,020 | 1,020 | 1,019.394221 | `-300 x 100 x S1_one_flip.growth_at[0.5]` | 10 | yes |
| 93 | almost fifteen halvings | 15 | 14.70674987 | `-1 x S1c_counting_steps.three_bets[share_bet=0.5].halvings_or_doublings_of_the_middle_player` | 1, under | yes |
| 94 | Twenty-five dollars become a tenth of a cent | 0.1 | 0.09349043037 | `100 x 25 x S3_many_flips.table_start_is_1[share_bet=0.5, flips=300].median` | 0.1 | yes |
| 95 | (screen) $0.001 | 0.001 | 0.0009349043037 | `25 x S3_many_flips.table_start_is_1[share_bet=0.5, flips=300].median` | 0.001 | yes |
| 96 | At ten percent the average step is plus one and a half hundredths | 1.5 | 1.504190162 | `100 x S1_one_flip.growth_at[0.1]` | 0.1 | yes |
| 97 | (screen) 9.5 up | 9.5 | 9.53101798 | `100 x S1b_steps_and_nudge.steps_table[share_bet=0.1].step_up_after_a_win` | 0.1 | yes |
| 98 | (screen) 10.5 down | 10.5 | 10.53605157 | `100 x S1b_steps_and_nudge.steps_table[share_bet=0.1].step_down_after_a_loss` | 0.1 | yes |
| 99 | a hundred and eighty in three hundred | 180 | 180 | `S4b_hill_from_the_flips.median_wins` | 1 | yes |
| 100 | exactly six in ten | 6 | 6 | `10 x S4b_hill_from_the_flips.median_wins / S4b_hill_from_the_flips.flips` | 1 | yes |
| 101 | (screen) 180 up, 120 down | 120 | 120 | `S4b_hill_from_the_flips.flips - S4b_hill_from_the_flips.median_wins` | 1 | yes |
| 102 | The average says sixty-five trillion dollars | 65 | 65.4252749 | `S3b_who_holds_the_average.average_end_sum / 10 ^ 12` | 1 | yes |
| 103 | The middle player holds a tenth of a cent | 0.1 | 0.09349043037 | `100 x S3b_who_holds_the_average.median_end_sum` | 0.1 | yes |
| 104 | the luckiest of my thousand holds only a thousandth of it | 0.001 | 0.0009807040973 | `S3b_who_holds_the_average.among_the_1000_stored_players.end_sum_of_the_luckiest / S3b_who_holds_the_average.average_end_sum` | 0.001 | yes |
| 105 | Nearly all of it (1 = all) | 1.0 | 0.9931132698 | `S3b_who_holds_the_average.99_percent_of_the_average.share_of_the_average_they_carry` | 0.1, under | yes |
| 106 | rarer than one player in five hundred million | 500 | 581.4350661 | `S3b_who_holds_the_average.99_percent_of_the_average.one_player_in / 10 ^ 6` | 100, over | yes |
| 107 | (screen) 229 heads or more | 229 | 229 | `S3b_who_holds_the_average.99_percent_of_the_average.heads_needed_for_99_percent_of_the_average` | 1 | yes |
| 108 | (screen) 1 player in 580 million | 580 | 581.4350661 | `S3b_who_holds_the_average.99_percent_of_the_average.one_player_in / 10 ^ 6` | 10 | yes |

## The hill

| no. | in the film | film | value | where it comes from | rounded to | agrees |
|---|---|---|---|---|---|---|
| 109 | (screen) 20 % of $25 is $5 | 5 | 5 | `25 x 0.2` | 1 | yes |
| 110 | (screen) 40 % of $25 is $10 | 10 | 10 | `25 x 0.4` | 1 | yes |
| 111 | A thousand players | 1,000 | 1,000 | `S4b_hill_from_the_flips.players` | 1 | yes |
| 112 | three hundred stored flips each | 300 | 300 | `S4b_hill_from_the_flips.flips` | 1 | yes |
| 113 | two percent growth per flip | 2 | 2.03396005 | `S1_one_flip.table[share_bet=0.2].typical_percent_per_flip` | 1 | yes |
| 114 | (screen) +2.0% a flip | 2.0 | 2.03396005 | `S1_one_flip.table[share_bet=0.2].typical_percent_per_flip` | 0.1 | yes |
| 115 | twenty-five dollars become about ten thousand five hundred | 10,500 | 10,504.19405 | `25 x S3_many_flips.table_start_is_1[share_bet=0.2, flips=300].median` | 100 | yes |
| 116 | (screen) $10,504 | 10,504 | 10,504.19405 | `25 x S3_many_flips.table_start_is_1[share_bet=0.2, flips=300].median` | 1 | yes |
| 117 | Four or five players in a hundred still end below the start | 4 or 5 | 4.434642114 | `100 x S3_many_flips.table_start_is_1[share_bet=0.2, flips=300].chance_below_start` | 1, between | yes |
| 118 | (screen) at thirty percent: $2,087 | 2,087 | 2,086.93165 | `25 x S3_many_flips.table_start_is_1[share_bet=0.3, flips=300].median` | 1 | yes |
| 119 | Just under thirty-nine percent: the dot touches the ground | 39 | 38.93906833 | `100 x S1_one_flip.coin_60.share_with_zero_growth` | 1, under | yes |
| 120 | (screen) 38.9% | 38.9 | 38.93906833 | `100 x S1_one_flip.coin_60.share_with_zero_growth` | 0.1 | yes |
| 121 | At forty percent the middle player's twenty-five dollars end as twelve | 12 | 11.99876304 | `25 x S3_many_flips.table_start_is_1[share_bet=0.4, flips=300].median` | 1 | yes |
| 122 | Thirty percent stands at almost the same height as ten (1 = the same) | 1.0 | 0.9804997718 | `S1_one_flip.growth_at[0.3] / S1_one_flip.growth_at[0.1]` | 0.1, under | yes |
| 123 | (screen) 9.7% | 9.7 | 9.713629515 | `100 x S1c_counting_steps.twin_of_30_percent` | 0.1 | yes |
| 124 | (screen) below half the start at 10 %: 10 in 100 | 10 | 10.43624931 | `100 x S6_ride.table[share_bet=0.1].exact.share_ever_below_half_of_the_start` | 1 | yes |
| 125 | (screen) below half the start at 30 %: 74 in 100 | 74 | 74.15388125 | `100 x S6_ride.table[share_bet=0.3].exact.share_ever_below_half_of_the_start` | 1 | yes |
| 126 | five dollars of twenty-five is the top | 5 | 5 | `25 x S1_one_flip.coin_60.best_share` | 1 | yes |
| 127 | Ten dollars is past the ground (the ground lies under it) | 10 | 9.734767083 | `25 x S1_one_flip.coin_60.share_with_zero_growth` | 1, under | yes |
| 128 | Their average bet was fifteen percent | 15 % | in the paper | Haghani and Dewey 2016, p. 3 | | |

## The top of the hill

| no. | in the film | film | value | where it comes from | rounded to | agrees |
|---|---|---|---|---|---|---|
| 129 | a win turns each dollar into a dollar twenty | 1.20 | 1.2 | `S1b_steps_and_nudge.nudge_one_more_point[share_bet=0.2].win_takes_1_to_before` | 0.01 | yes |
| 130 | A loss turns it into eighty cents | 0.80 | 0.8 | `S1b_steps_and_nudge.nudge_one_more_point[share_bet=0.2].loss_takes_1_to_before` | 0.01 | yes |
| 131 | A win gives a dollar twenty-one | 1.21 | 1.21 | `S1b_steps_and_nudge.nudge_one_more_point[share_bet=0.2].win_takes_1_to_after` | 0.01 | yes |
| 132 | one part in a hundred and twenty | 120 | 120 | `1 / S1b_steps_and_nudge.nudge_one_more_point[share_bet=0.2].each_win_larger_by` | 1 | yes |
| 133 | zero point eight three percent | 0.83 | 0.8333333333 | `100 x S1b_steps_and_nudge.nudge_one_more_point[share_bet=0.2].each_win_larger_by` | 0.01 | yes |
| 134 | the green arrow grows by point eight three hundredths | 0.83 | 0.8298802815 | `100 x (S1b_steps_and_nudge.steps_table[share_bet=0.21].step_up_after_a_win - S1b_steps_and_nudge.steps_table[share_bet=0.2].step_up_after_a_win)` | 0.01 | yes |
| 135 | A loss now leaves seventy-nine cents | 0.79 | 0.79 | `S1b_steps_and_nudge.nudge_one_more_point[share_bet=0.2].loss_takes_1_to_after` | 0.01 | yes |
| 136 | one part in eighty | 80 | 80 | `1 / S1b_steps_and_nudge.nudge_one_more_point[share_bet=0.2].each_loss_deeper_by` | 1 | yes |
| 137 | one and a quarter percent | 1.25 | 1.25 | `100 x S1b_steps_and_nudge.nudge_one_more_point[share_bet=0.2].each_loss_deeper_by` | 0.01 | yes |
| 138 | The red arrow grows by one and a quarter hundredths | 1.25 | 1.257878221 | `100 x (S1b_steps_and_nudge.steps_table[share_bet=0.21].step_down_after_a_loss - S1b_steps_and_nudge.steps_table[share_bet=0.2].step_down_after_a_loss)` | 0.25 | yes |
| 139 | (screen) 1.25 at the tip of the red arrow | 1.25 | 1.257878221 | `100 x (S1b_steps_and_nudge.steps_table[share_bet=0.21].step_down_after_a_loss - S1b_steps_and_nudge.steps_table[share_bet=0.2].step_down_after_a_loss)` | 0.01 | **NO** |
| 140 | the small gain comes six times (stored player 81) | 6 | 6 | `heads_of_player(81, 10)` | 1 | yes |
| 141 | the bigger loss only four | 4 | 4 | `10 - heads_of_player(81, 10)` | 1 | yes |
| 142 | Six gains: ... five hundredths up | 5 | 5 | `100 x S1b_steps_and_nudge.nudge_one_more_point[share_bet=0.2].six_wins_gain` | 1 | yes |
| 143 | Four losses: ... five hundredths down | 5 | 5 | `100 x S1b_steps_and_nudge.nudge_one_more_point[share_bet=0.2].four_losses_cost` | 1 | yes |
| 144 | (screen) $1.10 | 1.10 | 1.1 | `S1b_steps_and_nudge.nudge_one_more_point[share_bet=0.1].win_takes_1_to_before` | 0.01 | yes |
| 145 | (screen) $0.90 | 0.90 | 0.9 | `S1b_steps_and_nudge.nudge_one_more_point[share_bet=0.1].loss_takes_1_to_before` | 0.01 | yes |
| 146 | on a dollar ten: five and a half hundredths | 5.5 | 5.454545455 | `100 x S1b_steps_and_nudge.nudge_one_more_point[share_bet=0.1].six_wins_gain` | 0.1 | yes |
| 147 | on ninety: under four and a half | 4.5 | 4.444444444 | `100 x S1b_steps_and_nudge.nudge_one_more_point[share_bet=0.1].four_losses_cost` | 0.5, under | yes |
| 148 | (screen) 4.4 | 4.4 | 4.444444444 | `100 x S1b_steps_and_nudge.nudge_one_more_point[share_bet=0.1].four_losses_cost` | 0.1 | yes |
| 149 | six cents on a dollar thirty, four point six | 4.6 | 4.615384615 | `100 x S1b_steps_and_nudge.nudge_one_more_point[share_bet=0.3].six_wins_gain` | 0.1 | yes |
| 150 | Four cents on seventy: five point seven | 5.7 | 5.714285714 | `100 x S1b_steps_and_nudge.nudge_one_more_point[share_bet=0.3].four_losses_cost` | 0.1 | yes |
| 151 | six tenths of eighty cents ... Forty-eight cents | 0.48 | 0.48 | `S0_meta.rules.chance_of_heads x S1b_steps_and_nudge.nudge_one_more_point[share_bet=0.2].loss_takes_1_to_before` | 0.01 | yes |
| 152 | four tenths of a dollar twenty ... Forty-eight cents | 0.48 | 0.48 | `(1 - S0_meta.rules.chance_of_heads) x S1b_steps_and_nudge.nudge_one_more_point[share_bet=0.2].win_takes_1_to_before` | 0.01 | yes |
| 153 | six tenths plus four tenths: by one | 1 | 1 | `0.6 + 0.4` | 1 | yes |
| 154 | f equals point six minus point four. Twenty percent | 20 | 20 | `100 x (S0_meta.rules.chance_of_heads - (1 - S0_meta.rules.chance_of_heads))` | 1 | yes |
| 155 | The run said twenty percent | 20 | 20 | `100 x S4b_hill_from_the_flips.share_bet_with_the_highest_mean_growth` | 1 | yes |
| 156 | The pencil says twenty percent | 20 | 20 | `100 x S1_one_flip.coin_60.best_share` | 1 | yes |
| 157 | (screen) the losses lead by a hair: 0.05 | 0.05 | 0.05223119393 | `-100 x S1b_steps_and_nudge.nudge_one_more_point[share_bet=0.2].exact_change_of_growth_per_ten_flips` | 0.01 | yes |
| 158 | Both earn fifty cents per dollar (the fair coin) | 0.50 | 0.5 | `S8b_nudge_other_odds[chance=0.5, a_win_pays=2].average_gain_per_dollar` | 0.01 | yes |
| 159 | Both earn fifty cents per dollar (the one in four shot) | 0.50 | 0.5 | `S8b_nudge_other_odds[chance=0.25, a_win_pays=5].average_gain_per_dollar` | 0.01 | yes |
| 160 | a dollar becomes a dollar fifty | 1.50 | 1.5 | `S8b_nudge_other_odds[chance=0.5, a_win_pays=2].win_takes_1_to_before` | 0.01 | yes |
| 161 | One point more adds two cents | 2 | 2 | `100 x (S8b_nudge_other_odds[chance=0.5, a_win_pays=2].win_takes_1_to_after - S8b_nudge_other_odds[chance=0.5, a_win_pays=2].win_takes_1_to_before)` | 1 | yes |
| 162 | (screen) two cents on a dollar fifty: 1.33 | 1.33 | 1.333333333 | `100 x S8b_nudge_other_odds[chance=0.5, a_win_pays=2].each_win_larger_by` | 0.01 | yes |
| 163 | One cent out of seventy-five | 0.75 | 0.75 | `S8b_nudge_other_odds[chance=0.5, a_win_pays=2].loss_takes_1_to_before` | 0.01 | yes |
| 164 | (screen) one cent out of seventy-five: 1.33 | 1.33 | 1.333333333 | `100 x S8b_nudge_other_odds[chance=0.5, a_win_pays=2].each_loss_deeper_by` | 0.01 | yes |
| 165 | twenty-five percent is this bet's top | 25 | 25 | `100 x S8_other_odds[chance=0.5, a_win_pays=2].best_share` | 1 | yes |
| 166 | (screen) 0.5 x 2 x $0.75 = $0.75 | 0.75 | 0.75 | `0.5 x 2 x S8b_nudge_other_odds[chance=0.5, a_win_pays=2].loss_takes_1_to_before` | 0.01 | yes |
| 167 | (screen) 0.5 x $1.50 = $0.75 | 0.75 | 0.75 | `0.5 x S8b_nudge_other_odds[chance=0.5, a_win_pays=2].win_takes_1_to_before` | 0.01 | yes |
| 168 | (screen) 1 - 0.5 = 2 x 0.25 | 0.5 | 0.5 | `2 x S8_other_odds[chance=0.5, a_win_pays=2].best_share` | 0.1 | yes |
| 169 | (screen) 0.50 / 2 = 0.25 | 0.25 | 0.25 | `S8_other_odds[chance=0.5, a_win_pays=2].formula_p_minus_q_over_b` | 0.01 | yes |
| 170 | fifty cents, over what a win pays | 0.50 | 0.5 | `0.25 x 5 - 0.75` | 0.01 | yes |
| 171 | Over five: a tenth | 0.10 | 0.1 | `S8_other_odds[chance=0.25, a_win_pays=5].best_share` | 0.01 | yes |
| 172 | it loses three times in four | 0.75 | 0.75 | `1 - S8_other_odds[chance=0.25, a_win_pays=5].chance` | 0.01 | yes |
| 173 | the twenty cents from the start, over one dollar | 0.20 | 0.2 | `S8_other_odds[chance=0.6, a_win_pays=1].formula_p_minus_q_over_b` | 0.01 | yes |
| 174 | July nineteen fifty-six: John Kelly | July 1956 | in the paper | Kelly 1956, pp. 917-926, the page heads | | |

## The far side

| no. | in the film | film | value | where it comes from | rounded to | agrees |
|---|---|---|---|---|---|---|
| 175 | why does the ground sit at about twice the top | 2 | 1.946953417 | `S1_one_flip.coin_60.share_with_zero_growth / S1_one_flip.coin_60.best_share` | 1 | yes |
| 176 | six wins and four losses would leave you two bets ahead | 2 | 2 | `10 x S1b_steps_and_nudge.pay_and_toll[share_bet=0.2].pay / 0.2` | 1 | yes |
| 177 | A fifth of your bet per flip | 0.2 | 0.2 | `S1b_steps_and_nudge.pay_and_toll[share_bet=0.2].pay / 0.2` | 0.1 | yes |
| 178 | At twenty percent: four hundredths | 4 | 4 | `100 x S1b_steps_and_nudge.pay_and_toll[share_bet=0.2].pay` | 1 | yes |
| 179 | (screen) Double the bet, double the pay: 8 | 8 | 8 | `100 x S1b_steps_and_nudge.pay_and_toll[share_bet=0.4].pay` | 1 | yes |
| 180 | A win of a fifth is only eighteen hundredths on the ruler | 18 | 18.23215568 | `100 x S1b_steps_and_nudge.steps_table[share_bet=0.2].step_up_after_a_win` | 1 | yes |
| 181 | two short | 2 | 1.767844321 | `S1d_more_counts.the_toll_at_20_percent_in_hundredths.a_win_is_short_of_20_by` | 1 | yes |
| 182 | (screen) 1.8 | 1.8 | 1.767844321 | `S1d_more_counts.the_toll_at_20_percent_in_hundredths.a_win_is_short_of_20_by` | 0.1 | yes |
| 183 | A loss is twenty-two | 22 | 22.31435513 | `100 x S1b_steps_and_nudge.steps_table[share_bet=0.2].step_down_after_a_loss` | 1 | yes |
| 184 | two long | 2 | 2.314355131 | `S1d_more_counts.the_toll_at_20_percent_in_hundredths.a_loss_is_longer_than_20_by` | 1 | yes |
| 185 | (screen) 2.3 | 2.3 | 2.314355131 | `S1d_more_counts.the_toll_at_20_percent_in_hundredths.a_loss_is_longer_than_20_by` | 0.1 | yes |
| 186 | Together four | 4 | 4.082199452 | `S1d_more_counts.the_toll_at_20_percent_in_hundredths.together` | 1 | yes |
| 187 | (screen) 4.1 | 4.1 | 4.082199452 | `S1d_more_counts.the_toll_at_20_percent_in_hundredths.together` | 0.1 | yes |
| 188 | (screen) the corner, a fifth of a fifth: 4.0 | 4.0 | 4 | `S1d_more_counts.the_toll_at_20_percent_in_hundredths.the_corner` | 0.1 | yes |
| 189 | every flip, won or lost, pays a toll of about two hundredths | 2 | 2 | `100 x S1b_steps_and_nudge.pay_and_toll[share_bet=0.2].toll` | 1 | yes |
| 190 | The pay was four | 4 | 4 | `100 x S1b_steps_and_nudge.pay_and_toll[share_bet=0.2].pay` | 1 | yes |
| 191 | Two are left | 2 | 2 | `100 x S1b_steps_and_nudge.pay_and_toll[share_bet=0.2].left` | 1 | yes |
| 192 | the two percent of the top | 2 | 2.03396005 | `S1_one_flip.table[share_bet=0.2].typical_percent_per_flip` | 1 | yes |
| 193 | The pay doubles: eight | 8 | 8 | `100 x S1b_steps_and_nudge.pay_and_toll[share_bet=0.4].pay` | 1 | yes |
| 194 | four times as large: eight | 8 | 8 | `100 x S1b_steps_and_nudge.pay_and_toll[share_bet=0.4].toll` | 1 | yes |
| 195 | Nothing is left | 0 | 0 | `100 x S1b_steps_and_nudge.pay_and_toll[share_bet=0.4].left` | 1 | yes |
| 196 | At the top the toll eats half the pay | 0.5 | 0.5 | `S1b_steps_and_nudge.pay_and_toll[share_bet=0.2].toll / S1b_steps_and_nudge.pay_and_toll[share_bet=0.2].pay` | 0.1 | yes |
| 197 | At twice the top, all of it (1 = all) | 1 | 1 | `S1b_steps_and_nudge.pay_and_toll[share_bet=0.4].toll / S1b_steps_and_nudge.pay_and_toll[share_bet=0.4].pay` | 1 | yes |
| 198 | It says forty | 40 | 40 | `100 x S1_one_flip.parabola.share_with_zero_growth` | 1 | yes |
| 199 | the true ground is just under thirty-nine | 39 | 38.93906833 | `100 x S1_one_flip.coin_60.share_with_zero_growth` | 1, under | yes |
| 200 | (screen) a lopsided bet, twice the top: 80% | 80 | 80 | `100 x 2 x S8_other_odds[chance=0.9, a_win_pays=0.2].best_share` | 1 | yes |
| 201 | The pay halves: four becomes two | 2 | 2 | `100 x S1c_counting_steps.half_size_from_pay_and_toll.pay` | 1 | yes |
| 202 | it falls to a quarter: two becomes a half | 0.5 | 0.5 | `100 x S1c_counting_steps.half_size_from_pay_and_toll.toll` | 0.1 | yes |
| 203 | One and a half, out of two | 1.5 | 1.5 | `100 x S1c_counting_steps.half_size_from_pay_and_toll.left` | 0.1 | yes |
| 204 | Half the size keeps about three quarters | 0.75 | 0.7470334234 | `S1_one_flip.half_the_best_share_keeps` | 0.01 | yes |
| 205 | After three hundred flips: twenty-three hundred dollars | 2,300 | 2,278.89581 | `25 x S3_many_flips.table_start_is_1[share_bet=0.1, flips=300].median` | 100 | yes |
| 206 | (screen) $2,279 | 2,279 | 2,278.89581 | `25 x S3_many_flips.table_start_is_1[share_bet=0.1, flips=300].median` | 1 | yes |
| 207 | against ten thousand five hundred | 10,500 | 10,504.19405 | `25 x S3_many_flips.table_start_is_1[share_bet=0.2, flips=300].median` | 100 | yes |
| 208 | point two over one (the average) | 0.2 | 0.2 | `S10_stream_of_returns.the_coin_as_a_list.mean_return_m` | 0.1 | yes |
| 209 | point two over one (the average of the squares) | 1 | 1 | `S10_stream_of_returns.the_coin_as_a_list.mean_squared_return_s2` | 1 | yes |
| 210 | Twenty percent again | 20 | 20 | `100 x S10_stream_of_returns.the_coin_as_a_list.sketch_of_best_L_m_over_s2` | 1 | yes |
| 211 | twenty trades I made up | 20 | 20 | `len(S10_stream_of_returns.made_up_trades.results_in_percent_of_the_stake)` | 1 | yes |
| 212 | about five times your money | 5 | 5.022429486 | `S10_stream_of_returns.made_up_trades.best_L` | 1 | yes |
| 213 | (screen) 5.0 | 5.0 | 5.022429486 | `S10_stream_of_returns.made_up_trades.best_L` | 0.1 | yes |
| 214 | the worst trade alone takes almost half the account | 0.5 | 0.4520186538 | `-0.01 x min(S10_stream_of_returns.made_up_trades.results_in_percent_of_the_stake) x S10_stream_of_returns.made_up_trades.best_L` | 0.1, under | yes |
| 215 | (screen) -45% of the account | -45 | -45.20186538 | `min(S10_stream_of_returns.made_up_trades.results_in_percent_of_the_stake) x S10_stream_of_returns.made_up_trades.best_L` | 1 | yes |

## Back to the sixty-one

| no. | in the film | film | value | where it comes from | rounded to | agrees |
|---|---|---|---|---|---|---|
| 216 | Forty-one of them ... bet on tails at least once | 41 (67 %) | in the paper | Haghani and Dewey 2016, p. 4 | | |
| 217 | two in three | 2 | 2.016393443 | `3 x 41 / 61` | 1 | yes |
| 218 | Only five had ever heard of the formula | 5 of 61 | in the paper | Haghani and Dewey 2016, p. 3 | | |
| 219 | every flip the half hour allowed | about 300 flips | in the paper | Haghani and Dewey 2016, p. 5 and its footnote 10 | | |
| 220 | Five or six times in a thousand | 5 or 6 | 5.50293327 | `1000 x S5_experiment.table[share_bet=0.2].exact.share_bust_as_the_paper_counts` | 1, between | yes |
| 221 | The real players: twenty-eight in a hundred | 28 % | in the paper | Haghani and Dewey 2016, p. 3 | | |
| 222 | (screen) 57 of 61 reach the maximum | 57 | 57.234276 | `S5_experiment.groups_of_61[0.2].players_at_the_cap.exact.average` | 1 | yes |
| 223 | (screen) the game's maximum payout: $250 | $250 | in the paper | Haghani and Dewey 2016, pp. 1-2 | | |
| 224 | the hundred and nineteen flips the real players averaged (7,253 flips, paper p. 3) | 119 | 118.9016393 | `7253 / 61` | 1 | yes |
| 225 | two times in three | 2 | 1.974521799 | `3 x S5b_fewer_flips.table[flips=119, share_bet=0.2].exact.share_at_the_cap` | 1 | yes |
| 226 | (screen) about 40 of 61 | 40 | 40.14860991 | `61 x S5b_fewer_flips.table[flips=119, share_bet=0.2].exact.share_at_the_cap` | 1 | yes |
| 227 | (screen) broke: 13 or 14 in 1,000 | 13 or 14 | 13.5305902 | `1000 x S5b_fewer_flips.table[flips=119, share_bet=0.2].exact.share_bust_as_the_paper_counts` | 1, between | yes |
| 228 | to go broke as often as they did, a steady bettor needs over forty percent | 40 | 42 | `100 x first_share_that_goes_broke_as_often_as(17 / 61, S5_experiment.table)` | 10, over | yes |
| 229 | (screen) At forty percent most still touch it: 70 in 100 | 70 | 70.25691023 | `100 x S5_experiment.table[share_bet=0.4].exact.share_at_the_cap` | 1 | yes |
| 230 | about half of them fall back | 0.5 | 0.5188013933 | `S5c_when_the_maximum_is_lifted.table[share_bet=0.4].those_who_reach_it_and_play_on.share_below_250_at_the_end` | 0.1 | yes |
| 231 | climb to three hundred seventy-seven | 377 | 376.8739423 | `S6b_one_ride.chosen.bets[0.2].high_before_the_deepest_fall` | 1 | yes |
| 232 | then fall to thirty-nine | 39 | 39.37681368 | `S6b_one_ride.chosen.bets[0.2].low_of_the_deepest_fall` | 1 | yes |
| 233 | almost nine tenths gone | 0.9 | 0.8955172824 | `S6b_one_ride.chosen.bets[0.2].deepest_fall` | 0.1, under | yes |
| 234 | still ends near ten thousand five hundred | 10,500 | 10,504.19405 | `S6b_one_ride.chosen.bets[0.2].end_sum` | 100 | yes |
| 235 | forty-five in a hundred are at some moment below half their start | 45 | 45.06712572 | `100 x S6_ride.table[share_bet=0.2].exact.share_ever_below_half_of_the_start` | 1 | yes |
| 236 | (screen) half their start: $12.50 | 12.50 | 12.5 | `S0_meta.rules.start_cents / 100 / 2` | 0.01 | yes |
| 237 | half of all players, at some moment, lose ninety percent or more | 90 | 90.05221337 | `100 x S6_ride.table[share_bet=0.2].played.median_of_the_deepest_drawdown` | 1 | yes |
| 238 | One loss is a step of twenty-two hundredths | 22 | 22.31435513 | `100 x S1b_steps_and_nudge.steps_table[share_bet=0.2].step_down_after_a_loss` | 1 | yes |
| 239 | The average step is two | 2 | 2.013551355 | `100 x S1_one_flip.growth_at[0.2]` | 1 | yes |
| 240 | One tail costs eleven flips of growth | 11 | 11.0820889 | `S1d_more_counts.one_loss_in_flips_of_average_growth[share_bet=0.2].flips_of_growth_one_loss_costs` | 1 | yes |
| 241 | At half the size, only one in ten ever falls below half the start | 1 | 1.043624931 | `10 x S6_ride.table[share_bet=0.1].exact.share_ever_below_half_of_the_start` | 1 | yes |
| 242 | (screen) the deepest fall at 10 %: -61% | -61 | -61.45862397 | `-100 x S6_ride.table[share_bet=0.1].played.median_of_the_deepest_drawdown` | 1 | yes |
| 243 | (screen) the deepest fall at 30 %: -99% | -99 | -98.80146924 | `-100 x S6_ride.table[share_bet=0.3].played.median_of_the_deepest_drawdown` | 1 | yes |
| 244 | its top is at ten percent | 10 | 10 | `100 x S1_one_flip.coin_55.best_share` | 1 | yes |
| 245 | its ground just under twenty | 20 | 19.86684479 | `100 x S1_one_flip.coin_55.share_with_zero_growth` | 1, under | yes |
| 246 | Your twenty percent stands at twice the best size | 2 | 2 | `0.2 / S1_one_flip.coin_55.best_share` | 1 | yes |
| 247 | Growth zero | 0.0 | -0.01377418547 | `100 x S7_unknown_edge[growth_at_share_0.2_if_the_true_chance_is_0.55]` | 0.1 | yes |
| 248 | Players watch twenty-five flips | 25 | 25 | `S7_unknown_edge.after_watching[flips_watched=25].flips_watched` | 1 | yes |
| 249 | Fifteen in a hundred land past the true hill's ground | 15 | 15.35517348 | `100 x S7_unknown_edge.after_watching[flips_watched=25].bets_the_full_estimate.exact.share_of_players_whose_money_shrinks` | 1 | yes |
| 250 | Betting half of that estimate grew three and a half times as fast | 3.5 | 3.47880993 | `S7_unknown_edge.after_watching[flips_watched=25].bets_half_of_it.exact.average_growth / S7_unknown_edge.after_watching[flips_watched=25].bets_the_full_estimate.exact.average_growth` | 0.1 | yes |
| 251 | half of it still keeps about three quarters of the growth | 0.75 | 0.7470334234 | `S1_one_flip.half_the_best_share_keeps` | 0.01 | yes |
| 252 | If it is twice too high, the full bet earns nothing | 0.0 | -0.01377418547 | `100 x S7_unknown_edge[growth_at_share_0.2_if_the_true_chance_is_0.55]` | 0.1 | yes |
| 253 | after a hundred flips watched, the full estimate was ahead (over 1 = ahead) | 1 | 1.093275909 | `S7_unknown_edge.after_watching[flips_watched=100].bets_the_full_estimate.exact.average_growth / S7_unknown_edge.after_watching[flips_watched=100].bets_half_of_it.exact.average_growth` | 1, over | yes |
| 254 | likely costs no more than a quarter of the growth | no more than 25 % | in the paper | Thorp 2006, p. 412 | | |

## The ending

| no. | in the film | film | value | where it comes from | rounded to | agrees |
|---|---|---|---|---|---|---|
| 255 | twenty cents over one dollar, a fifth | 0.2 | 0.2 | `S8_other_odds[chance=0.6, a_win_pays=1].formula_p_minus_q_over_b` | 0.1 | yes |
| 256 | Five dollars first | 5 | 5 | `25 x S1_one_flip.coin_60.best_share` | 1 | yes |
| 257 | six after a win | 6 | 6 | `25 x (1 + S1_one_flip.coin_60.best_share) x S1_one_flip.coin_60.best_share` | 1 | yes |
| 258 | four after a loss | 4 | 4 | `25 x (1 - S1_one_flip.coin_60.best_share) x S1_one_flip.coin_60.best_share` | 1 | yes |
| 259 | growth is gone at about twice that size | 2 | 1.946953417 | `S1_one_flip.coin_60.share_with_zero_growth / S1_one_flip.coin_60.best_share` | 1 | yes |
| 260 | Half that size still keeps about three quarters of the growth | 0.75 | 0.7470334234 | `S1_one_flip.half_the_best_share_keeps` | 0.01 | yes |

## The result

- Checked: 245 numbers.
- Spoken numbers that agree with their value under normal rounding: 157 of 157.
- Numbers on the screen that agree: 87 of 88.
- Does not agree: (screen) 1.25 at the tip of the red arrow. The value is 1.257878221. The screen carries over the 1.25 % of the row before. On the ruler a step of 1.25 % down is a little longer than 1.25 hundredths.
- Another 15 numbers are quoted from the papers, with the page. This program cannot check them.
