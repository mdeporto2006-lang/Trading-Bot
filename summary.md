## Bot breeder, $10,000 account: $10,000 became $9,919 on the never-seen holdout days (-$81 over 11 trades). Did not reach 60% out of sample, and the champion lost money on the holdout. Its in-sample edge did not survive new days.

**Champion G1254-104139** (intraday_mom): follow the first 30 min move (from prev close) if > 0.06 ATR; 0.2 ATR stop, 5.25R target; breakeven at 1.5R, trail 0.5R after 0.5R, time stop 48 bars; ES NQ RTY

| Split | Trades | Win rate (95% range) | Balance from $10,000 | P&L | Worst drawdown |
|---|---|---|---|---|---|
| Train 2026-09-25→2026-10-28 (24 days) | 42 | 83% (69%–92%) | $12,367 | +$2,367 (+23.7R) | -$182 |
| Validate 2026-10-29→2026-11-13 (12 days) | 16 | 75% (51%–90%) | $10,627 | +$627 (+6.3R) | -$210 |
| **Holdout** 2026-11-16→2026-12-04 (13 days) | 11 | 45% (21%–72%) | $9,919 | -$81 (-0.8R) | -$276 |

- Continued from the last run's checkpoint: this run bred generations 1250–1270 on top of the 1250 already bred. The bloodlines trained on days up to 2026-10-28, so validate and holdout only use days after that. More generations always push the train numbers up; only the holdout shows whether the bots actually got better.
- YOUR BAR, 60%+ win rate with 1:3 reward:risk on never-seen days: NOT MET. On the holdout the champion won 45% of 11 trades and lost money. Nothing is loosened to make it pass.
- Account: $10,000 to start, $100 risked a trade (1R = $100), sized in whole contracts. Each split starts again at $10,000. Ending balance: train $12,367 (+$2,367, worst drawdown -$182); validate $10,627 (+$627, worst drawdown -$210); holdout $9,919 (-$81, worst drawdown -$276).
- In-sample (TRAIN, the days it was bred on): 83% win rate over 42 trades, +0.564R per trade.
- VALIDATE (used to pick the champion): 75% over 16 trades, +0.392R per trade.
- HOLDOUT (never seen, the honest number): 45% over 11 trades, -0.074R per trade, profit factor 0.80. With only 11 trades the true win rate could be anywhere from 21% to 72% (95% range).
- Luck test: the same breeder run on scrambled prices (all real patterns destroyed) still bred a 66% in-sample bot (+0.217R over 58 trades), which then did 67% (+0.078R) over 3 trades on its holdout. That is what luck alone can do in-sample, so only the holdout number counts.
- Stress test, holdout with double slippage (2 ticks a fill): 45%, -0.081R per trade, profit factor 0.79, balance $9,911.

### Textbook versions (generation 0, no breeding)

| Family | Train | Validate | Holdout |
|---|---|---|---|
| orb | 38%, -$470, n=76 | 40%, -$2, n=25 | 55%, +$462, n=29 |
| vwap_revert | 0%, -$293, n=4 | 25%, +$164, n=4 | - |
| intraday_mom | 41%, -$404, n=56 | 46%, +$392, n=28 | 27%, -$1,159, n=26 |
| trend_pullback | 24%, -$2,476, n=74 | 22%, -$768, n=27 | 37%, -$65, n=27 |

### Every breeding run (different random seeds)

| Seed | Champion | Train | Validate | Holdout |
|---|---|---|---|---|
| 1 | intraday_mom | 83%, +$2,367, n=42 | 75%, +$627, n=16 | 45%, -$81, n=11 |
| 2 | intraday_mom | 83%, +$2,391, n=42 | 75%, +$583, n=16 | 45%, -$81, n=11 |
| 3 | intraday_mom | 83%, +$2,367, n=42 | 75%, +$627, n=16 | 45%, -$81, n=11 |

### Hall of fame (every run's champion, re-tested on this run's data)

