# How markets work, in one page 📖

## A market maker, explained with textbooks

Imagine a senior on campus who always buys and sells used CS101 textbooks:

- "I'll **buy** your copy for ₹400." That's the **bid**.
- "I'll **sell** you a copy for ₹450." That's the **ask** (also called the **offer**).
- The gap, ₹50, is the **spread**.

They don't care whether textbook prices go up or down. They earn the spread every time one student sells to them and another buys from them. That's a **market maker**: someone who always quotes both a buy price and a sell price, and earns the spread for being available.

We write a quote as **bid @ ask**, like `400 @ 450`. The **mid price** is the halfway point: `(400 + 450) / 2 = 425`.

## Who trades in real markets?

- **Investors** (mutual funds, pension funds, you buying shares) want to own something for months or years.
- **Traders** bet on short-term price moves.
- **Market makers** stand in the middle, always ready to buy or sell, earning the spread.

Investors and traders care about *where the price goes*. Market makers mostly care about *how much trading happens*.

## A little trading language

- **Hit the bid:** sell to the highest buyer.
- **Lift the offer:** buy from the cheapest seller.
- **Inventory** (or **position**): how much a market maker currently holds. Positive means they own some, negative means they've sold more than they own.
- **PnL:** profit and loss. We count cash, plus whatever the inventory is worth at the mid price.

## Why isn't it free money?

Two things can go wrong. They're the heart of Week 2:

1. **Inventory risk.** Say everyone sells to you and nobody buys. You end up holding a pile of textbooks, and if prices drop, you lose more than the spread earned.
2. **Getting picked off.** Say someone knows a new edition comes out tomorrow (so old copies become worthless) and sells you ten copies at ₹400. They knew something you didn't.

Good market makers manage both. By Week 4, your bot will too. 😉
