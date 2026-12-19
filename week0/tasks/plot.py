"""See your market maker in action. Run with:  python week0/tasks/plot.py
It saves week0/tasks/week0_plot.png. Only works once Tasks 2 and 3 pass.
"""

import os
import matplotlib.pyplot as plt
from tasks import random_walk, simulate_market_maker

prices = random_walk(1000, start=100, step_size=1.0, seed=42)
pnl, inventory = simulate_market_maker(prices, half_spread=0.5, trade_prob=0.3, seed=42)

fig, axes = plt.subplots(3, 1, figsize=(9, 8), sharex=True)
axes[0].plot(prices); axes[0].set_ylabel("Price")
axes[1].plot(pnl, color="green"); axes[1].set_ylabel("PnL")
axes[2].plot(inventory, color="orange"); axes[2].set_ylabel("Inventory")
axes[2].set_xlabel("Step")
fig.suptitle("Your first market maker")
fig.tight_layout()

out = os.path.join(os.path.dirname(__file__), "week0_plot.png")
fig.savefig(out)
print(f"Saved {out}")
plt.show()
