#!/usr/bin/env python3
"""
Every number of the film "They Were Given a Winning Coin. 28% Went Broke.", in the film's order, checked.

    python3 film_numbers.py        writes FILM_NUMBERS.md and prints how many numbers agree

One row = the words of the film, the film's number, and a small sum. In the sum, a name such as
S1_one_flip.coin_60.best_share is a key of results.json: the program opens the file, puts the value in and works the
sum out. [share_bet=0.4, flips=300] picks the row of a table. x is times, ^ is to the power of.
Then the value is rounded to the last place that the film says, and compared. No result of the test is typed by hand. The
numbers that come from the paper about the experiment stand in rows of their own, with the page.
"""
import json, math, pathlib, re

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = json.loads((HERE / "results.json").read_text())
STORED = json.loads((HERE / "flips_1000.json").read_text())["sequences"]
HD, THORP, KELLY = "Haghani and Dewey 2016", "Thorp 2006", "Kelly 1956"
KEY = re.compile(r"S\d+[a-z]?_\w+(?:\.\w+|\[[^\]]*\])*")
ROWS = []                                                             # headings are strings, the rest are rows


# ---------------------------------------------------------------- the tools
def get(key):
    """The value of a key: a.b goes one level down, [x=1, y=2] picks a row, [0.5] or [0] picks an entry."""
    node = RESULTS
    for name, choice in re.findall(r"(\w+)|\[([^\]]*)\]", key):
        if name:
            node = node[name]
        elif "=" in choice:
            wanted = [part.strip().split("=") for part in choice.split(",")]
            node, = (row for row in node if all(str(row[k]) == v or row[k] == number(v) for k, v in wanted))
        else:
            node = node[int(choice)] if isinstance(node, list) else node[choice]
    return node


def number(text):
    try:
        return float(text)
    except ValueError:
        return None


def heads_of_player(player, flips):
    return STORED[player][:flips].count("H")


def heads_with_the_largest_chance(rows):
    return max(rows, key=lambda row: row["chance"])["wins"]


def first_share_that_goes_broke_as_often_as(level, table):
    return min(row["share_bet"] for row in table if row["exact"]["share_bust_as_the_paper_counts"] >= level)


TOOLS = {f.__name__: f for f in (heads_of_player, heads_with_the_largest_chance,
                                 first_share_that_goes_broke_as_often_as, len, min)}


def work_out(sum_):
    """Put the values in the place of the keys, then let Python do the sum."""
    values = {}

    def put(match):
        name = f"value_{len(values)}"
        values[name] = get(match.group())
        return name

    return eval(KEY.sub(put, sum_).replace(" x ", " * ").replace("^", "**"), {"__builtins__": {}}, {**TOOLS, **values})


def agrees(film, value, place, how):
    """Normal rounding to the place the film says (half goes up). how = what the film's words add to the number."""
    if how == "between":
        return film[0] <= value <= film[1]
    if how == "over":                                                 # "over twenty-five thousand": cut, not rounded
        return film < value < film + place
    rounded = math.copysign(math.floor(abs(value) / place + 0.5 + 1e-9) * place, value)
    return abs(rounded - film) < 1e-6 * place and (how != "under" or value < film)


def row(words, film, sum_, place=1, how="", why=""):
    value = work_out(sum_)
    ROWS.append({"words": words, "film": film, "sum": sum_, "value": value, "place": place, "how": how, "why": why,
                 "agrees": agrees(film, value, place, how)})


def paper(words, printed, source, page):
    ROWS.append({"words": words, "printed": printed, "source": f"{source}, {page}"})


def part(title):
    ROWS.append(title)


# ---------------------------------------------------------------- names that are used often
HEADS = "S0_meta.rules.chance_of_heads"
TOP, GROUND = "S1_one_flip.coin_60.best_share", "S1_one_flip.coin_60.share_with_zero_growth"
TEN = "S2_small_cases.ten_flips_from_100[0.5]"
ALL_IN = "S2_small_cases.bet_everything_from_1"
AVERAGE = "S3b_who_holds_the_average"


def steps(f):
    return f"S1b_steps_and_nudge.steps_table[share_bet={f}]"


def nudge(f):
    return f"S1b_steps_and_nudge.nudge_one_more_point[share_bet={f}]"


def toll(f):
    return f"S1b_steps_and_nudge.pay_and_toll[share_bet={f}]"


def middle(f):
    return f"25 x S3_many_flips.table_start_is_1[share_bet={f}, flips=300].median"


def replay(f):
    return f"S5_experiment.table[share_bet={f}].exact"


def ride(f):
    return f"S6_ride.table[share_bet={f}]"


