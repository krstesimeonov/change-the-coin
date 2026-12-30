"""
A coin that lands heads 60 % of the time, played with many bet sizes, many times.

You bet a share f of your money on heads, at even money: heads turns 1 into 1 + f, tails turns 1 into 1 - f.
Which share is best? This program works it out exactly where it can, plays it out with random flips where the
rules get messy, and compares the two. It is a calculation about a coin game. It is not advice about money.

Run:     python3 run.py             (Python 3 and numpy; writes its files next to this program)
         python3 run.py some_folder (writes them there instead)
Writes:  results.json      every number, not rounded; the same file, byte for byte, on every run
         flips_1000.json   1,000 sequences of 300 flips, for drawing pictures
         run_info.json     date and running time (kept apart, because they change from run to run)
"""
import datetime, itertools, json, math, pathlib, platform, sys, time
from fractions import Fraction
import numpy as np

# ---------------------------------------------------------------- every rule of the game, in one place
RULES = {
    "seed": 20261228,
    "chance_of_heads": 0.6,
    "start_cents": 2500,               # each player starts with 25 dollars
    "cap_cents": 25000,                # the largest payout is 250 dollars; a player who reaches it stops
    "least_bet_cents": 1,              # the smallest bet while the player has money
    "bust_below_cents": 200,           # the paper calls a player bust who ends with less than 2 dollars
    "most_flips": 300,                 # 30 minutes, about 300 flips
    "bet_only_what_the_cap_needs": False,  # True: near the cap, never bet more than is missing to reach it
    "players": 100_000,                # simulated players per bet size
    "groups": 10_000,                  # simulated groups ...
    "group_size": 61,                  # ... as large as the real one
    "fixed_bet_cents": 500,            # my model (b): this sum on every flip
    "first_bet_of_doubling_cents": 250,    # my model (c): this sum, doubled after every loss
    "largest_share_after_watching": 0.99,  # S7: a player who saw only heads still keeps 1 % back
}
# S10: a made-up list of trades, not real trades. Each number is the result in per cent of the stake.
MADE_UP_TRADES = (4, -2, 7, 1, -5, 3, 12, -3, 2, -9, 6, 8, -1, 5, -4, 2, 9, -6, 4, -3)
# S5b: the same experiment, but the game ends earlier. Its random flips have their own seed.
FEWER_FLIPS = {"seed": 20261229, "flips": (60, 119, 200, 300), "share_bet_in_percent": (5, 10, 15, 20, 30, 40, 50),
               "flips_of_all_real_players": 7253, "real_players": 61}
# S5c: the players who reach the maximum play on without one. Their random flips have their own seed.
PLAY_ON = {"seed": 20261230, "players": 200_000, "share_bet_in_percent": (20, 40)}
# S6b: two stored players whom the film's script and its fact checker name, shown next to the one the rule chooses.
NAMED_PLAYERS = (693, 988)
P = RULES["chance_of_heads"]
Q = 1 - P
FLIPS = RULES["most_flips"]
PLAYERS = RULES["players"]
START, CAP = RULES["start_cents"], RULES["cap_cents"]


def random_flips(section, flips, players):
    """True = heads. One row per flip, one column per player. Each section has its own stream of random numbers."""
    rng = np.random.default_rng([RULES["seed"], section])
    return np.array([rng.random(players) < P for _ in range(flips)])


# ---------------------------------------------------------------- tools
def growth(f, p=P, b=1.0):
    """G: average growth of the logarithm of the money per flip. b = what a win pays for each 1 staked."""
    return p * math.log(1 + b * f) + (1 - p) * math.log(1 - f)


def bisect(function, low, high):
    """The place between low and high where a function goes from above zero to below zero (halve, and halve again)."""
    while True:
        middle = (low + high) / 2
        if middle in (low, high):
            return middle
        if function(middle) > 0:
            low = middle
        else:
            high = middle


def best_share(p=P, b=1.0):
    """The top of the hill: the place where the slope of G goes from up to down."""
    return bisect(lambda f: p * b / (1 + b * f) - (1 - p) / (1 - f), 0.0, 1 - 1e-12)


def zero_share(p=P, b=1.0):
    """The share beyond the top at which G is back at zero."""
    return bisect(lambda f: growth(f, p, b), best_share(p, b), 1 - 1e-12)


def binomial(n, p=P):
    """The chances of 0, 1, ... n heads in n flips."""
    return np.array([math.comb(n, k) * p**k * (1 - p)**(n - k) for k in range(n + 1)])


def point(values, weights, level):
    """The smallest value that has at least this part of the weight at or below it (level 0.5 = the median)."""
    order = np.argsort(values, kind="stable")
    heaped = np.cumsum(np.asarray(weights)[order])
    place = np.searchsorted(heaped, level * heaped[-1] * (1 - 1e-12))
    return np.asarray(values)[order][place]


# ---------------------------------------------------------------- random result against exact result
CHECKS = {}


def check(section, name, got, exact, error, slack=0.0):
    """Stop the program if a simulated number is more than 5 standard errors from the exact one."""
    gap = abs(got - exact)
    if gap > 5 * error + slack + 1e-12:
        sys.exit(f"CHECK FAILED {section} {name}: played {got}, exact {exact}, standard error {error}")
    note = CHECKS.setdefault(section, {"comparisons": 0, "largest_gap_in_standard_errors": 0.0, "where": ""})
    note["comparisons"] += 1
    if error > 0 and slack < error and gap / error > note["largest_gap_in_standard_errors"]:
        note["largest_gap_in_standard_errors"], note["where"] = gap / error, name


def check_share(section, name, got, exact, n):
    """A share of n players. The slack of one player matters only for very rare things."""
    check(section, name, got, exact, math.sqrt(max(exact * (1 - exact), 0) / n), slack=1 / n)


def check_point(section, name, got, values, weights, level, n):
    """A median or a 5 % point: ask the exact chances how much weight lies below `got` and up to `got`."""
    total = np.sum(weights)
    below, up_to = np.sum(weights[values < got]) / total, np.sum(weights[values <= got]) / total
    check(section, name, min(max(level, below), up_to), level, math.sqrt(level * (1 - level) / n))


