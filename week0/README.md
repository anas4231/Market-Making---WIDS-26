# Week 0: Setup, Python and markets 🚀

**Goal:** get set up, get comfy with Python, and build your first (very naive) market maker.
**Time:** about 6–8 hours. Go at your own pace.

```
week0/
├── learn/      📖 read these
├── tasks/      ✍️ your work: the only folder you edit
├── optional/   🔭 extra fun, after Learn and Tasks
└── checks/     🤖 automatic checks: run them, but don't change anything here
```

## 1. Set up (about 1 hour)
Follow **[learn/setup.md](learn/setup.md)**, from making a GitHub account to your first push.

## 2. Learn
| What | Time |
|---|---|
| **Python:** [Kaggle Learn Python](https://www.kaggle.com/learn/python), short interactive lessons in your browser. Or, if you prefer videos, [Corey Schafer's Python playlist](https://www.youtube.com/playlist?list=PL-osiE80TeTskrapNbzXhwoFUiLCjGgY7), videos 1–9 | 3–4 h |
| **Python in Hindi:** [Apna College's Python tutorial](https://www.youtube.com/watch?v=q3AuP01daL4), if you'd rather learn in Hindi | same as above |
| **From C++?** Skim our [Python for C++ people](learn/python_for_cpp.md) | 10 min |
| **NumPy:** [Keith Galli's NumPy tutorial](https://www.youtube.com/watch?v=QUT1VHiLmmI) (freeCodeCamp). [NumPy, the absolute basics](https://numpy.org/doc/stable/user/absolute_beginners.html) open as a reference | 1 h |
| **Markets:** our one-page [How markets work](learn/markets.md) | 15 min |
| **From the source:** Larry Harris, *Trading and Exchanges*, Ch 1 (Introduction) and Ch 3 (The Trading Industry) | 1–1.5 h |

Stuck on syntax or anything else? Google it, there's no harm in googling. Every programmer does it daily. 🙂

## 3. Tasks (required)
Everything happens in [`tasks/`](tasks/).

1. **Warm-up:** fill in the nine short functions in [`tasks/warmup.py`](tasks/warmup.py) (four in plain Python, five in NumPy). Check them with `pytest week0 -k warmup`.
2. **Market tasks:** fill in each `# TODO` in [`tasks/tasks.py`](tasks/tasks.py):
   - **Quotes:** `mid_price` and `spread`
   - **Price simulator:** `random_walk`
   - **Your first market maker:** `simulate_market_maker`
3. Check everything: `pytest week0`. Aim for all green ✅ (tip: `pytest week0 -k random_walk` tests just one function).
4. Run `python week0/tasks/plot.py` and answer the two questions in [`tasks/answers.txt`](tasks/answers.txt).

## 4. Optional, only after Learn and Tasks are done
Open [`optional/optional.ipynb`](optional/optional.ipynb) in VS Code: find the best spread, see what a trending market does to you, and add an inventory limit.

## 5. Push
```
git add .
git commit -m "Week 0 done"
git push
```
That's it, see you in Week 1! 🎉
