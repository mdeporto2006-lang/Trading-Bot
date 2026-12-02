## Bot breeder, $10,000 account: $10,000 became $10,108 on the never-seen holdout days (+$108 over 19 trades). Did not reach 60% out of sample. The champion made money on the holdout (+0.057R per trade) at a 32% win rate.

**Champion G95-4101** (trend_pullback): buy pullbacks to VWAP in the 20-day trend; structure stop, 4.0R target; trail 1.75R after 0.5R, time stop 6 bars; CL YM

| Split | Trades | Win rate (95% range) | Balance from $10,000 | P&L | Worst drawdown |
|---|---|---|---|---|---|
| Train 2026-09-23→2026-10-26 (24 days) | 36 | 81% (65%–90%) | $12,217 | +$2,217 (+22.2R) | -$99 |
| Validate 2026-10-27→2026-11-11 (12 days) | 17 | 47% (26%–69%) | $10,546 | +$546 (+5.5R) | -$420 |
| **Holdout** 2026-11-12→2026-12-02 (13 days) | 19 | 32% (15%–54%) | $10,108 | +$108 (+1.1R) | -$444 |

- Continued from the last run's checkpoint: this run bred generations 50–100 on top of the 50 already bred. The bloodlines trained on days up to 2026-10-26, so validate and holdout only use days after that. More generations always push the train numbers up; only the holdout shows whether the bots actually got better.
- Account: $10,000 to start, $100 risked a trade (1R = $100), sized in whole contracts. Each split starts again at $10,000. Ending balance: train $12,217 (+$2,217, worst drawdown -$99); validate $10,546 (+$546, worst drawdown -$420); holdout $10,108 (+$108, worst drawdown -$444).
- In-sample (TRAIN, the days it was bred on): 81% win rate over 36 trades, +0.616R per trade.
- VALIDATE (used to pick the champion): 47% over 17 trades, +0.321R per trade.
- HOLDOUT (never seen, the honest number): 32% over 19 trades, +0.057R per trade, profit factor 1.11. With only 19 trades the true win rate could be anywhere from 15% to 54% (95% range).
- Luck test: the same breeder run on scrambled prices (all real patterns destroyed) still bred a 91% in-sample bot (+0.487R over 33 trades), which then did 73% (+0.133R) over 15 trades on its holdout. That is what luck alone can do in-sample, so only the holdout number counts.
- Stress test, holdout with double slippage (2 ticks a fill): 32%, -0.017R per trade, profit factor 0.97, balance $9,968.

### Textbook versions (generation 0, no breeding)

| Family | Train | Validate | Holdout |
|---|---|---|---|
| orb | 39%, -$691, n=75 | 39%, -$202, n=28 | 56%, +$582, n=27 |
| vwap_revert | 41%, -$33, n=32 | 62%, +$643, n=16 | 41%, -$313, n=17 |
| intraday_mom | 41%, -$405, n=58 | 52%, +$313, n=29 | 27%, -$973, n=22 |
| trend_pullback | 34%, -$1,753, n=73 | 44%, -$28, n=32 | 39%, -$108, n=23 |

### Every breeding run (different random seeds)

| Seed | Champion | Train | Validate | Holdout |
|---|---|---|---|---|
| 1 | orb | 86%, +$743, n=37 | 50%, -$196, n=8 | 100%, +$273, n=8 |
| 2 | trend_pullback | 81%, +$2,217, n=36 | 47%, +$546, n=17 | 32%, +$108, n=19 |
| 3 | intraday_mom | 91%, +$1,182, n=44 | 86%, +$248, n=14 | 78%, +$92, n=9 |

### Hall of fame (every run's champion, re-tested on this run's data)

Since crowned = only the days after that champion's own data ended: the honest test of an old champion.

| Champion | Crowned | Holdout when crowned | Since crowned | This run's holdout |
|---|---|---|---|---|
| G31-2879 intraday_mom | 2026-12-02, x1 | 30%, +$34, n=23 | no new days yet | 30%, +$35, n=23 |
| G46-4161 intraday_mom | 2026-12-02, x2 | 78%, +$103, n=9 | no new days yet | 78%, +$103, n=9 |
| G95-4101 trend_pullback (this run) | 2026-12-02, x1 | 32%, +$108, n=19 | no new days yet | 32%, +$108, n=19 |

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