# ---------------------------------------------------------------- S1 one flip, exact
def s1_one_flip():
    def hill(p):
        top = best_share(p)
        return {"best_share": top, "growth_at_best_share": growth(top, p), "share_with_zero_growth": zero_share(p)}

    rows = []
    for i in range(100):
        f = i / 100
        g = growth(f)
        rows.append({"share_bet": f, "growth": g, "typical_factor_per_flip": math.exp(g),
                     "typical_percent_per_flip": 100 * math.expm1(g), "doublings_per_flip": g / math.log(2),
                     "average_factor_per_flip": 1 + (P - Q) * f, "parabola": (P - Q) * f - f * f / 2})
    highest = max(rows, key=lambda row: row["growth"])["share_bet"]
    assert abs(highest - best_share()) < 0.005          # the table and the solver agree about the top
    return {
        "coin_60": hill(0.6), "coin_55": hill(0.55), "coin_70": hill(0.7),
        "typical_factor_at_best_share": math.exp(growth(best_share())),
        "half_the_best_share_keeps": growth(best_share() / 2) / growth(best_share()),
        "growth_at": {str(f): growth(f) for f in (0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.8)},
        "parabola": {"best_share": P - Q, "growth_at_best_share": (P - Q)**2 / 2,
                     "share_with_zero_growth": 2 * (P - Q)},
        "table": rows,
    }


# ---------------------------------------------------------------- S1b why the hill bends, exact
def s1b_steps_and_nudge():
    """In logarithms a win is a step up and a loss is a step down, and the step down is the longer one.
    The sketch is reckoned in fractions, so that a zero comes out as zero, without dust in the 17th digit."""
    edge = 2 * Fraction(str(P)) - 1                                   # p - q = 1/5

    def sketch(share):
        return edge * share, share * share / 2                        # what the edge pays, and the toll

    steps = []
    for i in range(100):
        f, (pay, toll) = i / 100, sketch(Fraction(i, 100))
        up, down = math.log(1 + f), abs(math.log(1 - f))
        assert math.isclose(P * up - Q * down, growth(f), abs_tol=1e-15)
        steps.append({"share_bet": f, "step_up_after_a_win": up, "step_down_after_a_loss": down,
                      "one_win_and_one_loss_together": math.log(1 - f * f), "half_of_share_squared": float(toll),
                      "pay_of_the_edge": float(pay), "sketch_growth": float(pay - toll),
                      "exact_growth": growth(f)})
    nudge = []
    for i in (10, 20, 30):                                            # bet one point more: from i % to i + 1 %
        f, more = Fraction(i, 100), Fraction(i + 1, 100)
        win, loss = (more - f) / (1 + f), (more - f) / (1 - f)
        row = {"share_bet": f, "win_takes_1_to_before": 1 + f, "win_takes_1_to_after": 1 + more,
               "each_win_larger_by": win, "loss_takes_1_to_before": 1 - f, "loss_takes_1_to_after": 1 - more,
               "each_loss_deeper_by": loss, "six_wins_gain": 6 * win, "four_losses_cost": 4 * loss,
               "net_per_ten_flips": 6 * win - 4 * loss}
        nudge.append({**{key: float(number) for key, number in row.items()},
                      "exact_change_of_growth_per_ten_flips": 10 * (growth(float(more)) - growth(float(f)))})
    tolls, exact_top = [], growth(best_share())
    for i in (5, 10, 20, 30, 40):
        f, (pay, toll) = i / 100, sketch(Fraction(i, 100))
        tolls.append({"share_bet": f, "pay": float(pay), "toll": float(toll), "left": float(pay - toll),
                      "exact_growth": growth(f), "left_as_share_of_the_top": float((pay - toll) / (edge * edge / 2)),
                      "exact_as_share_of_the_top": growth(f) / exact_top})
    return {"steps_table": steps, "nudge_one_more_point": nudge, "pay_and_toll": tolls}


# ---------------------------------------------------------------- S2 small cases, by counting every outcome
def s2_small_cases():
    two = []
    for order in itertools.product("HT", repeat=2):
        money, chance, path = 100.0, 1.0, []
        for flip in order:
            money *= 1.5 if flip == "H" else 0.5
            chance *= P if flip == "H" else Q
            path.append(money)
        two.append({"order": "".join(order), "chance": chance, "money_after_each_flip": path})
    chance_of_end = {}
    for row in two:
        end = row["money_after_each_flip"][-1]
        chance_of_end[end] = chance_of_end.get(end, 0) + row["chance"]
    likely = max(chance_of_end, key=chance_of_end.get)

    def ten_flips(f):
        chance = [0.0] * 11
        for order in itertools.product((1, 0), repeat=10):          # all 1,024 orders
            wins = sum(order)
            chance[wins] += P**wins * Q**(10 - wins)
        assert np.allclose(chance, binomial(10), rtol=1e-12)
        end = [100 * (1 + f)**k * (1 - f)**(10 - k) for k in range(11)]
        return {"rows": [{"wins": k, "chance": chance[k], "end_sum": end[k]} for k in range(11)],
                "end_sum_for_6_wins": end[6], "average_end_sum": sum(c * e for c, e in zip(chance, end)),
                "chance_to_end_below_the_start": sum(c for c, e in zip(chance, end) if e < 100)}

    return {
        "two_flips_half_bet_from_100": {
            "orders": two, "average_end_sum": sum(r["chance"] * r["money_after_each_flip"][-1] for r in two),
            "most_likely_end_sum": likely, "chance_of_most_likely_end_sum": chance_of_end[likely]},
        "one_win_one_loss_from_100": {str(f): 100 * (1 + f) * (1 - f) for f in (0.1, 0.2, 0.5, 0.9)},
        "ten_flips_from_100": {"0.5": ten_flips(0.5), "0.2": ten_flips(0.2)},
        "bet_everything_from_1": [{"flips": n, "chance_to_still_have_money": P**n, "end_sum_if_so": 2**n,
                                   "average_end_sum": (2 * P)**n} for n in range(1, 21)],
    }


# ---------------------------------------------------------------- S3 many flips, exact
def s3_many_flips():
    rows = []
    for f in (0.05, 0.10, 0.20, 0.30, 0.40, 0.50, 0.60, 0.80, 0.99):
        for n in (10, 50, 100, 300):
            chance = binomial(n)
            end = np.array([(1 + f)**k * (1 - f)**(n - k) for k in range(n + 1)])
            average = (1 + (P - Q) * f)**n
            assert math.isclose(np.sum(chance * end), average, rel_tol=1e-9)
            rows.append({"share_bet": f, "flips": n, "average": average, "median": point(end, chance, 0.5),
                         **{f"point_{level}_percent": point(end, chance, level / 100) for level in (5, 25, 75, 95)},
                         "chance_below_start": np.sum(chance[end < 1]),
                         "chance_below_a_tenth": np.sum(chance[end < 0.1]),
                         "chance_above_ten_times": np.sum(chance[end > 10])})
    row = next(r for r in rows if r["share_bet"] == 0.20 and r["flips"] == 300)
    return {"from_25_dollars_share_0.2_flips_300": {"median": 25 * row["median"], "average": 25 * row["average"]},
            "table_start_is_1": rows}


