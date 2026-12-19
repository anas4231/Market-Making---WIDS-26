"""Automatic checks for the Week 0 warm-up. Run with:  pytest week0 -k warmup
You don't need to edit this file.
"""

import numpy as np
from warmup import (total_cost, count_sides, best_quotes, clean_prices,
                    returns, moving_average, big_moves, normalize, max_drawdown)


# ---------- Part A: plain Python ----------

def test_warmup_total_cost():
    assert total_cost([(100, 2), (101.5, 4)]) == 606.0, \
        "total_cost([(100, 2), (101.5, 4)]) should be 100*2 + 101.5*4 = 606.0"
    assert total_cost([]) == 0, "total_cost([]) should be 0 when there are no trades"


def test_warmup_count_sides():
    orders = [{"side": "buy", "qty": 5}, {"side": "sell", "qty": 2}, {"side": "buy", "qty": 1}]
    assert count_sides(orders) == {"buy": 6, "sell": 2}, \
        "Add up qty for each side: buy 5 + 1 = 6, sell 2"
    assert count_sides([]) == {"buy": 0, "sell": 0}, \
        "With no orders, still return both keys: {'buy': 0, 'sell': 0}"
    assert count_sides([{"side": "sell", "qty": 3}]) == {"buy": 0, "sell": 3}, \
        "A side with no orders should still appear, with 0"


def test_warmup_best_quotes():
    assert best_quotes([99, 100, 98], [102, 101, 103]) == (100, 101), \
        "Best bid is the HIGHEST bid, best ask is the LOWEST ask"
    assert best_quotes([], [101]) == (None, 101), "An empty bids list should give None for the bid"
    assert best_quotes([99], []) == (99, None), "An empty asks list should give None for the ask"


def test_warmup_clean_prices():
    assert clean_prices(["101.5", "", "N/A", "99"]) == [101.5, 99.0], \
        "Skip strings that aren't numbers, and turn the rest into floats"
    assert clean_prices(["abc", "x"]) == [], "If nothing is a number, return an empty list"
    assert clean_prices(["3", "1", "2"]) == [3.0, 1.0, 2.0], "Keep the original order (don't sort)"


# ---------- Part B: NumPy ----------

def test_warmup_returns():
    r = returns(np.array([100.0, 110.0, 99.0]))
    assert len(r) == 2, "For n prices, returns should have n - 1 values"
    assert np.allclose(r, [0.1, -0.1]), \
        "Each value is (new - old) / old. 100 -> 110 is 0.1, 110 -> 99 is -0.1"


def test_warmup_moving_average():
    m = moving_average(np.array([1.0, 2.0, 3.0, 4.0, 5.0]), 3)
    assert len(m) == 3, "For n prices and window w, the answer should have n - w + 1 values"
    assert np.allclose(m, [2.0, 3.0, 4.0]), "Average of [1,2,3] is 2, of [2,3,4] is 3, of [3,4,5] is 4"
    assert np.allclose(moving_average(np.array([4.0, 8.0]), 1), [4.0, 8.0]), \
        "A window of 1 should give back the prices unchanged"


def test_warmup_big_moves():
    idx = big_moves(np.array([100.0, 101.0, 105.0, 104.0, 98.0]), 2)
    assert list(idx) == [2, 4], \
        "Jumps are +1, +4, -1, -6, so indexes 2 and 4 move by more than 2. Check your off-by-one!"
    assert list(big_moves(np.array([1.0, 2.0, 3.0]), 5)) == [], "No big jumps should give an empty result"


def test_warmup_normalize():
    z = normalize(np.array([1.0, 2.0, 3.0, 10.0]))
    assert np.isclose(z.mean(), 0), "After normalize, the mean should be 0"
    assert np.isclose(z.std(), 1), "After normalize, the standard deviation (np.std) should be 1"


def test_warmup_max_drawdown():
    assert np.isclose(max_drawdown(np.array([0.0, 5.0, 2.0, 8.0, 3.0, 6.0])), 5), \
        "Biggest fall from a peak is 8 -> 3, so 5"
    assert np.isclose(max_drawdown(np.array([1.0, 2.0, 3.0])), 0), "A PnL that never falls has drawdown 0"
    assert max_drawdown(np.array([5.0, 1.0])) > 0, "Return the drawdown as a positive number"