def other(chance, pays):
    return f"S8_other_odds[chance={chance}, a_win_pays={pays}]"


def more(chance, pays):
    return f"S8b_nudge_other_odds[chance={chance}, a_win_pays={pays}]"


# ================================================================ the film
part("The hook and the question")
paper("Sixty-one people", "61", HD, "p. 1")
paper("twenty-eight percent of them went broke", "28 %", HD, "p. 3")
row("(screen) seventeen red dots of 61: our count, the paper prints only 28 %", 28, "100 x 17 / 61")
paper("heads, sixty percent of the time", "60 %, in bold", HD, "p. 1")
paper("twenty-five dollars", "$25", HD, "p. 1")
paper("half an hour", "thirty minutes", HD, "p. 2")
paper("under two dollars left", "less than $2", HD, "p. 3, footnote 7")
row("A dollar on heads wins sixty times in a hundred", 60, f"100 x {HEADS}")
row("loses forty", 40, f"100 - 100 x {HEADS}")
row("on average it earns twenty cents", 20, f"100 x {ALL_IN}[flips=1].average_end_sum - 100")
row("every dollar held back is twenty cents thrown away", 20, f"100 x {ALL_IN}[flips=1].average_end_sum - 100")
for bet, gain in ((5, 1), (10, 2), (15, 3), (25, 5)):
    row(f"(screen) a bet of ${bet} gains +${gain} on average", gain, f"{bet} x (2 x {HEADS} - 1)")
for flips, left in ((1, 600), (2, 360), (3, 216), (4, 130), (5, 78), (6, 47), (7, 28), (8, 17), (9, 10)):
    row(f"(screen) still in the game after flip {flips}: {left}", left,
        f"1000 x {ALL_IN}[flips={flips}].chance_to_still_have_money")
row("Of a thousand players, about six make it", 6, f"1000 x {ALL_IN}[flips=10].chance_to_still_have_money")
row("over twenty-five thousand dollars", 25000, f"25 x {ALL_IN}[flips=10].end_sum_if_so", 1000, "over")
row("(screen) $25,600", 25600, f"25 x {ALL_IN}[flips=10].end_sum_if_so")
row("(screen) the rest: 994", 994, f"1000 - 1000 x {ALL_IN}[flips=10].chance_to_still_have_money")
row("About six times what they started with", 6, f"{ALL_IN}[flips=10].average_end_sum")
row("(screen) average: $155", 155, f"25 x {ALL_IN}[flips=10].average_end_sum")
paper("Eighteen of the sixty-one did: everything, on a single flip", "18", HD, "p. 3")
row("at about twice that size, the typical player loses", 2, f"{GROUND} / {TOP}")

part("Money multiplies")
TWO = "S2_small_cases.two_flips_half_bet_from_100"
row("A hundred fifty", 150, f"{TWO}.orders[order=HT].money_after_each_flip[0]")
row("then seventy-five", 75, f"{TWO}.orders[order=HT].money_after_each_flip[1]")
row("(screen) the loss first: $50", 50, f"{TWO}.orders[order=TH].money_after_each_flip[0]")
row("(screen) then the win: $75", 75, f"{TWO}.orders[order=TH].money_after_each_flip[1]")
CORNER = "S2_small_cases.one_win_one_loss_from_100"
row("fifteen times five, seventy-five", 75, "15 x 5")
row("one corner, five by five (25 of 100 small squares)", 25, f"100 - {CORNER}[0.5]")
row("Bet a tenth: the corner is a hundredth", 1, f"100 - {CORNER}[0.1]")
row("Bet a fifth: four hundredths", 4, f"100 - {CORNER}[0.2]")
row("The most likely result: six heads", 6, f"heads_with_the_largest_chance({TEN}.rows)")
row("A hundred dollars become seventy-one", 71, f"{TEN}.end_sum_for_6_wins")
row("you lost twenty-nine percent", 29, f"100 - {TEN}.end_sum_for_6_wins")
PAIRS = "S1c_counting_steps.six_wins_and_four_losses_at_half"
row("each pair costs a quarter", 0.25, f"1 - {PAIRS}.one_pair_leaves", 0.01)
row("(screen) two pairs leave 56", 56, f"100 x {PAIRS}.one_pair_leaves ^ 2")
row("(screen) three pairs leave 42", 42, f"100 x {PAIRS}.one_pair_leaves ^ 3")
row("(screen) four pairs leave 32", 32, f"100 x {PAIRS}.four_pairs_leave")
row("(screen) one more win: 47", 47, f"100 x {PAIRS}.four_pairs_leave x 1.5")
row("(screen) two more wins: 71", 71, f"100 x {PAIRS}.together")
row("sixty-two players in a hundred end below their start", 62, f"100 x {TEN}.chance_to_end_below_the_start")
row("(screen) no win in ten flips: $0.10", 0.10, f"{TEN}.rows[wins=0].end_sum", 0.01)
row("(screen) ten wins in ten flips: $5,767", 5767, f"{TEN}.rows[wins=10].end_sum")
row("the average is two point six times your money", 2.6, f"{TEN}.average_end_sum / 100", 0.1)
row("(screen) the average: $259", 259, f"{TEN}.average_end_sum")
row("(screen) the lucky few: 17 of 100", 17,
    f"100 x ({TEN}.rows[wins=8].chance + {TEN}.rows[wins=9].chance + {TEN}.rows[wins=10].chance)")
