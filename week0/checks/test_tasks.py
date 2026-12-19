"""Automatic checks for Week 0. Run with:  pytest week0
You don't need to edit this file.
"""

import numpy as np
from tasks import mid_price, spread, random_walk, simulate_market_maker


# ---------- Task 1 ----------

def test_mid_price():
    assert mid_price(400, 450) == 425, "mid_price(400, 450) should be 425"
    assert mid_price(99.5, 100.5) == 100, "mid_price(99.5, 100.5) should be 100"


def test_spread():
    assert spread(400, 450) == 50, "spread(400, 450) should be 50"
    assert spread(100, 100) == 0, "spread should be 0 when bid equals ask"


# ---------- Task 2 ----------

def test_random_walk_shape_and_start():
    p = random_walk(50, start=100.0, seed=1)
    assert len(p) == 51, "random_walk(n) should return n + 1 prices (the start plus n steps)"
    assert p[0] == 100.0, "The first price should equal `start`"


def test_random_walk_steps():
    p = random_walk(200, start=50.0, step_size=0.5, seed=2)
    steps = np.abs(np.diff(p))
    assert np.allclose(steps, 0.5), "Every step should move exactly step_size, up or down"
    ups = np.sum(np.diff(p) > 0)
    assert 60 < ups < 140, "Ups and downs should be roughly 50/50"


def test_random_walk_seed():
    assert np.array_equal(random_walk(30, seed=7), random_walk(30, seed=7)), \
        "The same seed should give the same walk. Create rng with np.random.default_rng(seed)"
    assert not np.array_equal(random_walk(30, seed=7), random_walk(30, seed=8)), \
        "Different seeds should give different walks"


# ---------- Task 3 ----------

def test_mm_output_shape():
    prices = np.full(20, 100.0)
    pnl, inv = simulate_market_maker(prices, half_spread=1, trade_prob=0.3, seed=0)
    assert len(pnl) == 20 and len(inv) == 20, "pnl and inventory should be as long as prices"


def test_mm_no_trades():
    prices = random_walk(100, seed=3)
    pnl, inv = simulate_market_maker(prices, half_spread=1, trade_prob=0.0, seed=0)
    assert np.all(inv == 0) and np.allclose(pnl, 0), "With trade_prob = 0 nobody trades: PnL and inventory stay 0"


def test_mm_inventory_moves_by_one():
    prices = random_walk(300, seed=4)
    _, inv = simulate_market_maker(prices, half_spread=1, trade_prob=0.3, seed=5)
    assert inv[0] in (-1, 0, 1), "At step 0 you can trade at most 1 unit"
    assert set(np.abs(np.diff(inv))) <= {0, 1}, "Each step, inventory changes by +1, -1 or 0"


def test_mm_flat_price_earns_the_spread():
    prices = np.full(500, 100.0)
    pnl, inv = simulate_market_maker(prices, half_spread=2, trade_prob=0.2, seed=6)
    n_trades = abs(inv[0]) + np.sum(np.abs(np.diff(inv)))
    assert n_trades > 0, "Some trades should happen with trade_prob = 0.2"
    assert np.isclose(pnl[-1], 2 * n_trades), \
        "When the price never moves, every trade earns exactly half_spread. Check your cash and PnL updates"
    assert np.all(np.diff(pnl) >= -1e-9), "With a flat price, PnL should never go down"


def test_mm_seed():
    prices = random_walk(100, seed=9)
    a = simulate_market_maker(prices, 1, 0.3, seed=10)
    b = simulate_market_maker(prices, 1, 0.3, seed=10)
    assert np.array_equal(a[0], b[0]), "The same seed should give the same result"
