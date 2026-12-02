## Bot breeder, $10,000 account: $10,000 became $10,103 on the never-seen holdout days (+$103 over 9 trades). Did not reach 60% out of sample. The champion made money on the holdout (+0.114R per trade) at a 78% win rate.

**Champion G46-4161** (intraday_mom): follow the first 30 min move (from prev close) if > 0.1 ATR; 0.24 ATR stop, 0.5R target; breakeven at 1.5R, trail 0.5R after 0.5R; ES RTY YM

| Split | Trades | Win rate (95% range) | Balance from $10,000 | P&L | Worst drawdown |
|---|---|---|---|---|---|
| Train 2026-09-23→2026-10-26 (24 days) | 47 | 85% (72%–93%) | $10,828 | +$828 (+8.3R) | -$208 |
| Validate 2026-10-27→2026-11-11 (12 days) | 18 | 83% (61%–94%) | $10,291 | +$291 (+2.9R) | -$136 |
| **Holdout** 2026-11-12→2026-12-02 (13 days) | 9 | 78% (45%–94%) | $10,103 | +$103 (+1.0R) | -$130 |

- First run of this bloodline: bred from textbook and random bots. Its final population is saved as a checkpoint, and the next run continues breeding from it.
- Account: $10,000 to start, $100 risked a trade (1R = $100), sized in whole contracts. Each split starts again at $10,000. Ending balance: train $10,828 (+$828, worst drawdown -$208); validate $10,291 (+$291, worst drawdown -$136); holdout $10,103 (+$103, worst drawdown -$130).
- In-sample (TRAIN, the days it was bred on): 85% win rate over 47 trades, +0.176R per trade.
- VALIDATE (used to pick the champion): 83% over 18 trades, +0.161R per trade.
- HOLDOUT (never seen, the honest number): 78% over 9 trades, +0.114R per trade, profit factor 1.59. With only 9 trades the true win rate could be anywhere from 45% to 94% (95% range).
- Luck test: the same breeder run on scrambled prices (all real patterns destroyed) still bred a 67% in-sample bot (+0.450R over 39 trades), which then did 44% (+0.105R) over 16 trades on its holdout. That is what luck alone can do in-sample, so only the holdout number counts.
- Stress test, holdout with double slippage (2 ticks a fill): 78%, +0.113R per trade, profit factor 1.58, balance $10,102.

### Textbook versions (generation 0, no breeding)

| Family | Train | Validate | Holdout |
|---|---|---|---|
| orb | 39%, -$691, n=75 | 39%, -$202, n=28 | 58%, +$659, n=26 |
| vwap_revert | 41%, -$33, n=32 | 62%, +$643, n=16 | 38%, -$328, n=16 |
| intraday_mom | 41%, -$405, n=58 | 52%, +$313, n=29 | 29%, -$885, n=21 |
| trend_pullback | 34%, -$1,753, n=73 | 44%, -$28, n=32 | 39%, -$108, n=23 |

### Every breeding run (different random seeds)

| Seed | Champion | Train | Validate | Holdout |
|---|---|---|---|---|
| 1 | orb | 85%, +$781, n=41 | 44%, -$189, n=9 | 100%, +$260, n=8 |
| 2 | trend_pullback | 56%, +$2,283, n=50 | 41%, +$377, n=29 | 43%, +$580, n=54 |
| 3 | intraday_mom | 85%, +$828, n=47 | 83%, +$291, n=18 | 78%, +$103, n=9 |

### Hall of fame (every run's champion, re-tested on this run's data)

Since crowned = only the days after that champion's own data ended: the honest test of an old champion.

| Champion | Crowned | Holdout when crowned | Since crowned | This run's holdout |
|---|---|---|---|---|
| G31-2879 intraday_mom | 2026-12-02, x1 | 30%, +$34, n=23 | no new days yet | 30%, +$35, n=23 |
| G46-4161 intraday_mom (this run) | 2026-12-02, x2 | 78%, +$103, n=9 | no new days yet | 78%, +$103, n=9 |

Data: yahoo 5-minute bars, ES=F, NQ=F, YM=F, RTY=F, CL=F, GC=F, ZN=F, 6E=F. 4600 bots bred over 50 generations. Costs: 1 tick slippage on stops and market fills, round-trip commission per contract. Sized to risk $100 a trade in whole contracts. A win is a trade with P&L above zero after costs.
- Account: every bot starts with $10,000 and risks $100 a trade (1R = $100). Each trade buys as many whole contracts as fit so that a stop-out, including commission and one tick of slippage, costs at most $100 (max 20 contracts). Setups where even one contract risks more are skipped, so some bots trade less here than in the first lab.
- No compounding: the risk stays the same dollar amount however the balance moves. Every split (train, validate, holdout) starts again from $10,000, so the holdout balance is the honest one.
- Several instruments can be in a trade at once, each risking the full amount: on a bad day the account can lose a few times $100. Margin is not modelled; 20 micro contracts need a broker with low day-trade margins.
- A stop that the price gaps through fills at the open, so a single loss can be bigger than the risk amount.
- Free data is short: Yahoo keeps 5-minute bars for ~60 days (about 40 sessions) and 1-minute bars for ~30 days. That is a few weeks of one market regime; a bot bred on it can be luck.
- Continuous front-month prices: contract roll days can show a jump.
- Fills are simulated on bars: stop first if a bar hits both, targets need a trade through by one tick, 1 tick slippage on stops and market orders. Real fills can be worse in fast markets.
- Alpaca does not trade futures. Trading these bots live needs a futures broker (e.g. Interactive Brokers, Tradovate, NinjaTrader), and they should be paper traded first.
- Strategy families are public, documented types (opening range breakout, VWAP reversion, intraday momentum, trend following). They are not any bank's proprietary strategies, which aren't public.