row("three hundred multiplications in a row", 300, "S0_meta.rules.most_flips")

part("The right ruler")
row("one mark from one to two", 1, "2 - 1")
row("four from four to eight", 4, "8 - 4")
row("One percent up is a tiny step: call it one hundredth", 1, f"100 x {steps(0.01)}.step_up_after_a_win")
row("How many gains of one percent make a doubling? ... about seventy", 70,
    "S1c_counting_steps.one_percent_steps_in_a_doubling")
for n, reached in ((10, 1.10), (30, 1.35), (50, 1.64), (70, 2.01)):
    row(f"(screen) {n} gains of 1 % make {reached:.2f}", reached, f"1.01 ^ {n}", 0.01)
row("a doubling is about seventy hundredths", 70, f"100 x {steps(0.5)}.step_down_after_a_loss", 10)
row("More exactly sixty-nine", 69, f"100 x {steps(0.5)}.step_down_after_a_loss")
row("(screen) 69.3", 69.3, f"100 x {steps(0.5)}.step_down_after_a_loss", 0.1)
row("a one percent step is a hair short of a hundredth", 1, f"100 x {steps(0.01)}.step_up_after_a_win", 1, "under")
row("only forty and a half hundredths", 40.5, f"100 x {steps(0.5)}.step_up_after_a_win", 0.1)
row("(screen) $1.50 after forty-one steps of 1 %", 1.50, "1.01 ^ 41", 0.01)
row("a whole doubling down, sixty-nine", 69, f"100 x {steps(0.5)}.step_down_after_a_loss")
row("(screen) the lost quarter, as a length: 28.8", 28.8,
    f"-100 x {steps(0.5)}.one_win_and_one_loss_together", 0.1)
row("eighteen up", 18, f"100 x {steps(0.2)}.step_up_after_a_win")
row("(screen) 18.2", 18.2, f"100 x {steps(0.2)}.step_up_after_a_win", 0.1)
row("twenty-two down", 22, f"100 x {steps(0.2)}.step_down_after_a_loss")
row("(screen) 22.3", 22.3, f"100 x {steps(0.2)}.step_down_after_a_loss", 0.1)
for f, down in ((0.6, 92), (0.8, 161), (0.9, 230), (0.95, 300), (0.99, 461)):
    row(f"(screen) the step down at a bet of {100 * f:.0f} %: {down}", down, f"100 x {steps(f)}.step_down_after_a_loss")
row("In every ten, about six go up (stored player 81, first ten flips)", 6, "heads_of_player(81, 10)")
row("six tenths of the up step", 0.6, HEADS, 0.1)
row("minus four tenths of the down step", 0.4, f"1 - {HEADS}", 0.1)
HALF = "S1d_more_counts.in_hundredths[share_bet=0.5]"
row("the up steps bring a little over twenty-four", 24, f"{HALF}.six_tenths_of_the_up_step", 1, "over")
row("(screen) 24.3", 24.3, f"{HALF}.six_tenths_of_the_up_step", 0.1)
row("the down steps take nearly twenty-eight", 28, f"{HALF}.four_tenths_of_the_down_step", 1, "under")
row("(screen) 27.7", 27.7, f"{HALF}.four_tenths_of_the_down_step", 0.1)
row("The walk loses nearly three and a half hundredths a flip", 3.5, "-100 x S1_one_flip.growth_at[0.5]", 0.5, "under")
row("(screen) -3.4", -3.4, "100 x S1_one_flip.growth_at[0.5]", 0.1)
row("Three hundred flips lose about a thousand hundredths", 1000, "-300 x 100 x S1_one_flip.growth_at[0.5]", 100)
row("(screen) 300 x 3.4 = 1,020", 1020, "-300 x 100 x S1_one_flip.growth_at[0.5]", 10)
row("almost fifteen halvings", 15,
    "-1 x S1c_counting_steps.three_bets[share_bet=0.5].halvings_or_doublings_of_the_middle_player", 1, "under")
