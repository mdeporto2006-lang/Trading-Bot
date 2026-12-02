## Bot breeder, $10,000 account: $10,000 became $10,203 on the never-seen holdout days (+$203 over 11 trades). Did not reach 60% out of sample. The champion made money on the holdout (+0.184R per trade) at a 73% win rate.

**Champion G136-3328** (intraday_mom): follow the first 30 min move (from prev close) if > 0.04 ATR; 0.2 ATR stop, 6.0R target; trail 0.5R after 0.5R; ES RTY

| Split | Trades | Win rate (95% range) | Balance from $10,000 | P&L | Worst drawdown |
|---|---|---|---|---|---|
| Train 2026-09-23→2026-10-26 (24 days) | 43 | 86% (73%–93%) | $12,356 | +$2,356 (+23.6R) | -$182 |
| Validate 2026-10-27→2026-11-11 (12 days) | 18 | 72% (49%–88%) | $10,876 | +$876 (+8.8R) | -$210 |
| **Holdout** 2026-11-12→2026-12-02 (13 days) | 11 | 73% (43%–90%) | $10,203 | +$203 (+2.0R) | -$94 |

- Continued from the last run's checkpoint: this run bred generations 100–150 on top of the 100 already bred. The bloodlines trained on days up to 2026-10-26, so validate and holdout only use days after that. More generations always push the train numbers up; only the holdout shows whether the bots actually got better.
- YOUR BAR, 60%+ win rate with 1:3 reward:risk on never-seen days: NOT MET. On the holdout the champion won 73% of 11 trades. Nothing is loosened to make it pass.
- Account: $10,000 to start, $100 risked a trade (1R = $100), sized in whole contracts. Each split starts again at $10,000. Ending balance: train $12,356 (+$2,356, worst drawdown -$182); validate $10,876 (+$876, worst drawdown -$210); holdout $10,203 (+$203, worst drawdown -$94).
- In-sample (TRAIN, the days it was bred on): 86% win rate over 43 trades, +0.548R per trade.
- VALIDATE (used to pick the champion): 72% over 18 trades, +0.486R per trade.
- HOLDOUT (never seen, the honest number): 73% over 11 trades, +0.184R per trade, profit factor 1.91. With only 11 trades the true win rate could be anywhere from 43% to 90% (95% range).
- Luck test: the same breeder run on scrambled prices (all real patterns destroyed) still bred a 78% in-sample bot (+0.271R over 46 trades), which then did 61% (+0.006R) over 18 trades on its holdout. That is what luck alone can do in-sample, so only the holdout number counts.
- Stress test, holdout with double slippage (2 ticks a fill): 73%, +0.176R per trade, profit factor 1.86, balance $10,194.

### Textbook versions (generation 0, no breeding)

| Family | Train | Validate | Holdout |
|---|---|---|---|
| orb | 37%, -$496, n=75 | 36%, -$344, n=28 | 57%, +$721, n=28 |
| vwap_revert | 17%, -$271, n=6 | 25%, +$164, n=4 | - |
| intraday_mom | 41%, -$523, n=58 | 52%, +$733, n=29 | 27%, -$898, n=22 |
| trend_pullback | 26%, -$1,975, n=73 | 25%, -$874, n=32 | 39%, -$0, n=23 |

### Every breeding run (different random seeds)

| Seed | Champion | Train | Validate | Holdout |
|---|---|---|---|---|
| 1 | orb | 78%, +$907, n=37 | 38%, -$259, n=8 | 90%, +$473, n=10 |
| 2 | trend_pullback | 81%, +$2,217, n=36 | 47%, +$546, n=17 | 32%, +$108, n=19 |
| 3 | intraday_mom | 86%, +$2,356, n=43 | 72%, +$876, n=18 | 73%, +$203, n=11 |

### Hall of fame (every run's champion, re-tested on this run's data)

Since crowned = only the days after that champion's own data ended: the honest test of an old champion. Re-tests use this run's rules (a reward:risk minimum raises older champions' targets).

| Champion | Crowned | Holdout when crowned | Since crowned | This run's holdout |
|---|---|---|---|---|
| G31-2879 intraday_mom | 2026-12-02, x1 | 30%, +$34, n=23 | no new days yet | 30%, +$35, n=23 |
| G46-4161 intraday_mom | 2026-12-02, x2 | 78%, +$103, n=9 | no new days yet | 67%, +$125, n=9 |
| G95-4101 trend_pullback | 2026-12-02, x1 | 32%, +$108, n=19 | no new days yet | 32%, +$108, n=19 |
| G136-3328 intraday_mom (this run) | 2026-12-02, x1 | 73%, +$203, n=11 | no new days yet | 73%, +$203, n=11 |

Data: yahoo 5-minute bars, ES=F, NQ=F, YM=F, RTY=F, CL=F, GC=F, ZN=F, 6E=F. 4600 bots bred over 50 generations. Costs: 1 tick slippage on stops and market fills, round-trip commission per contract. Sized to risk $100 a trade in whole contracts. A win is a trade with P&L above zero after costs.
- Reward-to-risk rule 1:3: every trade aims for at least 3× what it risks (risk $100, aim for $300+). Targets below that are raised; a VWAP target that is too close means no trade. Breakeven, trailing and time stops can still close a trade early. With a 1:3 target a bot breaks even at about a 25% win rate, so win rates are lower than in tiny-target bots; profit per trade is what matters.
- Account: every bot starts with $10,000 and risks $100 a trade (1R = $100). Each trade buys as many whole contracts as fit so that a stop-out, including commission and one tick of slippage, costs at most $100 (max 20 contracts). Setups where even one contract risks more are skipped, so some bots trade less here than in the first lab.
- No compounding: the risk stays the same dollar amount however the balance moves. Every split (train, validate, holdout) starts again from $10,000, so the holdout balance is the honest one.
- Several instruments can be in a trade at once, each risking the full amount: on a bad day the account can lose a few times $100. Margin is not modelled; 20 micro contracts need a broker with low day-trade margins.
- A stop that the price gaps through fills at the open, so a single loss can be bigger than the risk amount.
- Free data is short: Yahoo keeps 5-minute bars for ~60 days (about 40 sessions) and 1-minute bars for ~30 days. That is a few weeks of one market regime; a bot bred on it can be luck.
- Continuous front-month prices: contract roll days can show a jump.
- Fills are simulated on bars: stop first if a bar hits both, targets need a trade through by one tick, 1 tick slippage on stops and market orders. Real fills can be worse in fast markets.
- Alpaca does not trade futures. Trading these bots live needs a futures broker (e.g. Interactive Brokers, Tradovate, NinjaTrader), and they should be paper traded first.
- Strategy families are public, documented types (opening range breakout, VWAP reversion, intraday momentum, trend following). They are not any bank's proprietary strategies, which aren't public.
