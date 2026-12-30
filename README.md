# Change the coin

This is the code of the film **"They Were Given a Winning Coin. 28% Went Broke."**
A coin lands heads 60 times in 100. Heads: you win what you bet. Tails: you lose it. You start with 25 dollars and bet
the same share of your money on every flip. **Which share makes the money of the middle player grow fastest?** The film
says 20 %, and at about twice that share the growth is gone, on a coin that wins. Check it, then change the coin.
**This is a calculation about a coin game. It is not advice about money.**

## Run it

You need Python 3. Open a terminal in this folder and type `python3 change_the_coin.py`:

```
The coin: heads 60 times in 100. A win pays 1 for each 1 you bet, a loss takes the bet.
best share: 20 %     f = (p x b - q) / b = (0.6 x 1 - 0.4) / 1 = 0.2
growth per flip there: +2.03 %
the growth is gone at: 38.9 %, which is 1.95 times the best share

                     #############
                ######################
            #############################
          ##################################
       #######################################
     ###########################################
   ###############################################
  ------------------------------------------------------------- growth 0
                                                   xxxxxxxxxxxx
                                                     xxxxxxxxxx
                                                      xxxxxxxxx
                           ^                      ^
  bet 0 % at the left edge, the marks at 20 % and 38.9 %

$25 of the middle player after 300 flips, calculated and played by 1,000 (seed 20261228)
  bet on each flip              calculated          played   end below $25
  half the best       10 %          $2,279          $2,785   3 of 1,000
  the best            20 %         $10,504         $15,756   40 of 1,000
  twice the best      40 %          $12.00          $28.00   491 of 1,000
  heads of that player                 180             181
Luck, no error: at the best share one more head is 1.5 times the money.
```

`#` is growth above the ground, `x` is growth below it. "Calculated" uses no luck: the middle player has 180 heads.
"Played" is 1,000 players with random flips. Their middle player had one head more, and that alone changes the end.

## Change the coin

**A weaker coin, 55 heads in 100: `python3 change_the_coin.py 55`.** The film's 20 % is now twice the best share.
(The output here is shortened: the picture and some lines are left out.)

```
best share: 10 %     f = (p x b - q) / b = (0.55 x 1 - 0.45) / 1 = 0.1
the growth is gone at: 19.9 %, which is 1.99 times the best share
  bet on each flip              calculated          played   end below $25
  half the best        5 %          $77.07          $77.07   91 of 1,000
  the best            10 %         $112.32         $112.32   180 of 1,000
  twice the best      20 %          $23.99          $23.99   501 of 1,000
```

**A fair coin, but a win pays 2 dollars for each dollar bet: `python3 change_the_coin.py 50 2`.**

```
best share: 25 %     f = (p x b - q) / b = (0.5 x 2 - 0.5) / 2 = 0.25
the growth is gone at: 50 %, which is 2.00 times the best share
  bet on each flip              calculated          played   end below $25
  half the best     12.5 %     $17,204,811     $17,204,811   0 of 1,000
  the best            25 %  $1,177,113,596  $1,177,113,596   0 of 1,000
  twice the best      50 %          $25.00          $25.00   457 of 1,000
```

**A fair coin that pays one to one: `python3 change_the_coin.py 50`.** It answers `best share: 0 % (no edge)`: no bet
size helps. **Other random flips:** a third number does it, for example `python3 change_the_coin.py 60 1 7`.

## Check the film

`python3 film_numbers.py` looks up the film's numbers in `results.json`, rounds, compares, and writes `FILM_NUMBERS.md`.
Of the numbers on the screen one does not agree: 1.25 stands at an arrow that grows by 1.258. The file says why.

```
Checked: 245 numbers.
Spoken numbers that agree with their value under normal rounding: 157 of 157.
Numbers on the screen that agree: 87 of 88.
```

## Run the whole test again

This needs numpy, a free package for Python (`python3 -m pip install numpy`), and about a minute:

    python3 run.py my_run
    cmp results.json my_run/results.json

`cmp` prints nothing when the two files are the same, byte for byte. The files here come from a Mac with Python 3.13.13
and numpy 2.5.5; other versions may change the last digits, and I did not try Linux or Windows. Without `my_run` the
program writes over the files here. All rules of the game stand in one list, `RULES`, at the top of `run.py`.

## The files

| file | what it is |
|---|---|
| `change_the_coin.py` | the small program above: any coin, any payout |
| `run.py` | the test behind the film |
| `results.json` | every result, not rounded |
| `flips_1000.json` | the stored flips: 1,000 players, 300 flips each, H and T |
| `film_numbers.py`, `FILM_NUMBERS.md` | every number of the film, with its place in `results.json` or its page |
| `PRE_RUN.md` | what was expected before each part of the test ran, and what came out, also where the guess was wrong |
| `CHECKSUMS.txt` | the fingerprint of every file here; `shasum -a 256 -c CHECKSUMS.txt` compares them |

Five helpers wrote `PRE_RUN.md`, one after the other. Seven headings with internal names are left out of this copy,
nothing else. They gave the time of each added part, before its first run (28 December 2026): no. 30 to 43 at 03:46,
no. 44 to 54 at 04:00, no. 55 to 68 at 05:34, no. 69 to 83 at 05:42.

## What the test does not show

- **The chance is known.** The coin is 60 %, and everybody is told. In real life you must guess the chance.
- **There is no maximum**, except in the replay of the experiment. The real game stopped paying at 250 dollars.
- **It is not the data of the 61 players.** Why each of them went broke, the paper does not say.
- **The middle player is not every player.** At the best share 4 or 5 in 100 still end below the start after 300 flips.
- **A market is not a coin.** Trades depend on each other, nobody prints their chance. The list of 20 trades is made up.

## Sources

- Victor Haghani and Richard Dewey, "Rational Decision-Making Under Uncertainty: Observed Betting Patterns on a Biased
  Coin", draft of 19 October 2016, https://arxiv.org/abs/1701.01427 . Pages used: 1 to 5.
- J. L. Kelly, Jr., "A New Interpretation of Information Rate", Bell System Technical Journal, July 1956, pp. 917-926,
  https://vtda.org/pubs/BSTJ/vol35-1956/articles/bstj35-4-917.pdf . Pages used: 917 to 919.
- Edward O. Thorp, "The Kelly Criterion in Blackjack Sports Betting, and the Stock Market", chapter 9 of the Handbook of
  Asset and Liability Management, volume 1, 2006, https://gwern.net/doc/statistics/decision/2006-thorp.pdf . Pages used:
  387, 411, 412 and 419.

Licence: MIT, see `LICENSE`.