row("Twenty-five dollars become a tenth of a cent", 0.1, f"100 x {middle(0.5)}", 0.1)
row("(screen) $0.001", 0.001, middle(0.5), 0.001)
row("At ten percent the average step is plus one and a half hundredths", 1.5, "100 x S1_one_flip.growth_at[0.1]", 0.1)
row("(screen) 9.5 up", 9.5, f"100 x {steps(0.1)}.step_up_after_a_win", 0.1)
row("(screen) 10.5 down", 10.5, f"100 x {steps(0.1)}.step_down_after_a_loss", 0.1)
row("a hundred and eighty in three hundred", 180, "S4b_hill_from_the_flips.median_wins")
row("exactly six in ten", 6, "10 x S4b_hill_from_the_flips.median_wins / S4b_hill_from_the_flips.flips")
row("(screen) 180 up, 120 down", 120, "S4b_hill_from_the_flips.flips - S4b_hill_from_the_flips.median_wins")
row("The average says sixty-five trillion dollars", 65, f"{AVERAGE}.average_end_sum / 10 ^ 12")
row("The middle player holds a tenth of a cent", 0.1, f"100 x {AVERAGE}.median_end_sum", 0.1)
LUCKY = f"{AVERAGE}.among_the_1000_stored_players"
row("the luckiest of my thousand holds only a thousandth of it", 0.001,
    f"{LUCKY}.end_sum_of_the_luckiest / {AVERAGE}.average_end_sum", 0.001)
RARE = f"{AVERAGE}.99_percent_of_the_average"
row("Nearly all of it (1 = all)", 1, f"{RARE}.share_of_the_average_they_carry", 0.1, "under")
row("rarer than one player in five hundred million", 500, f"{RARE}.one_player_in / 10 ^ 6", 100, "over")
row("(screen) 229 heads or more", 229, f"{RARE}.heads_needed_for_99_percent_of_the_average")
row("(screen) 1 player in 580 million", 580, f"{RARE}.one_player_in / 10 ^ 6", 10)

part("The hill")
for f, bet in ((0.2, 5), (0.4, 10)):
    row(f"(screen) {100 * f:.0f} % of $25 is ${bet}", bet, f"25 x {f}")
row("A thousand players", 1000, "S4b_hill_from_the_flips.players")
row("three hundred stored flips each", 300, "S4b_hill_from_the_flips.flips")
row("two percent growth per flip", 2, "S1_one_flip.table[share_bet=0.2].typical_percent_per_flip")
row("(screen) +2.0% a flip", 2.0, "S1_one_flip.table[share_bet=0.2].typical_percent_per_flip", 0.1)
row("twenty-five dollars become about ten thousand five hundred", 10500, middle(0.2), 100)
row("(screen) $10,504", 10504, middle(0.2))
row("Four or five players in a hundred still end below the start", (4, 5),
    "100 x S3_many_flips.table_start_is_1[share_bet=0.2, flips=300].chance_below_start", 1, "between")
row("(screen) at thirty percent: $2,087", 2087, middle(0.3))
row("Just under thirty-nine percent: the dot touches the ground", 39, f"100 x {GROUND}", 1, "under")
row("(screen) 38.9%", 38.9, f"100 x {GROUND}", 0.1)
row("At forty percent the middle player's twenty-five dollars end as twelve", 12, middle(0.4))
row("Thirty percent stands at almost the same height as ten (1 = the same)", 1,
    "S1_one_flip.growth_at[0.3] / S1_one_flip.growth_at[0.1]", 0.1, "under")
row("(screen) 9.7%", 9.7, "100 x S1c_counting_steps.twin_of_30_percent", 0.1)
row("(screen) below half the start at 10 %: 10 in 100", 10,
    f"100 x {ride(0.1)}.exact.share_ever_below_half_of_the_start")
row("(screen) below half the start at 30 %: 74 in 100", 74,
    f"100 x {ride(0.3)}.exact.share_ever_below_half_of_the_start")
row("five dollars of twenty-five is the top", 5, f"25 x {TOP}")
row("Ten dollars is past the ground (the ground lies under it)", 10, f"25 x {GROUND}", 1, "under")
paper("Their average bet was fifteen percent", "15 %", HD, "p. 3")