# ---------------------------------------------------------------- S4 the flips for the pictures
def s4_flips_for_pictures(folder):
    heads = random_flips(4, 300, 1000).T                              # now one row per sequence
    check_share("S4", "share of heads", heads.mean(), P, heads.size)
    text = ["".join("H" if h else "T" for h in row) for row in heads]
    (folder / "flips_1000.json").write_text(json.dumps(
        {"seed": RULES["seed"], "chance_of_heads": P, "sequences": text}, indent=0) + "\n")

    def ride(f):
        return np.cumprod(np.where(heads[0, :20], 1 + f, 1 - f)).tolist()

    return {"share_of_heads_in_all_flips": heads.mean(),
            "wins_in_sequence": [{"sequence": i, **{f"after_{n}": heads[i, :n].sum() for n in (10, 50, 100, 300)}}
                                 for i in range(10)],
            "sequence_0_first_20_flips": text[0][:20],
            "sequence_0_money_after_each_flip_start_1": {str(f): ride(f) for f in (0.05, 0.2, 0.6)}}


def s4b_hill_from_the_flips(folder):
    """The hill again, now read off the stored flips: what growth per flip did these 1,000 players really get?"""
    sequences = json.loads((folder / "flips_1000.json").read_text())["sequences"]
    players, n = len(sequences), len(sequences[0])
    wins = np.array([text.count("H") for text in sequences])          # the order of the flips does not change the end
    rows = []
    for i in range(100):
        f = i / 100
        per_flip = (wins * math.log(1 + f) + (n - wins) * math.log(1 - f)) / n        # ln(end money) / 300
        rows.append({"share_bet": f, "mean_growth": per_flip.mean(),
                     "median_growth": point(per_flip, np.ones(players), 0.5), "exact_growth": growth(f)})
    top = max(rows, key=lambda row: row["mean_growth"])["share_bet"]

    def largest_gap(up_to):
        return max(abs(row["mean_growth"] - row["exact_growth"]) for row in rows if row["share_bet"] <= up_to)

    def standard_error(f):                                            # of the mean growth of a group of this size
        return math.log((1 + f) / (1 - f)) * math.sqrt(P * Q / (n * players))

    check("S4b", "mean growth at share 0.2", rows[20]["mean_growth"], growth(0.2), standard_error(0.2))
    median_wins = point(wins, np.ones(players), 0.5)
    check_point("S4b", "median number of wins", median_wins, np.arange(n + 1), binomial(n), 0.5, players)
    return {"players": players, "flips": n, "median_wins": median_wins,
            "share_bet_with_the_highest_mean_growth": top,
            "first_share_above_it_where_the_median_player_ends_below_the_start":
                next(row["share_bet"] for row in rows if row["share_bet"] > top and row["median_growth"] < 0),
            "top_of_this_groups_hill_between_the_table_points": 2 * wins.mean() / n - 1,
            "largest_gap_between_mean_and_exact_up_to_share_0.5": largest_gap(0.5),
            "standard_error_of_the_mean_at_share_0.5": standard_error(0.5),
            "largest_gap_between_mean_and_exact_in_the_whole_table": largest_gap(1),
            "table": rows}


# ---------------------------------------------------------------- S5 the experiment replayed, in whole cents
MONEY = np.arange(CAP + 1)                                            # every sum a player can have, in cents


def bet_table(wish):
    """Turn the bet a player would like into a legal bet. Row = losses in a row so far, column = money in cents."""
    bet = np.minimum(np.maximum(np.atleast_2d(wish), RULES["least_bet_cents"]), MONEY)
    if RULES["bet_only_what_the_cap_needs"]:
        bet = np.minimum(bet, CAP - MONEY)
    bet[:, CAP] = 0                                                   # at the cap the game is over
    return bet


