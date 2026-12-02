## Bot breeder, $10,000 account: $10,000 became $10,034 on the never-seen holdout days (+$34 over 23 trades). Did not reach 60% out of sample. The champion made money on the holdout (+0.015R per trade) at a 30% win rate.

**Champion G31-2879** (intraday_mom): follow the first 90 min move (from prev close) if > 0.02 ATR; 0.04 ATR stop, 3.75R target; short only, breakeven at 0.5R, trail 1.25R after 0.5R, time stop 3 bars; CL ES NQ RTY

| Split | Trades | Win rate (95% range) | Balance from $10,000 | P&L | Worst drawdown |
|---|---|---|---|---|---|
| Train 2026-09-23→2026-10-26 (24 days) | 40 | 60% (45%–74%) | $14,103 | +$4,103 (+41.0R) | -$293 |
| Validate 2026-10-27→2026-11-11 (12 days) | 12 | 42% (19%–68%) | $10,258 | +$258 (+2.6R) | -$267 |
| **Holdout** 2026-11-12→2026-12-02 (13 days) | 23 | 30% (16%–51%) | $10,034 | +$34 (+0.3R) | -$453 |

- Account: $10,000 to start, $100 risked a trade (1R = $100), sized in whole contracts. Each split starts again at $10,000. Ending balance: train $14,103 (+$4,103, worst drawdown -$293); validate $10,258 (+$258, worst drawdown -$267); holdout $10,034 (+$34, worst drawdown -$453).
- In-sample (TRAIN, the days it was bred on): 60% win rate over 40 trades, +1.026R per trade.
- VALIDATE (used to pick the champion): 42% over 12 trades, +0.215R per trade.
- HOLDOUT (never seen, the honest number): 30% over 23 trades, +0.015R per trade, profit factor 1.05. With only 23 trades the true win rate could be anywhere from 16% to 51% (95% range).
- Luck test: the same breeder run on scrambled prices (all real patterns destroyed) still bred a 85% in-sample bot (+0.143R over 48 trades), which then did 60% (-0.153R) over 10 trades on its holdout. That is what luck alone can do in-sample, so only the holdout number counts.
- Stress test, holdout with double slippage (2 ticks a fill): 30%, -0.018R per trade, profit factor 0.95, balance $9,958.

### Textbook versions (generation 0, no breeding)

| Family | Train | Validate | Holdout |
|---|---|---|---|
| orb | 39%, -$692, n=75 | 39%, -$202, n=28 | 58%, +$659, n=26 |
| vwap_revert | 41%, -$36, n=32 | 65%, +$652, n=17 | 40%, -$233, n=15 |
| intraday_mom | 40%, -$327, n=57 | 52%, +$288, n=29 | 29%, -$885, n=21 |
| trend_pullback | 34%, -$1,746, n=73 | 45%, +$43, n=31 | 39%, -$106, n=23 |

### Every breeding run (different random seeds)

| Seed | Champion | Train | Validate | Holdout |
|---|---|---|---|---|
| 1 | trend_pullback | 70%, +$2,402, n=46 | 31%, -$575, n=13 | 0%, -$446, n=5 |
| 2 | intraday_mom | 60%, +$4,103, n=40 | 42%, +$258, n=12 | 30%, +$34, n=23 |
| 3 | intraday_mom | 94%, +$1,022, n=36 | 60%, -$76, n=10 | 92%, +$366, n=13 |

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