part("The top of the hill")
row("a win turns each dollar into a dollar twenty", 1.20, f"{nudge(0.2)}.win_takes_1_to_before", 0.01)
row("A loss turns it into eighty cents", 0.80, f"{nudge(0.2)}.loss_takes_1_to_before", 0.01)
row("A win gives a dollar twenty-one", 1.21, f"{nudge(0.2)}.win_takes_1_to_after", 0.01)
row("one part in a hundred and twenty", 120, f"1 / {nudge(0.2)}.each_win_larger_by")
row("zero point eight three percent", 0.83, f"100 x {nudge(0.2)}.each_win_larger_by", 0.01)
row("the green arrow grows by point eight three hundredths", 0.83,
    f"100 x ({steps(0.21)}.step_up_after_a_win - {steps(0.2)}.step_up_after_a_win)", 0.01)
row("A loss now leaves seventy-nine cents", 0.79, f"{nudge(0.2)}.loss_takes_1_to_after", 0.01)
row("one part in eighty", 80, f"1 / {nudge(0.2)}.each_loss_deeper_by")
row("one and a quarter percent", 1.25, f"100 x {nudge(0.2)}.each_loss_deeper_by", 0.01)
RED = f"100 x ({steps(0.21)}.step_down_after_a_loss - {steps(0.2)}.step_down_after_a_loss)"
row("The red arrow grows by one and a quarter hundredths", 1.25, RED, 0.25)
row("(screen) 1.25 at the tip of the red arrow", 1.25, RED, 0.01, why="The screen carries over the 1.25 % of the row "
    "before. On the ruler a step of 1.25 % down is a little longer than 1.25 hundredths")
row("the small gain comes six times (stored player 81)", 6, "heads_of_player(81, 10)")
row("the bigger loss only four", 4, "10 - heads_of_player(81, 10)")
row("Six gains: ... five hundredths up", 5, f"100 x {nudge(0.2)}.six_wins_gain")
row("Four losses: ... five hundredths down", 5, f"100 x {nudge(0.2)}.four_losses_cost")
row("(screen) $1.10", 1.10, f"{nudge(0.1)}.win_takes_1_to_before", 0.01)
row("(screen) $0.90", 0.90, f"{nudge(0.1)}.loss_takes_1_to_before", 0.01)
row("on a dollar ten: five and a half hundredths", 5.5, f"100 x {nudge(0.1)}.six_wins_gain", 0.1)
row("on ninety: under four and a half", 4.5, f"100 x {nudge(0.1)}.four_losses_cost", 0.5, "under")
row("(screen) 4.4", 4.4, f"100 x {nudge(0.1)}.four_losses_cost", 0.1)
row("six cents on a dollar thirty, four point six", 4.6, f"100 x {nudge(0.3)}.six_wins_gain", 0.1)
row("Four cents on seventy: five point seven", 5.7, f"100 x {nudge(0.3)}.four_losses_cost", 0.1)
row("six tenths of eighty cents ... Forty-eight cents", 0.48, f"{HEADS} x {nudge(0.2)}.loss_takes_1_to_before", 0.01)
row("four tenths of a dollar twenty ... Forty-eight cents", 0.48,
    f"(1 - {HEADS}) x {nudge(0.2)}.win_takes_1_to_before", 0.01)
row("six tenths plus four tenths: by one", 1, "0.6 + 0.4")
row("f equals point six minus point four. Twenty percent", 20, f"100 x ({HEADS} - (1 - {HEADS}))")
row("The run said twenty percent", 20, "100 x S4b_hill_from_the_flips.share_bet_with_the_highest_mean_growth")
row("The pencil says twenty percent", 20, f"100 x {TOP}")
row("(screen) the losses lead by a hair: 0.05", 0.05,
    f"-100 x {nudge(0.2)}.exact_change_of_growth_per_ten_flips", 0.01)