Since crowned = only the days after that champion's own data ended: the honest test of an old champion. Re-tests use this run's rules (a reward:risk minimum raises older champions' targets).

| Champion | Crowned | Holdout when crowned | Since crowned | This run's holdout |
|---|---|---|---|---|
| G31-2879 intraday_mom | 2026-12-02, x1 | 30%, +$34, n=23 | 0%, -$319, n=4 (2 days) | 21%, -$414, n=24 |
| G46-4161 intraday_mom | 2026-12-02, x2 | 78%, +$103, n=9 | 0%, -$76, n=1 (2 days) | 56%, +$55, n=9 |
| G95-4101 trend_pullback | 2026-12-02, x1 | 32%, +$108, n=19 | 0%, -$183, n=3 (2 days) | 22%, -$145, n=18 |
| G129-2680 intraday_mom | 2026-12-02, x1 | 70%, +$189, n=10 | 0%, -$128, n=2 (2 days) | 45%, -$81, n=11 |
| G153-4791 intraday_mom | 2026-12-05, x11 | 45%, -$84, n=11 | no new days yet | 45%, -$81, n=11 |
| G332-20925 intraday_mom | 2026-12-03, x1 | 60%, +$104, n=10 | 0%, -$128, n=2 (2 days) | 45%, -$81, n=11 |
| G350-22603 intraday_mom | 2026-12-03, x1 | 60%, +$107, n=10 | 0%, -$128, n=2 (2 days) | 45%, -$81, n=11 |
| G372-24594 intraday_mom | 2026-12-04, x2 | 45%, -$84, n=11 | no new days yet | 45%, -$81, n=11 |
| G390-26184 intraday_mom | 2026-12-03, x1 | 60%, +$104, n=10 | 0%, -$128, n=2 (2 days) | 45%, -$81, n=11 |
| G414-28374 intraday_mom | 2026-12-03, x1 | 60%, +$107, n=10 | 0%, -$128, n=2 (2 days) | 45%, -$81, n=11 |
| G430-29765 intraday_mom | 2026-12-03, x1 | 60%, +$104, n=10 | 0%, -$63, n=1 (1 days) | 45%, -$81, n=11 |
| G453-31882 intraday_mom | 2026-12-03, x1 | 55%, +$43, n=11 | 0%, -$63, n=1 (1 days) | 45%, -$81, n=11 |
| G473-33684 intraday_mom | 2026-12-03, x1 | 55%, +$43, n=11 | 0%, -$63, n=1 (1 days) | 45%, -$81, n=11 |
| G490-35181 intraday_mom | 2026-12-04, x1 | 55%, +$40, n=11 | 0%, -$63, n=1 (1 days) | 45%, -$81, n=11 |
| G515-37505 intraday_mom | 2026-12-04, x1 | 55%, +$40, n=11 | 0%, -$63, n=1 (1 days) | 45%, -$81, n=11 |
| G530-38779 intraday_mom | 2026-12-04, x1 | 55%, +$43, n=11 | 0%, -$63, n=1 (1 days) | 45%, -$81, n=11 |
| G555-41091 intraday_mom | 2026-12-04, x1 | 55%, +$40, n=11 | 0%, -$63, n=1 (1 days) | 45%, -$81, n=11 |
| G574-42813 intraday_mom | 2026-12-04, x1 | 55%, -$10, n=11 | 0%, -$63, n=1 (1 days) | 50%, -$69, n=12 |
| G593-44488 intraday_mom | 2026-12-04, x1 | 50%, -$18, n=10 | 0%, -$63, n=1 (1 days) | 45%, -$81, n=11 |
| G630-47813 intraday_mom | 2026-12-04, x1 | 50%, -$18, n=10 | 0%, -$63, n=1 (1 days) | 45%, -$81, n=11 |
| G674-51769 intraday_mom | 2026-12-04, x1 | 50%, -$21, n=10 | 0%, -$63, n=1 (1 days) | 45%, -$81, n=11 |
| G691-53347 intraday_mom | 2026-12-04, x1 | 50%, -$18, n=10 | 0%, -$63, n=1 (1 days) | 45%, -$81, n=11 |
| G714-55435 intraday_mom | 2026-12-04, x1 | 50%, -$21, n=10 | 0%, -$63, n=1 (1 days) | 45%, -$81, n=11 |
| G731-56909 intraday_mom | 2026-12-04, x1 | 50%, -$21, n=10 | 0%, -$63, n=1 (1 days) | 45%, -$81, n=11 |
| G751-58772 intraday_mom | 2026-12-04, x1 | 50%, -$21, n=10 | 0%, -$63, n=1 (1 days) | 45%, -$81, n=11 |
| G774-60808 intraday_mom | 2026-12-04, x1 | 50%, -$21, n=10 | no new days yet | 45%, -$81, n=11 |
| G793-62543 intraday_mom | 2026-12-04, x1 | 50%, -$21, n=10 | no new days yet | 45%, -$81, n=11 |
| G833-66190 intraday_mom | 2026-12-04, x1 | 45%, -$84, n=11 | no new days yet | 45%, -$81, n=11 |
| G854-68060 intraday_mom | 2026-12-04, x1 | 45%, -$81, n=11 | no new days yet | 45%, -$81, n=11 |
| G874-69825 intraday_mom | 2026-12-04, x1 | 45%, -$84, n=11 | no new days yet | 45%, -$81, n=11 |
| G917-73747 intraday_mom | 2026-12-05, x1 | 45%, -$84, n=11 | no new days yet | 45%, -$81, n=11 |
| G934-75281 intraday_mom | 2026-12-05, x1 | 45%, -$84, n=11 | no new days yet | 45%, -$81, n=11 |
| G950-76685 intraday_mom | 2026-12-05, x1 | 45%, -$81, n=11 | no new days yet | 45%, -$81, n=11 |
| G971-78629 intraday_mom | 2026-12-05, x1 | 50%, -$73, n=12 | no new days yet | 50%, -$69, n=12 |
| G990-80271 intraday_mom | 2026-12-05, x1 | 45%, -$84, n=11 | no new days yet | 45%, -$81, n=11 |
| G1030-83949 intraday_mom | 2026-12-05, x1 | 45%, -$84, n=11 | no new days yet | 45%, -$81, n=11 |
| G1050-85683 intraday_mom | 2026-12-05, x1 | 45%, -$81, n=11 | no new days yet | 45%, -$81, n=11 |
| G1071-87609 intraday_mom | 2026-12-05, x1 | 45%, -$81, n=11 | no new days yet | 45%, -$81, n=11 |
| G1091-89468 intraday_mom | 2026-12-05, x1 | 45%, -$84, n=11 | no new days yet | 45%, -$81, n=11 |
| G1110-91138 intraday_mom | 2026-12-05, x1 | 45%, -$84, n=11 | no new days yet | 45%, -$81, n=11 |
| G1133-93196 intraday_mom | 2026-12-05, x1 | 45%, -$84, n=11 | no new days yet | 45%, -$81, n=11 |
| G1150-94703 intraday_mom | 2026-12-05, x1 | 45%, -$81, n=11 | no new days yet | 45%, -$81, n=11 |
| G1171-96667 intraday_mom | 2026-12-05, x1 | 45%, -$84, n=11 | no new days yet | 45%, -$81, n=11 |
| G1195-98786 intraday_mom | 2026-12-05, x1 | 45%, -$84, n=11 | no new days yet | 45%, -$81, n=11 |
| G1233-102241 intraday_mom | 2026-12-05, x1 | 45%, -$84, n=11 | no new days yet | 45%, -$81, n=11 |
| G1254-104139 intraday_mom (this run) | 2026-12-05, x1 | 45%, -$81, n=11 | no new days yet | 45%, -$81, n=11 |

Data: yahoo 5-minute bars, ES=F, NQ=F, YM=F, RTY=F, CL=F, GC=F, ZN=F, 6E=F. 1900 bots bred over 20 generations. Costs: 1 tick slippage on stops and market fills, round-trip commission per contract. Sized to risk $100 a trade in whole contracts. A win is a trade with P&L above zero after costs.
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