def share_of_money(percent):
    return bet_table((MONEY * percent + 50) // 100)                   # rounded to the cent, half a cent goes up


def play_exact(bet, flips=FLIPS):
    """Follow the chance of every sum of money, flip by flip. No randomness.
    Returns the chance of each final sum, and the chance to reach the cap at flip 0, 1, 2 ..."""
    rows, size = bet.shape
    losses = np.arange(rows)[:, None]
    after_win = np.minimum(MONEY + bet, CAP)                          # a win: no losses in a row, row 0
    after_loss = MONEY - bet + size * np.minimum(losses + 1, rows - 1)
    arrives = (after_win == CAP) & (MONEY < CAP)
    chance = np.zeros((rows, size))
    chance[0, START] = 1
    reached = np.zeros(flips + 1)
    for n in range(1, flips + 1):
        reached[n] = P * np.sum(chance[arrives])
        chance = (np.bincount(after_win.ravel(), P * chance.ravel(), rows * size)
                  + np.bincount(after_loss.ravel(), Q * chance.ravel(), rows * size)).reshape(rows, size)
    return chance.sum(axis=0), reached


def play_random(bet, heads):
    """Play the same game with random flips. Returns each player's final cents and the flip that reached the cap."""
    money = np.full(heads.shape[1], START)
    losses = np.zeros(heads.shape[1], dtype=int)
    reached = np.zeros(heads.shape[1], dtype=int)
    for n, head in enumerate(heads, start=1):
        stake = bet[losses, money]
        money = np.where(head, np.minimum(money + stake, CAP), money - stake)
        if len(bet) > 1:
            losses = np.where(head, 0, np.minimum(losses + 1, len(bet) - 1))
        reached[(money == CAP) & (reached == 0)] = n
    return money, reached


def describe(final, reached, total):
    """Both ways of playing end here: how much weight lies on each final sum, and on each flip that hit the cap."""
    return {"share_at_the_cap": final[CAP] / total, "share_with_nothing_left": final[0] / total,
            "share_under_1_dollar": np.sum(final[:100]) / total,
            "share_bust_as_the_paper_counts": np.sum(final[:RULES["bust_below_cents"]]) / total,
            "share_under_the_start": np.sum(final[:START]) / total,
            "average_payout": np.sum(MONEY * final) / total / 100, "median_payout": point(MONEY, final, 0.5) / 100,
            "median_flips_to_the_cap": point(np.arange(len(reached)), reached, 0.5) if np.sum(reached) > 0 else None}


def play_both(name, bet, heads, section="S5"):
    flips = len(heads)
    final, reached = play_exact(bet, flips)
    exact = describe(final, reached, 1.0)
    money, when = play_random(bet, heads)
    played = describe(np.bincount(money, minlength=CAP + 1),
                      np.bincount(when[when > 0], minlength=flips + 1), PLAYERS)
    for key in exact:
        if key.startswith("share"):
            check_share(section, f"{name}: {key}", played[key], exact[key], PLAYERS)
    spread = math.sqrt(np.sum(final * (MONEY / 100 - exact["average_payout"])**2))
    check(section, f"{name}: average payout", played["average_payout"], exact["average_payout"],
          spread / math.sqrt(PLAYERS))
    check_point(section, f"{name}: median payout", played["median_payout"], MONEY / 100, final, 0.5, PLAYERS)
    if played["median_flips_to_the_cap"] is not None:
        check_point(section, f"{name}: median flips to the cap", played["median_flips_to_the_cap"],
                    np.arange(flips + 1), reached, 0.5, np.sum(when > 0))
    return {"played": played, "exact": exact}


def groups_of_61(percent, heads):
    """Many groups as large as the real one: how many of the 61 reach the cap, how many end with nothing?"""
    size, groups = RULES["group_size"], RULES["groups"]
    final, _ = play_exact(share_of_money(percent))
    money, _ = play_random(share_of_money(percent), heads)
    result = {}
    for name, cents in (("players_at_the_cap", CAP), ("players_with_nothing_left", 0)):
        count = (money == cents).reshape(groups, size).sum(axis=1)
        chance, numbers = binomial(size, final[cents]), np.arange(size + 1)
        played = {"average": count.mean()}
        exact = {"average": size * final[cents]}
        check("S5", f"groups at {percent} %: average {name}", played["average"], exact["average"],
              math.sqrt(size * final[cents] * (1 - final[cents]) / groups), slack=1 / groups)
        for level in (5, 95):
            key = f"point_{level}_percent"
            played[key] = point(count, np.ones(groups), level / 100)
            exact[key] = point(numbers, chance, level / 100)
            check_point("S5", f"groups at {percent} %: {key} {name}", played[key], numbers, chance, level / 100, groups)
        result[name] = {"played": played, "exact": exact}
    return result


def s5_experiment():
    heads = random_flips(5, FLIPS, PLAYERS)                           # the same flips for every way of betting
    rows = [{"share_bet": i / 100, **play_both(f"share {i / 100}", share_of_money(i), heads)} for i in range(1, 101)]
    # one row per loss in a row: 2.50, 5, 10 ... (12 rows are more than anyone below 250 dollars can need)
    doubling = RULES["first_bet_of_doubling_cents"] * 2 ** np.arange(12)[:, None]
    models = {"note": "my models, not the players' data",
              "a_everything_on_every_flip": play_both("everything", bet_table(MONEY), heads),
              "b_5_dollars_on_every_flip": play_both("5 dollars", bet_table(RULES["fixed_bet_cents"]), heads),
              "c_double_after_every_loss": play_both("doubling", bet_table(doubling), heads)}
    many = random_flips(61, FLIPS, RULES["groups"] * RULES["group_size"])

    def highest(key):
        return max(rows, key=lambda row: row["exact"][key])["share_bet"]

    return {"share_bet_that_reaches_the_cap_most_often": highest("share_at_the_cap"),
            "share_bet_with_the_highest_average_payout": highest("average_payout"),
            "table": rows, "three_human_ways": models,
            "groups_of_61": {"0.2": groups_of_61(20, many), "0.1": groups_of_61(10, many)}}


def s5b_fewer_flips(rows_of_s5):
    """The rules of S5, but the game ends earlier. The real players made about 119 flips each, not 300."""
    rng = np.random.default_rng(FEWER_FLIPS["seed"])
    heads = np.array([rng.random(PLAYERS) < P for _ in range(max(FEWER_FLIPS["flips"]))])
    rows = []
    for flips in FEWER_FLIPS["flips"]:                                # a shorter game = the first flips of the long one
        for i in FEWER_FLIPS["share_bet_in_percent"]:
            both = play_both(f"{flips} flips, share {i / 100}", share_of_money(i), heads[:flips], "S5b")
            if flips == FLIPS:                                        # as long as in S5: must be the same numbers
                exact_in_s5 = next(row["exact"] for row in rows_of_s5 if row["share_bet"] == i / 100)
                if both["exact"] != exact_in_s5:
                    sys.exit(f"CHECK FAILED S5b share {i / 100}: 300 flips do not give the exact values of S5")
            rows.append({"flips": flips, "share_bet": i / 100, **both})
    everyone, players = FEWER_FLIPS["flips_of_all_real_players"], FEWER_FLIPS["real_players"]
    return {"flips_the_real_players_made_on_average": round(everyone / players),
            "note": f"{everyone:,} flips / {players} players, from the paper",
            "seed_of_the_played_flips": FEWER_FLIPS["seed"], "table": rows}


# ---------------------------------------------------------------- S6 the ride
def chance_of_a_fall(f, left, from_the_top):
    """Exact chance that at some moment within 300 flips only `left` (or less) remains: of the start, or, with
    from_the_top, of the player's own highest point. Follows the chance of (wins, losses) since that point."""
    wins, losses = np.ogrid[:FLIPS + 1, :FLIPS + 1]
    money = (1 + f)**wins * (1 - f)**losses
    fallen, new_top = money <= left, money >= 1
    chance = np.zeros(money.shape)
    chance[0, 0] = 1
    total = 0.0
    for _ in range(FLIPS):
        after = np.zeros(money.shape)
        after[1:, :] = P * chance[:-1, :]
        after[:, 1:] += Q * chance[:, :-1]
        total += np.sum(after[fallen])
        after[fallen] = 0
        if from_the_top:                                              # a new highest point: start counting again
            at_top = np.sum(after[new_top])
            after[new_top] = 0
            after[0, 0] = at_top
        chance = after
    return total


def s6_ride():
    heads = random_flips(6, FLIPS, PLAYERS)
    numbers, chances = np.arange(FLIPS + 1), binomial(FLIPS)
    wins_played = point(heads.sum(axis=0), np.ones(PLAYERS), 0.5)     # the median number of wins
    wins_exact = point(numbers, chances, 0.5)
    check_point("S6", "median number of wins", wins_played, numbers, chances, 0.5, PLAYERS)
    rows = []
    for f in (0.05, 0.10, 0.20, 0.30, 0.40):
        log_money = np.zeros(PLAYERS)
        top, lowest, deepest = np.zeros(PLAYERS), np.zeros(PLAYERS), np.zeros(PLAYERS)
        for head in heads:
            log_money += np.where(head, math.log(1 + f), math.log(1 - f))
            top = np.maximum(top, log_money)
            lowest = np.minimum(lowest, log_money)
            deepest = np.minimum(deepest, log_money - top)
        left = np.exp(deepest)                                        # what was left at the worst moment
        played = {"share_ever_below_half_of_the_start": np.mean(np.exp(lowest) < 0.5),
                  "share_with_a_50_percent_drawdown": np.mean(left <= 0.5),
                  "share_with_an_80_percent_drawdown": np.mean(left <= 0.2)}
        exact = {"share_ever_below_half_of_the_start": chance_of_a_fall(f, 0.5, False),
                 "share_with_a_50_percent_drawdown": chance_of_a_fall(f, 0.5, True),
                 "share_with_an_80_percent_drawdown": chance_of_a_fall(f, 0.2, True)}
        for key in exact:
            check_share("S6", f"share {f}: {key}", played[key], exact[key], PLAYERS)
        middle = point(left, np.ones(PLAYERS), 0.5)                   # half of the players kept this much or less
        up_to, below = (chance_of_a_fall(f, middle * (1 + tiny), True) for tiny in (1e-9, -1e-9))
        check("S6", f"share {f}: median drawdown", min(max(0.5, below), up_to), 0.5, 0.5 / math.sqrt(PLAYERS))
        played["median_of_the_deepest_drawdown"] = 1 - middle
        for result, wins in ((played, wins_played), (exact, wins_exact)):    # more wins, more money: same middle
            result["median_end_sum"] = (1 + f)**wins * (1 - f)**(FLIPS - wins)
        rows.append({"share_bet": f, "played": played, "exact": exact})
    return {"start_is": 1, "flips": FLIPS, "table": rows}


# ---------------------------------------------------------------- S7 the edge is not known exactly
def s7_unknown_edge():
    true_chances = [{"true_chance": i / 100, "growth_at_share_0.2": growth(0.2, i / 100),
                     "growth_at_share_0.1": growth(0.1, i / 100)} for i in range(50, 71)]
    limit = zero_share()
    rows = []
    for m in (25, 50, 100, 400, 1000):
        rng = np.random.default_rng([RULES["seed"], 7, m])
        heads_seen = sum(rng.random(PLAYERS) < P for _ in range(m))   # each player watches m flips
        count, chance = np.bincount(heads_seen, minlength=m + 1), binomial(m)
        row = {"flips_watched": m}
        for name, part in (("bets_the_full_estimate", 1.0), ("bets_half_of_it", 0.5)):
            shares = [part * min(max(2 * k / m - 1, 0), RULES["largest_share_after_watching"]) for k in range(m + 1)]
            g = np.array([growth(f) for f in shares])
            too_much = np.array(shares) > limit
            average = np.sum(chance * g)
            played = {"average_growth": np.sum(count * g) / PLAYERS,
                      "share_of_players_whose_money_shrinks": np.sum(count[too_much]) / PLAYERS}
            exact = {"average_growth": average, "share_of_players_whose_money_shrinks": np.sum(chance[too_much])}
            spread = math.sqrt(np.sum(chance * (g - average)**2))
            check("S7", f"{m} flips, {name}: growth", played["average_growth"], average, spread / math.sqrt(PLAYERS))
            check_share("S7", f"{m} flips, {name}: shrinks", played["share_of_players_whose_money_shrinks"],
                        exact["share_of_players_whose_money_shrinks"], PLAYERS)
            row[name] = {"played": played, "exact": exact}
        rows.append(row)
    return {"growth_at_share_0.2_if_the_true_chance_is_0.55": growth(0.2, 0.55),
            "true_chance_table": true_chances, "growth_if_the_chance_is_known": growth(best_share()),
            "after_watching": rows}


# ---------------------------------------------------------------- S8 other odds, S9 the bridge to information
def s8_other_odds():
    rows = []
    for p, b in ((0.6, 1), (0.5, 2), (0.25, 5), (0.9, 0.2)):
        top = best_share(p, b)
        assert abs(top - (p - (1 - p) / b)) < 1e-9                    # the solver and the formula p - q/b agree
        rows.append({"chance": p, "a_win_pays": b, "best_share": top, "formula_p_minus_q_over_b": p - (1 - p) / b,
                     "growth_at_best_share": growth(top, p, b), "share_with_zero_growth": zero_share(p, b)})
    return rows


def s9_information():
    bits, doublings = 1 + P * math.log2(P) + Q * math.log2(Q), growth(best_share()) / math.log(2)
    assert math.isclose(bits, doublings, rel_tol=1e-12)
    return {"one_plus_p_log2_p_plus_q_log2_q": bits, "doublings_per_flip_at_the_best_share": doublings}


# ---------------------------------------------------------------- S10 a list of returns instead of a coin, exact
def best_size_for_a_list(percents):
    """Put L times your money into every trade of the list (L above 1 = borrowed money). Which L grows fastest?"""
    r = np.array(percents) / 100
    m, s2 = np.mean(r), np.mean(r * r)
    limit = 1 / -np.min(r)                                            # at this L the worst trade takes everything

    def growth_at(size):                                              # average growth of the logarithm per trade
        return np.mean(np.log1p(size * r))

    almost = limit * (1 - 1e-12)
    best = bisect(lambda size: np.mean(r / (1 + size * r)), 0.0, almost)              # where the slope is zero
    table = [{"L": limit * i / 50, "growth": growth_at(limit * i / 50) if i < 50 else None,       # None: all is lost
              "sketch": m * (limit * i / 50) - s2 * (limit * i / 50)**2 / 2} for i in range(51)]
    return {"results_in_percent_of_the_stake": percents, "mean_return_m": m, "mean_squared_return_s2": s2,
            "best_L": best, "sketch_of_best_L_m_over_s2": m / s2,
            "growth_at_best_L": growth_at(best), "sketch_of_growth_at_best_L": m * m / s2 / 2,
            "L_with_zero_growth": bisect(growth_at, best, almost), "sketch_of_L_with_zero_growth": 2 * m / s2,
            "L_at_which_the_worst_trade_takes_everything": limit, "table": table}


def s10_stream_of_returns():
    coin = best_size_for_a_list((100,) * 6 + (-100,) * 4)             # the coin: six wins, four losses
    for got, exact in ((coin["best_L"], best_share()), (coin["growth_at_best_L"], growth(best_share())),
                       (coin["L_with_zero_growth"], zero_share())):
        assert math.isclose(got, exact, rel_tol=1e-9)                 # the same code finds the coin's numbers again
    return {"made_up_trades": {"note": "a made-up list of trades, not real trades",
                               **best_size_for_a_list(MADE_UP_TRADES)},
            "the_coin_as_a_list": coin}


# ---------------------------------------------------------------- the sections below use results from above
def row_of(table, **wanted):
    """The one row of a table whose entries are the wanted ones, for example share_bet=0.2, flips=300."""
    row, = (row for row in table if all(row[key] == value for key, value in wanted.items()))
    return row


def s1c_counting_steps(results):
    """Growth counted in steps: how many small steps fill a doubling, how many halvings 300 flips add up to. Exact."""
    many, start = results["S3_many_flips"]["table_start_is_1"], START / 100
    rows = []
    for f in (0.5, 0.2, 0.1):
        middle = start * row_of(many, share_bet=f, flips=FLIPS)["median"]
        assert math.isclose(start * math.exp(FLIPS * growth(f)), middle, rel_tol=1e-9)
        rows.append({"share_bet": f, "flips": FLIPS, "growth_per_flip": growth(f),
                     "halvings_or_doublings_of_the_middle_player": FLIPS * growth(f) / math.log(2),
                     "middle_player_from_25_dollars": middle})
    pair, wins = 1.5 * 0.5, 1.5 * 1.5                                 # bet half: a win and a loss; two wins
    ten = results["S2_small_cases"]["ten_flips_from_100"]["0.5"]["end_sum_for_6_wins"] / 100
    assert math.isclose(pair**4 * wins, ten, rel_tol=1e-12)
    half = row_of(results["S1b_steps_and_nudge"]["pay_and_toll"], share_bet=0.1)
    sketch = []
    for row in results["S8_other_odds"]:
        p, b = Fraction(str(row["chance"])), Fraction(str(row["a_win_pays"]))
        m, s2 = p * b - (1 - p), p * b * b + (1 - p)
        sketch.append({"chance": row["chance"], "a_win_pays": row["a_win_pays"],
                       "average_return_per_dollar_m": float(m), "average_squared_return_s2": float(s2),
                       "sketch_of_best_share_m_over_s2": float(m / s2), "true_best_share": row["best_share"]})
    return {"one_percent_steps_in_a_doubling": math.log(2) / math.log(1.01),
            "two_percent_steps_in_a_doubling": math.log(2) / math.log(1.02),
            "note": "halvings_or_doublings: below zero = halvings, above zero = doublings",
            "three_bets": rows,
            "six_wins_and_four_losses_at_half": {"one_pair_leaves": pair, "four_pairs_leave": pair**4,
                                                 "two_wins_give": wins, "together": pair**4 * wins},
            "twin_of_30_percent": bisect(lambda f: growth(0.3) - growth(f), 0.0, best_share()),
            "half_size_from_pay_and_toll": {
                **{key: half[key] for key in ("share_bet", "pay", "toll", "left", "left_as_share_of_the_top")},
                "exact_share_of_the_top_from_S1": results["S1_one_flip"]["half_the_best_share_keeps"]},
            "the_sketch_m_over_s2_on_the_bets_of_S8": sketch}


def s3b_who_holds_the_average(results, folder):
    """Bet half, 300 flips, no maximum: how lucky are those who carry the average? Exact, then the stored 1,000."""
    f, start = 0.5, START / 100
    in_s3 = row_of(results["S3_many_flips"]["table_start_is_1"], share_bet=f, flips=FLIPS)
    chance, heads = binomial(FLIPS), np.arange(FLIPS + 1)
    end = np.array([start * ((1 + f)**k * (1 - f)**(FLIPS - k)) for k in range(FLIPS + 1)])
    average, middle = start * in_s3["average"], start * in_s3["median"]
    assert math.isclose(np.sum(chance * end), average, rel_tol=1e-9) and point(end, chance, 0.5) == middle
    part = chance * end / np.sum(chance * end)                        # who holds which part of the average
    or_more = np.cumsum(part[::-1])[::-1]                             # held by the players with k heads or more
    chance_or_more = np.cumsum(chance[::-1])[::-1]

    def players_with(k):
        return {"chance_of_that_many_heads": chance_or_more[k], "one_player_in": 1 / chance_or_more[k],
                "players_needed_for_an_even_chance_to_see_one": math.log(2) / chance_or_more[k],
                "share_of_the_average_they_carry": or_more[k]}

    half, most = (int(heads[or_more >= level].max()) for level in (0.5, 0.99))
    lives = int(np.argmax(part))
    sequences = json.loads((folder / "flips_1000.json").read_text())["sequences"]
    stored_heads = np.array([text.count("H") for text in sequences])
    stored_end = end[stored_heads]
    ranking = np.argsort(-stored_heads, kind="stable")                # luckiest first
    return {"share_bet": f, "flips": FLIPS, "start": start,
            "note": "that many heads = that many or more. heads_needed = the largest number k for which the players "
                    "with k heads or more still carry this part of the average",
            "average_end_sum": average, "median_end_sum": middle, "median_heads": point(heads, chance, 0.5),
            "the_average_lives_at": lives, "end_sum_there": end[lives],
            "half_of_the_average": {"heads_needed_for_half_of_the_average": half, **players_with(half)},
            "99_percent_of_the_average": {"heads_needed_for_99_percent_of_the_average": most, **players_with(most)},
            "players_with_230_heads_or_more": players_with(230),      # the number the fact check of the script names
            "share_of_the_average_carried_by_players_with_at_most_k_heads":
                {str(k): np.sum(part[:k + 1]) for k in (180, 200, 209, 220)},
            "among_the_1000_stored_players": {
                "most_heads": stored_heads.max(), "id_of_that_player": ranking[0],
                "players_with_that_many_heads": np.sum(stored_heads == stored_heads.max()),
                "end_sum_of_the_luckiest": stored_end.max(), "average_end_sum_of_the_1000": stored_end.mean(),
                "share_of_all_their_money_held_by_the_luckiest": stored_end[ranking[0]] / stored_end.sum(),
                "share_of_all_their_money_held_by_the_luckiest_ten": stored_end[ranking[:10]].sum() / stored_end.sum(),
                "median_end_sum_of_the_1000": point(stored_end, np.ones(len(sequences)), 0.5),
                "players_who_end_above_the_start": np.sum(stored_end > start),
                "the_true_average_is_this_many_times_their_average": average / stored_end.mean()}}


def bet_without_a_maximum(money, percent):
    """The bet of S5 in whole cents for any sum: the share, half a cent goes up, at least 1 cent, never more than
    there is. (Reckoned in two parts, so that very large sums do not overflow.)"""
    bet = money // 100 * percent + (money % 100 * percent + 50) // 100
    return np.minimum(np.maximum(bet, RULES["least_bet_cents"]), money)


def s5c_when_the_maximum_is_lifted(results):
    """The rules of S5, but nobody is stopped at 250 dollars. What becomes of those who would have been?"""
    players, rng = PLAY_ON["players"], np.random.default_rng(PLAY_ON["seed"])
    flips = np.array([rng.random(players) < P for _ in range(FLIPS)])     # the same flips for both bet sizes
    rows = []
    for percent in PLAY_ON["share_bet_in_percent"]:
        f = percent / 100
        assert np.array_equal(bet_without_a_maximum(MONEY, percent)[:CAP], share_of_money(percent)[0, :CAP])
        money, reached = np.full(players, START, dtype=np.int64), np.zeros(players, dtype=bool)
        for head in flips:
            stake = bet_without_a_maximum(money, percent)
            money = np.where(head, money + stake, money - stake)
            assert money.max() < 2**62                                # far from the largest whole number there is
            reached |= money >= CAP
        in_s5 = row_of(results["S5_experiment"]["table"], share_bet=f)["exact"]["share_at_the_cap"]
        check_share("S5c", f"share {f}: share who reach the maximum", reached.mean(), in_s5, players)
        after, count = money[reached], int(reached.sum())
        middle = START / 100 * row_of(results["S3_many_flips"]["table_start_is_1"], share_bet=f, flips=FLIPS)["median"]
        median = point(money, np.ones(players), 0.5) / 100
        rows.append({
            "share_bet": f, "players": players, "share_who_reach_it": reached.mean(),
            "exact_share_at_the_cap_in_S5": in_s5,
            "gap_in_standard_errors": (reached.mean() - in_s5) / math.sqrt(in_s5 * (1 - in_s5) / players),
            "those_who_reach_it_and_play_on": {
                "players": count, "share_above_250_at_the_end": np.sum(after > CAP) / count,
                "share_below_250_at_the_end": np.sum(after < CAP) / count,
                "share_below_the_start_at_the_end": np.sum(after < START) / count,
                "median_end_sum": point(after, np.ones(count), 0.5) / 100, "the_highest_end_sum": after.max() / 100},
            "all_players_without_a_maximum": {
                "median_end_sum": median, "exact_median_end_sum_in_S3_from_25_dollars": middle,
                "median_is_this_many_times_the_exact_one": median / middle}})
    return {"seed_of_the_played_flips": PLAY_ON["seed"],
            "note": "nobody is stopped or cut back to 250 dollars: a win that passes 250 is paid in full",
            "table": rows}


def ride_of(heads, f):
    """One player, flip by flip, from 25 dollars, no maximum. Flip 0 is the start."""
    wins = [0, *np.cumsum(heads).tolist()]
    money = [START / 100 * ((1 + f)**w * (1 - f)**(n - w)) for n, w in enumerate(wins)]
    high_at = [0]                                                     # for each flip: where the highest sum so far was
    for n in range(1, len(money)):
        high_at.append(n if money[n] > money[high_at[-1]] else high_at[-1])
    fall = [1 - now / money[top] for now, top in zip(money, high_at)]
    low = max(range(len(money)), key=fall.__getitem__)
    high, lowest = high_at[low], min(range(len(money)), key=money.__getitem__)
    back = next((n for n in range(low, len(money)) if money[n] > money[high]), None)
    return {"end_sum": money[-1], "deepest_fall": fall[low],
            "high_before_the_deepest_fall": money[high], "high_before_the_deepest_fall_at_flip": high,
            "low_of_the_deepest_fall": money[low], "low_of_the_deepest_fall_at_flip": low,
            "flips_from_that_high_to_a_new_high": None if back is None else back - high,      # None: never again
            "lowest_sum_ever": money[lowest], "lowest_sum_ever_at_flip": lowest,
            "ever_below_the_start": money[lowest] < money[0],
            "ever_below_half_of_the_start": money[lowest] < money[0] / 2,
            "longest_run_of_tails": max(len(run) for run in "".join("H" if h else "T" for h in heads).split("H")),
            "sum_after_flip": {str(n): money[n] for n in (0, 25, 50, 75, 100, 150, 200, 250, 300)}}


def s6b_one_ride(results, folder):
    """Choose one stored player who is a fair picture of the middle, and follow this player's money."""
    sequences = json.loads((folder / "flips_1000.json").read_text())["sequences"]
    bets = (0.2, 0.1)
    in_s3, in_s6 = results["S3_many_flips"]["table_start_is_1"], results["S6_ride"]["table"]
    middle = {f: row_of(in_s6, share_bet=f)["played"]["median_of_the_deepest_drawdown"] for f in bets}
    exact_end = {f: START / 100 * row_of(in_s3, share_bet=f, flips=FLIPS)["median"] for f in bets}
    wanted = point(np.arange(FLIPS + 1), binomial(FLIPS), 0.5)        # the middle number of heads: 180
    rides = {}
    for player, text in enumerate(sequences):
        if text.count("H") == wanted:
            rides[player] = {f: ride_of([flip == "H" for flip in text], f) for f in bets}
            assert all(rides[player][f]["end_sum"] == exact_end[f] for f in bets)
    distance = {player: sum(abs(ride[f]["deepest_fall"] - middle[f]) for f in bets) for player, ride in rides.items()}
    order = sorted(rides, key=distance.get)

    def show(player):
        return {"player": player, "heads": sequences[player].count("H"),
                "distance_from_the_middle": distance[player], "place_among_the_candidates": order.index(player) + 1,
                "bets": {str(f): rides[player][f] for f in bets}}

    return {"rule": f"among the stored players with exactly {wanted} heads in {FLIPS} flips, the one for whom "
                    "|deepest fall at 0.2 - S6's median at 0.2| + "
                    "|deepest fall at 0.1 - S6's median at 0.1| is smallest; "
                    "deepest fall = the largest loss from the player's own highest sum so far, as a share of it",
            "start": START / 100, "candidates": len(rides),
            "S6_median_of_the_deepest_fall": {str(f): middle[f] for f in bets},
            "chosen": show(order[0]), "for_comparison": [show(player) for player in NAMED_PLAYERS]}


def s8b_nudge_other_odds(results):
    """One more point of bet at the best share, for bets that do not pay one to one: what the wins gain, what the
    losses cost. Reckoned in fractions, so that a zero comes out as zero. Exact."""
    rows, point_more = [], Fraction(1, 100)
    for chance, pays, share in ((0.5, 2, 0.25), (0.25, 5, 0.10), (0.6, 1, 0.20)):
        p, b, f = Fraction(str(chance)), Fraction(pays), Fraction(str(share))
        q, more = 1 - p, f + point_more
        best = (p * b - q) / b
        in_s8 = row_of(results["S8_other_odds"], chance=chance, a_win_pays=pays)["best_share"]
        assert best == f and math.isclose(in_s8, share, abs_tol=1e-9)  # the line and the top of the hill agree
        win, loss = b * point_more / (1 + b * f), point_more / (1 - f)
        row = {"average_gain_per_dollar": p * b - q, "best_share_by_the_line": best,
               "win_takes_1_to_before": 1 + b * f, "win_takes_1_to_after": 1 + b * more, "each_win_larger_by": win,
               "loss_takes_1_to_before": 1 - f, "loss_takes_1_to_after": 1 - more, "each_loss_deeper_by": loss,
               "wins_side_per_flip": p * win, "losses_side_per_flip": q * loss, "net_per_flip": p * win - q * loss}
        rows.append({"chance": chance, "a_win_pays": pays, "share_bet": share,
                     **{key: float(number) for key, number in row.items()},
                     "exact_change_of_growth_per_flip": growth(float(more), chance, pays) - growth(share, chance, pays),
                     "the_balance_in_words": f"{float(p)} x {pays} / {float(1 + b * f):.2f} = "
                                             f"{float(q)} x 1 / {float(1 - f):.2f}"})
    coin, in_s1b = rows[-1], row_of(results["S1b_steps_and_nudge"]["nudge_one_more_point"], share_bet=0.2)
    assert math.isclose(results["S1_one_flip"]["coin_60"]["best_share"], coin["best_share_by_the_line"], abs_tol=1e-9)
    for key in ("win_takes_1_to_before", "win_takes_1_to_after", "each_win_larger_by", "loss_takes_1_to_before",
                "loss_takes_1_to_after", "each_loss_deeper_by"):
        assert coin[key] == in_s1b[key]
    for here, there in (("wins_side_per_flip", "six_wins_gain"), ("losses_side_per_flip", "four_losses_cost"),
                        ("net_per_flip", "net_per_ten_flips"),        # six wins and four losses are ten flips
                        ("exact_change_of_growth_per_flip", "exact_change_of_growth_per_ten_flips")):
        assert math.isclose(10 * coin[here], in_s1b[there], abs_tol=1e-15)
    return rows


def s1d_more_counts(results):
    """The coin of the film: a loss counted in flips of average growth, and the steps in hundredths. Exact."""
    steps = results["S1b_steps_and_nudge"]["steps_table"]

    def in_hundredths(**numbers):
        """Each number x 100, and next to it the same number rounded to two decimals."""
        return {name: value for key, number in numbers.items()
                for name, value in ((key, 100 * number), (key + "_rounded", round(100 * number, 2)))}

    flips, sums = [], []
    for f in (0.05, 0.10, 0.20, 0.30):
        step = row_of(steps, share_bet=f)
        up, down, g = step["step_up_after_a_win"], step["step_down_after_a_loss"], growth(f)
        assert math.isclose(P * up / g - Q * down / g, 1, rel_tol=1e-9)  # an average flip is worth one average flip
        flips.append({"share_bet": f, "growth_per_flip": g,
                      "step_down_after_a_loss": down, "flips_of_growth_one_loss_costs": down / g,
                      "step_up_after_a_win": up, "flips_of_growth_one_win_gives": up / g})
    for f in (0.5, 0.2, 0.1):
        step = row_of(steps, share_bet=f)
        up, down = step["step_up_after_a_win"], step["step_down_after_a_loss"]
        sums.append({"share_bet": f, **in_hundredths(
            step_up=up, step_down=down, six_tenths_of_the_up_step=P * up, four_tenths_of_the_down_step=Q * down,
            average_step=growth(f))})
        assert math.isclose(P * up - Q * down, growth(f), abs_tol=1e-15)
    fifth, corner = row_of(steps, share_bet=0.2), Fraction(1, 5)**2
    up, down = fifth["step_up_after_a_win"], fifth["step_down_after_a_loss"]
    assert math.isclose((0.2 - up) + (down - 0.2), -math.log(1 - 0.2 * 0.2), abs_tol=1e-15)
    return {"note": "in hundredths: the logarithm x 100. Each number is rounded by itself, from the full number, so a "
                    "sum of rounded numbers can miss the rounded sum by 0.01",
            "one_loss_in_flips_of_average_growth": flips, "in_hundredths": sums,
            "the_toll_at_20_percent_in_hundredths": {"share_bet": 0.2, **in_hundredths(
                a_win_is=up, a_win_is_short_of_20_by=0.2 - up, a_loss_is=down, a_loss_is_longer_than_20_by=down - 0.2,
                together=down - up, the_corner=float(corner), half_of_it=float(corner / 2))}}


# ---------------------------------------------------------------- run everything
def main():
    started = time.time()
    folder = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parent)
    folder.mkdir(exist_ok=True)
    results = {"S0_meta": {"rules": RULES, "python": platform.python_version(), "numpy": np.__version__,
                           "date_and_running_time": "see run_info.json"}}
    for name, section in (("S1_one_flip", s1_one_flip), ("S1b_steps_and_nudge", s1b_steps_and_nudge),
                          ("S2_small_cases", s2_small_cases),
                          ("S3_many_flips", s3_many_flips), ("S4_flips", lambda: s4_flips_for_pictures(folder)),
                          ("S4b_hill_from_the_flips", lambda: s4b_hill_from_the_flips(folder)),
                          ("S5_experiment", s5_experiment),
                          ("S5b_fewer_flips", lambda: s5b_fewer_flips(results["S5_experiment"]["table"])),
                          ("S6_ride", s6_ride),
                          ("S7_unknown_edge", s7_unknown_edge), ("S8_other_odds", s8_other_odds),
                          ("S9_information", s9_information), ("S10_stream_of_returns", s10_stream_of_returns),
                          ("S1c_counting_steps", lambda: s1c_counting_steps(results)),
                          ("S3b_who_holds_the_average", lambda: s3b_who_holds_the_average(results, folder)),
                          ("S5c_when_the_maximum_is_lifted", lambda: s5c_when_the_maximum_is_lifted(results)),
                          ("S6b_one_ride", lambda: s6b_one_ride(results, folder)),
                          ("S8b_nudge_other_odds", lambda: s8b_nudge_other_odds(results)),
                          ("S1d_more_counts", lambda: s1d_more_counts(results))):
        results[name] = section()
        print(f"{name} done after {time.time() - started:.1f} seconds", flush=True)
    results["checks_random_against_exact"] = {"allowed_gap_in_standard_errors": 5, **CHECKS}
    to_plain = lambda number: number.item()                           # numpy number -> ordinary number
    (folder / "results.json").write_text(json.dumps(results, indent=1, allow_nan=False, default=to_plain) + "\n")
    (folder / "run_info.json").write_text(json.dumps(
        {"date": datetime.datetime.now().astimezone().isoformat(timespec="seconds"),
         "running_time_seconds": time.time() - started, "machine": platform.platform()}, indent=1) + "\n")
    for section, note in CHECKS.items():
        print(f"{section}: {note['comparisons']} comparisons with the exact value, "
              f"largest gap {note['largest_gap_in_standard_errors']:.2f} standard errors ({note['where']})")


if __name__ == "__main__":
    main()