FAIR, SHOT = more(0.5, 2), more(0.25, 5)
row("Both earn fifty cents per dollar (the fair coin)", 0.50, f"{FAIR}.average_gain_per_dollar", 0.01)
row("Both earn fifty cents per dollar (the one in four shot)", 0.50, f"{SHOT}.average_gain_per_dollar", 0.01)
row("a dollar becomes a dollar fifty", 1.50, f"{FAIR}.win_takes_1_to_before", 0.01)
row("One point more adds two cents", 2, f"100 x ({FAIR}.win_takes_1_to_after - {FAIR}.win_takes_1_to_before)")
row("(screen) two cents on a dollar fifty: 1.33", 1.33, f"100 x {FAIR}.each_win_larger_by", 0.01)
row("One cent out of seventy-five", 0.75, f"{FAIR}.loss_takes_1_to_before", 0.01)
row("(screen) one cent out of seventy-five: 1.33", 1.33, f"100 x {FAIR}.each_loss_deeper_by", 0.01)
row("twenty-five percent is this bet's top", 25, f"100 x {other(0.5, 2)}.best_share")
row("(screen) 0.5 x 2 x $0.75 = $0.75", 0.75, f"0.5 x 2 x {FAIR}.loss_takes_1_to_before", 0.01)
row("(screen) 0.5 x $1.50 = $0.75", 0.75, f"0.5 x {FAIR}.win_takes_1_to_before", 0.01)
row("(screen) 1 - 0.5 = 2 x 0.25", 0.5, f"2 x {other(0.5, 2)}.best_share", 0.1)
row("(screen) 0.50 / 2 = 0.25", 0.25, f"{other(0.5, 2)}.formula_p_minus_q_over_b", 0.01)
row("fifty cents, over what a win pays", 0.50, "0.25 x 5 - 0.75", 0.01)
row("Over five: a tenth", 0.10, f"{other(0.25, 5)}.best_share", 0.01)
row("it loses three times in four", 0.75, f"1 - {other(0.25, 5)}.chance", 0.01)
row("the twenty cents from the start, over one dollar", 0.20, f"{other(0.6, 1)}.formula_p_minus_q_over_b", 0.01)
paper("July nineteen fifty-six: John Kelly", "July 1956", KELLY, "pp. 917-926, the page heads")

part("The far side")
row("why does the ground sit at about twice the top", 2, f"{GROUND} / {TOP}")
row("six wins and four losses would leave you two bets ahead", 2, f"10 x {toll(0.2)}.pay / 0.2")
row("A fifth of your bet per flip", 0.2, f"{toll(0.2)}.pay / 0.2", 0.1)
row("At twenty percent: four hundredths", 4, f"100 x {toll(0.2)}.pay")
row("(screen) Double the bet, double the pay: 8", 8, f"100 x {toll(0.4)}.pay")
row("A win of a fifth is only eighteen hundredths on the ruler", 18, f"100 x {steps(0.2)}.step_up_after_a_win")
SHORT = "S1d_more_counts.the_toll_at_20_percent_in_hundredths"
row("two short", 2, f"{SHORT}.a_win_is_short_of_20_by")
row("(screen) 1.8", 1.8, f"{SHORT}.a_win_is_short_of_20_by", 0.1)
row("A loss is twenty-two", 22, f"100 x {steps(0.2)}.step_down_after_a_loss")
row("two long", 2, f"{SHORT}.a_loss_is_longer_than_20_by")
row("(screen) 2.3", 2.3, f"{SHORT}.a_loss_is_longer_than_20_by", 0.1)
row("Together four", 4, f"{SHORT}.together")
row("(screen) 4.1", 4.1, f"{SHORT}.together", 0.1)
row("(screen) the corner, a fifth of a fifth: 4.0", 4.0, f"{SHORT}.the_corner", 0.1)
row("every flip, won or lost, pays a toll of about two hundredths", 2, f"100 x {toll(0.2)}.toll")
row("The pay was four", 4, f"100 x {toll(0.2)}.pay")
row("Two are left", 2, f"100 x {toll(0.2)}.left")
row("the two percent of the top", 2, "S1_one_flip.table[share_bet=0.2].typical_percent_per_flip")
row("The pay doubles: eight", 8, f"100 x {toll(0.4)}.pay")
row("four times as large: eight", 8, f"100 x {toll(0.4)}.toll")
row("Nothing is left", 0, f"100 x {toll(0.4)}.left")
row("At the top the toll eats half the pay", 0.5, f"{toll(0.2)}.toll / {toll(0.2)}.pay", 0.1)
row("At twice the top, all of it (1 = all)", 1, f"{toll(0.4)}.toll / {toll(0.4)}.pay")
row("It says forty", 40, "100 x S1_one_flip.parabola.share_with_zero_growth")
row("the true ground is just under thirty-nine", 39, f"100 x {GROUND}", 1, "under")
row("(screen) a lopsided bet, twice the top: 80%", 80, f"100 x 2 x {other(0.9, 0.2)}.best_share")
KEEP = "S1c_counting_steps.half_size_from_pay_and_toll"
row("The pay halves: four becomes two", 2, f"100 x {KEEP}.pay")
row("it falls to a quarter: two becomes a half", 0.5, f"100 x {KEEP}.toll", 0.1)
row("One and a half, out of two", 1.5, f"100 x {KEEP}.left", 0.1)
row("Half the size keeps about three quarters", 0.75, "S1_one_flip.half_the_best_share_keeps", 0.01)
row("After three hundred flips: twenty-three hundred dollars", 2300, middle(0.1), 100)
row("(screen) $2,279", 2279, middle(0.1))
row("against ten thousand five hundred", 10500, middle(0.2), 100)
LIST, TRADES = "S10_stream_of_returns.the_coin_as_a_list", "S10_stream_of_returns.made_up_trades"
row("point two over one (the average)", 0.2, f"{LIST}.mean_return_m", 0.1)
row("point two over one (the average of the squares)", 1, f"{LIST}.mean_squared_return_s2")
row("Twenty percent again", 20, f"100 x {LIST}.sketch_of_best_L_m_over_s2")
row("twenty trades I made up", 20, f"len({TRADES}.results_in_percent_of_the_stake)")
row("about five times your money", 5, f"{TRADES}.best_L")
row("(screen) 5.0", 5.0, f"{TRADES}.best_L", 0.1)
WORST = f"min({TRADES}.results_in_percent_of_the_stake) x {TRADES}.best_L"
row("the worst trade alone takes almost half the account", 0.5, f"-0.01 x {WORST}", 0.1, "under")
row("(screen) -45% of the account", -45, WORST)

part("Back to the sixty-one")
paper("Forty-one of them ... bet on tails at least once", "41 (67 %)", HD, "p. 4")
row("two in three", 2, "3 x 41 / 61")
paper("Only five had ever heard of the formula", "5 of 61", HD, "p. 3")
paper("every flip the half hour allowed", "about 300 flips", HD, "p. 5 and its footnote 10")
row("Five or six times in a thousand", (5, 6), f"1000 x {replay(0.2)}.share_bust_as_the_paper_counts", 1, "between")
paper("The real players: twenty-eight in a hundred", "28 %", HD, "p. 3")
row("(screen) 57 of 61 reach the maximum", 57, "S5_experiment.groups_of_61[0.2].players_at_the_cap.exact.average")
paper("(screen) the game's maximum payout: $250", "$250", HD, "pp. 1-2")
row("the hundred and nineteen flips the real players averaged (7,253 flips, paper p. 3)", 119, "7253 / 61")
SHORTER = "S5b_fewer_flips.table[flips=119, share_bet=0.2].exact"
row("two times in three", 2, f"3 x {SHORTER}.share_at_the_cap")
row("(screen) about 40 of 61", 40, f"61 x {SHORTER}.share_at_the_cap")
row("(screen) broke: 13 or 14 in 1,000", (13, 14), f"1000 x {SHORTER}.share_bust_as_the_paper_counts", 1, "between")
row("to go broke as often as they did, a steady bettor needs over forty percent", 40,
    "100 x first_share_that_goes_broke_as_often_as(17 / 61, S5_experiment.table)", 10, "over")
row("(screen) At forty percent most still touch it: 70 in 100", 70, f"100 x {replay(0.4)}.share_at_the_cap")
PLAY_ON = "S5c_when_the_maximum_is_lifted.table[share_bet=0.4].those_who_reach_it_and_play_on"
row("about half of them fall back", 0.5, f"{PLAY_ON}.share_below_250_at_the_end", 0.1)
RIDE = "S6b_one_ride.chosen.bets[0.2]"
row("climb to three hundred seventy-seven", 377, f"{RIDE}.high_before_the_deepest_fall")
row("then fall to thirty-nine", 39, f"{RIDE}.low_of_the_deepest_fall")
row("almost nine tenths gone", 0.9, f"{RIDE}.deepest_fall", 0.1, "under")
row("still ends near ten thousand five hundred", 10500, f"{RIDE}.end_sum", 100)
row("forty-five in a hundred are at some moment below half their start", 45,
    f"100 x {ride(0.2)}.exact.share_ever_below_half_of_the_start")
row("(screen) half their start: $12.50", 12.50, "S0_meta.rules.start_cents / 100 / 2", 0.01)
row("half of all players, at some moment, lose ninety percent or more", 90,
    f"100 x {ride(0.2)}.played.median_of_the_deepest_drawdown")
row("One loss is a step of twenty-two hundredths", 22, f"100 x {steps(0.2)}.step_down_after_a_loss")
row("The average step is two", 2, "100 x S1_one_flip.growth_at[0.2]")
row("One tail costs eleven flips of growth", 11,
    "S1d_more_counts.one_loss_in_flips_of_average_growth[share_bet=0.2].flips_of_growth_one_loss_costs")
row("At half the size, only one in ten ever falls below half the start", 1,
    f"10 x {ride(0.1)}.exact.share_ever_below_half_of_the_start")
row("(screen) the deepest fall at 10 %: -61%", -61, f"-100 x {ride(0.1)}.played.median_of_the_deepest_drawdown")
row("(screen) the deepest fall at 30 %: -99%", -99, f"-100 x {ride(0.3)}.played.median_of_the_deepest_drawdown")
row("its top is at ten percent", 10, "100 x S1_one_flip.coin_55.best_share")
row("its ground just under twenty", 20, "100 x S1_one_flip.coin_55.share_with_zero_growth", 1, "under")
row("Your twenty percent stands at twice the best size", 2, "0.2 / S1_one_flip.coin_55.best_share")
row("Growth zero", 0, "100 x S7_unknown_edge[growth_at_share_0.2_if_the_true_chance_is_0.55]", 0.1)
GUESS = "S7_unknown_edge.after_watching[flips_watched=25]"
row("Players watch twenty-five flips", 25, f"{GUESS}.flips_watched")
row("Fifteen in a hundred land past the true hill's ground", 15,
    f"100 x {GUESS}.bets_the_full_estimate.exact.share_of_players_whose_money_shrinks")
row("Betting half of that estimate grew three and a half times as fast", 3.5,
    f"{GUESS}.bets_half_of_it.exact.average_growth / {GUESS}.bets_the_full_estimate.exact.average_growth", 0.1)
row("half of it still keeps about three quarters of the growth", 0.75, "S1_one_flip.half_the_best_share_keeps", 0.01)
row("If it is twice too high, the full bet earns nothing", 0,
    "100 x S7_unknown_edge[growth_at_share_0.2_if_the_true_chance_is_0.55]", 0.1)
SURER = "S7_unknown_edge.after_watching[flips_watched=100]"
row("after a hundred flips watched, the full estimate was ahead (over 1 = ahead)", 1,
    f"{SURER}.bets_the_full_estimate.exact.average_growth / {SURER}.bets_half_of_it.exact.average_growth", 1, "over")
paper("likely costs no more than a quarter of the growth", "no more than 25 %", THORP, "p. 412")

part("The ending")
row("twenty cents over one dollar, a fifth", 0.2, f"{other(0.6, 1)}.formula_p_minus_q_over_b", 0.1)
row("Five dollars first", 5, f"25 x {TOP}")
row("six after a win", 6, f"25 x (1 + {TOP}) x {TOP}")
row("four after a loss", 4, f"25 x (1 - {TOP}) x {TOP}")
row("growth is gone at about twice that size", 2, f"{GROUND} / {TOP}")
row("Half that size still keeps about three quarters of the growth", 0.75,
    "S1_one_flip.half_the_best_share_keeps", 0.01)


# ================================================================ the table
INTRO = """# Every number of the film, checked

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
"""


def show(value, place=None):
    """The value with up to ten digits, or the film's number with as many decimals as the film says."""
    if isinstance(value, tuple):
        return " or ".join(str(v) for v in value)
    if place is None:
        return f"{value:,.10g}"
    decimals = len(f"{place:g}".partition(".")[2])                    # 0.01 has two, 100 has none
    return f"{value:,.{decimals}f}"


def main():
    lines, count = [INTRO], 0
    for r in ROWS:
        if isinstance(r, str):
            lines += [f"\n## {r}\n", "| no. | in the film | film | value | where it comes from | rounded to | agrees |",
                      "|---|---|---|---|---|---|---|"]
            continue
        count += 1
        if "printed" in r:
            lines.append(f"| {count} | {r['words']} | {r['printed']} | in the paper | {r['source']} | | |")
        else:
            place = f"{r['place']:g}" + (f", {r['how']}" if r["how"] else "")
            answer = "yes" if r["agrees"] else "**NO**"
            lines.append(f"| {count} | {r['words']} | {show(r['film'], r['place'])} | {show(r['value'])} | "
                         f"`{r['sum']}` | {place} | {answer} |")
    checked = [r for r in ROWS if "agrees" in r]
    screen = [r for r in checked if r["words"].startswith("(screen)")]
    spoken = [r for r in checked if r not in screen]

    def good(rows):
        return f"{sum(r['agrees'] for r in rows)} of {len(rows)}"

    end = [f"Checked: {len(checked)} numbers.",
           f"Spoken numbers that agree with their value under normal rounding: {good(spoken)}.",
           f"Numbers on the screen that agree: {good(screen)}."]
    end += [f"Does not agree: {r['words']}. The value is {show(r['value'])}. {r['why']}."
            for r in checked if not r["agrees"]]
    end += [f"Another {count - len(checked)} numbers are quoted from the papers, with the page. "
            "This program cannot check them."]
    lines += ["\n## The result\n"] + [f"- {line}" for line in end]
    (HERE / "FILM_NUMBERS.md").write_text("\n".join(lines) + "\n")
    print("\n".join(end + ["The whole table: FILM_NUMBERS.md"]))


if __name__ == "__main__":
    main()
