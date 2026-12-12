## Bot breeder, $10,000 account: $10,000 became $9,948 on the never-seen holdout days (-$52 over 14 trades). Did not reach 60% out of sample, and the champion lost money on the holdout. Its in-sample edge did not survive new days.

**Champion G3695-324281** (intraday_mom): follow the first 30 min move (from prev close) if > 0.0 ATR; 0.2 ATR stop, 6.0R target; against 5d trend, breakeven at 0.75R, trail 0.25R after 0.5R; CL ES RTY

| Split | Trades | Win rate (95% range) | Balance from $10,000 | P&L | Worst drawdown |
|---|---|---|---|---|---|
| Train 2026-10-02→2026-11-04 (24 days) | 35 | 83% (67%–92%) | $11,735 | +$1,735 (+17.3R) | -$193 |
| Validate 2026-11-05→2026-11-20 (12 days) | 13 | 62% (36%–82%) | $9,829 | -$171 (-1.7R) | -$386 |
| **Holdout** 2026-11-23→2026-12-11 (13 days) | 14 | 57% (33%–79%) | $9,948 | -$52 (-0.5R) | -$176 |

- Continued from the last run's checkpoint: this run bred generations 3690–3710 on top of the 3690 already bred. The bloodlines trained on days up to 2026-11-04, so validate and holdout only use days after that. More generations always push the train numbers up; only the holdout shows whether the bots actually got better.
- YOUR BAR, 60%+ win rate with 1:3 reward:risk on never-seen days: NOT MET. On the holdout the champion won 57% of 14 trades and lost money. Nothing is loosened to make it pass.
- Account: $10,000 to start, $100 risked a trade (1R = $100), sized in whole contracts. Each split starts again at $10,000. Ending balance: train $11,735 (+$1,735, worst drawdown -$193); validate $9,829 (-$171, worst drawdown -$386); holdout $9,948 (-$52, worst drawdown -$176).
- In-sample (TRAIN, the days it was bred on): 83% win rate over 35 trades, +0.496R per trade.
- VALIDATE (used to pick the champion): 62% over 13 trades, -0.132R per trade.
- HOLDOUT (never seen, the honest number): 57% over 14 trades, -0.037R per trade, profit factor 0.88. With only 14 trades the true win rate could be anywhere from 33% to 79% (95% range).
- Luck test: the same breeder run on scrambled prices (all real patterns destroyed) still bred a 67% in-sample bot (+0.229R over 51 trades), which then did 29% (-0.234R) over 24 trades on its holdout. That is what luck alone can do in-sample, so only the holdout number counts.
- Stress test, holdout with double slippage (2 ticks a fill): 57%, -0.050R per trade, profit factor 0.84, balance $9,930.

### Textbook versions (generation 0, no breeding)

| Family | Train | Validate | Holdout |
|---|---|---|---|
| orb | 41%, -$142, n=70 | 50%, +$458, n=26 | 45%, -$3, n=29 |
| vwap_revert | 17%, +$58, n=6 | - | - |
| intraday_mom | 41%, -$111, n=59 | 52%, +$174, n=21 | 28%, -$1,011, n=32 |
| trend_pullback | 26%, -$2,124, n=69 | 43%, +$48, n=21 | 30%, -$111, n=27 |

### Every breeding run (different random seeds)

| Seed | Champion | Train | Validate | Holdout |
|---|---|---|---|---|
| 1 | intraday_mom | 83%, +$1,735, n=35 | 62%, -$171, n=13 | 57%, -$52, n=14 |
| 2 | intraday_mom | 83%, +$1,735, n=35 | 62%, -$171, n=13 | 57%, -$52, n=14 |
| 3 | intraday_mom | 83%, +$1,735, n=35 | 62%, -$171, n=13 | 57%, -$52, n=14 |

### Hall of fame (every run's champion, re-tested on this run's data)

Since crowned = only the days after that champion's own data ended: the honest test of an old champion. Re-tests use this run's rules (a reward:risk minimum raises older champions' targets).

| Champion | Crowned | Holdout when crowned | Since crowned | This run's holdout |
|---|---|---|---|---|
| G31-2879 intraday_mom | 2026-12-02, x1 | 30%, +$34, n=23 | 17%, -$599, n=12 (7 days) | 20%, -$863, n=20 |
| G46-4161 intraday_mom | 2026-12-02, x2 | 78%, +$103, n=9 | 40%, -$102, n=5 (7 days) | 50%, -$195, n=10 |
| G95-4101 trend_pullback | 2026-12-02, x1 | 32%, +$108, n=19 | 50%, -$3, n=12 (7 days) | 37%, -$272, n=19 |
| G129-2680 intraday_mom | 2026-12-02, x1 | 70%, +$189, n=10 | 29%, -$182, n=7 (7 days) | 36%, -$258, n=11 |
| G153-4791 intraday_mom | 2026-12-05, x11 | 45%, -$84, n=11 | 40%, -$55, n=5 (5 days) | 36%, -$258, n=11 |
| G332-20925 intraday_mom | 2026-12-03, x1 | 60%, +$104, n=10 | 29%, -$169, n=7 (7 days) | 36%, -$245, n=11 |
| G350-22603 intraday_mom | 2026-12-06, x2 | 40%, -$92, n=10 | 40%, -$41, n=5 (5 days) | 36%, -$245, n=11 |
| G372-24594 intraday_mom | 2026-12-06, x3 | 40%, -$95, n=10 | 40%, -$41, n=5 (5 days) | 36%, -$245, n=11 |
| G390-26184 intraday_mom | 2026-12-03, x1 | 60%, +$104, n=10 | 29%, -$169, n=7 (7 days) | 36%, -$245, n=11 |
| G414-28374 intraday_mom | 2026-12-03, x1 | 60%, +$107, n=10 | 29%, -$169, n=7 (7 days) | 36%, -$245, n=11 |
| G430-29765 intraday_mom | 2026-12-03, x1 | 60%, +$104, n=10 | 33%, -$104, n=6 (6 days) | 36%, -$245, n=11 |
| G453-31882 intraday_mom | 2026-12-07, x3 | 40%, -$95, n=10 | 40%, -$41, n=5 (5 days) | 36%, -$245, n=11 |
| G473-33684 intraday_mom | 2026-12-06, x2 | 40%, -$92, n=10 | 40%, -$41, n=5 (5 days) | 36%, -$245, n=11 |
| G490-35181 intraday_mom | 2026-12-04, x1 | 55%, +$40, n=11 | 33%, -$104, n=6 (6 days) | 36%, -$245, n=11 |
| G515-37505 intraday_mom | 2026-12-06, x2 | 45%, -$84, n=11 | 40%, -$41, n=5 (5 days) | 36%, -$245, n=11 |
| G530-38779 intraday_mom | 2026-12-04, x1 | 55%, +$43, n=11 | 33%, -$104, n=6 (6 days) | 36%, -$245, n=11 |
| G555-41091 intraday_mom | 2026-12-04, x1 | 55%, +$40, n=11 | 33%, -$104, n=6 (6 days) | 36%, -$245, n=11 |
| G574-42813 intraday_mom | 2026-12-04, x1 | 55%, -$10, n=11 | 33%, -$104, n=6 (6 days) | 42%, -$233, n=12 |
| G593-44488 intraday_mom | 2026-12-04, x1 | 50%, -$18, n=10 | 33%, -$104, n=6 (6 days) | 36%, -$245, n=11 |
| G630-47813 intraday_mom | 2026-12-06, x2 | 40%, -$95, n=10 | 40%, -$41, n=5 (5 days) | 36%, -$245, n=11 |
| G674-51769 intraday_mom | 2026-12-06, x2 | 45%, -$84, n=11 | 40%, -$41, n=5 (5 days) | 36%, -$245, n=11 |
| G691-53347 intraday_mom | 2026-12-04, x1 | 50%, -$18, n=10 | 33%, -$104, n=6 (6 days) | 36%, -$245, n=11 |
| G714-55435 intraday_mom | 2026-12-04, x1 | 50%, -$21, n=10 | 33%, -$104, n=6 (6 days) | 36%, -$245, n=11 |
| G731-56909 intraday_mom | 2026-12-04, x1 | 50%, -$21, n=10 | 33%, -$104, n=6 (6 days) | 36%, -$245, n=11 |
| G751-58772 intraday_mom | 2026-12-04, x1 | 50%, -$21, n=10 | 33%, -$104, n=6 (6 days) | 36%, -$245, n=11 |
| G774-60808 intraday_mom | 2026-12-04, x1 | 50%, -$21, n=10 | 40%, -$41, n=5 (5 days) | 36%, -$245, n=11 |
| G793-62543 intraday_mom | 2026-12-04, x1 | 50%, -$21, n=10 | 40%, -$41, n=5 (5 days) | 36%, -$245, n=11 |
| G833-66190 intraday_mom | 2026-12-04, x1 | 45%, -$84, n=11 | 40%, -$41, n=5 (5 days) | 36%, -$245, n=11 |
| G854-68060 intraday_mom | 2026-12-04, x1 | 45%, -$81, n=11 | 40%, -$41, n=5 (5 days) | 36%, -$245, n=11 |
| G874-69825 intraday_mom | 2026-12-04, x1 | 45%, -$84, n=11 | 40%, -$41, n=5 (5 days) | 36%, -$245, n=11 |
| G917-73747 intraday_mom | 2026-12-05, x1 | 45%, -$84, n=11 | 40%, -$41, n=5 (5 days) | 36%, -$245, n=11 |
| G934-75281 intraday_mom | 2026-12-05, x1 | 45%, -$84, n=11 | 40%, -$41, n=5 (5 days) | 36%, -$245, n=11 |
| G950-76685 intraday_mom | 2026-12-05, x1 | 45%, -$81, n=11 | 40%, -$41, n=5 (5 days) | 36%, -$245, n=11 |
| G971-78629 intraday_mom | 2026-12-05, x1 | 50%, -$73, n=12 | 40%, -$41, n=5 (5 days) | 42%, -$233, n=12 |
| G990-80271 intraday_mom | 2026-12-05, x1 | 45%, -$84, n=11 | 40%, -$41, n=5 (5 days) | 36%, -$245, n=11 |
| G1030-83949 intraday_mom | 2026-12-05, x1 | 45%, -$84, n=11 | 40%, -$41, n=5 (5 days) | 36%, -$245, n=11 |
| G1050-85683 intraday_mom | 2026-12-05, x1 | 45%, -$81, n=11 | 40%, -$41, n=5 (5 days) | 36%, -$245, n=11 |
| G1071-87609 intraday_mom | 2026-12-05, x1 | 45%, -$81, n=11 | 40%, -$41, n=5 (5 days) | 36%, -$245, n=11 |
| G1091-89468 intraday_mom | 2026-12-07, x3 | 40%, -$95, n=10 | 40%, -$41, n=5 (5 days) | 36%, -$245, n=11 |
| G1110-91138 intraday_mom | 2026-12-05, x1 | 45%, -$84, n=11 | 40%, -$41, n=5 (5 days) | 36%, -$245, n=11 |
| G1133-93196 intraday_mom | 2026-12-05, x1 | 45%, -$84, n=11 | 40%, -$41, n=5 (5 days) | 36%, -$245, n=11 |
| G1150-94703 intraday_mom | 2026-12-05, x1 | 45%, -$81, n=11 | 40%, -$41, n=5 (5 days) | 36%, -$245, n=11 |
| G1171-96667 intraday_mom | 2026-12-05, x1 | 45%, -$84, n=11 | 40%, -$41, n=5 (5 days) | 36%, -$245, n=11 |
| G1195-98786 intraday_mom | 2026-12-05, x1 | 45%, -$84, n=11 | 40%, -$41, n=5 (5 days) | 36%, -$245, n=11 |
| G1233-102241 intraday_mom | 2026-12-05, x1 | 45%, -$84, n=11 | 40%, -$41, n=5 (5 days) | 36%, -$245, n=11 |
| G1254-104139 intraday_mom | 2026-12-05, x1 | 45%, -$81, n=11 | 40%, -$41, n=5 (5 days) | 36%, -$245, n=11 |
| G1271-105683 intraday_mom | 2026-12-05, x1 | 45%, -$84, n=11 | 40%, -$41, n=5 (5 days) | 36%, -$245, n=11 |
| G1295-107784 intraday_mom | 2026-12-05, x1 | 45%, -$84, n=11 | 40%, -$41, n=5 (5 days) | 36%, -$245, n=11 |
| G1310-109207 intraday_mom | 2026-12-05, x1 | 45%, -$84, n=11 | 40%, -$41, n=5 (5 days) | 36%, -$245, n=11 |
| G1333-111289 intraday_mom | 2026-12-05, x1 | 45%, -$84, n=11 | 40%, -$41, n=5 (5 days) | 36%, -$245, n=11 |
| G1375-115061 intraday_mom | 2026-12-05, x1 | 45%, -$84, n=11 | 40%, -$41, n=5 (5 days) | 36%, -$245, n=11 |
| G1390-116356 intraday_mom | 2026-12-06, x1 | 45%, -$84, n=11 | 40%, -$41, n=5 (5 days) | 36%, -$245, n=11 |
| G1454-122137 intraday_mom | 2026-12-06, x1 | 45%, -$84, n=11 | 40%, -$41, n=5 (5 days) | 36%, -$245, n=11 |
| G1494-125784 intraday_mom | 2026-12-06, x1 | 40%, -$95, n=10 | 40%, -$41, n=5 (5 days) | 36%, -$245, n=11 |
| G1510-127180 intraday_mom | 2026-12-06, x1 | 40%, -$92, n=10 | 40%, -$41, n=5 (5 days) | 36%, -$245, n=11 |
| G1550-130851 intraday_mom | 2026-12-06, x1 | 40%, -$95, n=10 | 40%, -$41, n=5 (5 days) | 36%, -$245, n=11 |
| G1570-132643 intraday_mom | 2026-12-06, x1 | 40%, -$95, n=10 | 40%, -$41, n=5 (5 days) | 36%, -$245, n=11 |
| G1591-134481 intraday_mom | 2026-12-06, x1 | 40%, -$95, n=10 | 40%, -$41, n=5 (5 days) | 36%, -$245, n=11 |
| G1610-136269 intraday_mom | 2026-12-06, x1 | 40%, -$92, n=10 | 40%, -$41, n=5 (5 days) | 36%, -$245, n=11 |
| G1633-138353 intraday_mom | 2026-12-06, x1 | 40%, -$95, n=10 | 40%, -$41, n=5 (5 days) | 36%, -$245, n=11 |
| G1651-139906 intraday_mom | 2026-12-06, x1 | 40%, -$95, n=10 | 40%, -$41, n=5 (5 days) | 36%, -$245, n=11 |
| G1671-141712 intraday_mom | 2026-12-06, x1 | 40%, -$95, n=10 | 40%, -$41, n=5 (5 days) | 36%, -$245, n=11 |
| G1733-147342 intraday_mom | 2026-12-06, x1 | 40%, -$92, n=10 | 40%, -$41, n=5 (5 days) | 36%, -$245, n=11 |
| G1753-149140 intraday_mom | 2026-12-06, x1 | 40%, -$92, n=10 | 40%, -$41, n=5 (5 days) | 36%, -$245, n=11 |
| G1770-150666 intraday_mom | 2026-12-06, x1 | 42%, -$150, n=12 | 40%, -$41, n=5 (5 days) | 38%, -$298, n=13 |
| G1793-152770 intraday_mom | 2026-12-06, x1 | 42%, -$150, n=12 | 40%, -$41, n=5 (5 days) | 38%, -$298, n=13 |
| G1830-156060 intraday_mom | 2026-12-06, x1 | 40%, -$95, n=10 | 40%, -$41, n=5 (5 days) | 36%, -$245, n=11 |
| G1854-158213 intraday_mom | 2026-12-07, x1 | 40%, -$92, n=10 | 40%, -$41, n=5 (5 days) | 36%, -$245, n=11 |
| G1870-159660 intraday_mom | 2026-12-07, x1 | 40%, -$95, n=10 | 40%, -$41, n=5 (5 days) | 36%, -$245, n=11 |
| G1890-161454 intraday_mom | 2026-12-07, x1 | 40%, -$95, n=10 | 40%, -$41, n=5 (5 days) | 36%, -$245, n=11 |
| G1934-165422 intraday_mom | 2026-12-07, x1 | 40%, -$95, n=10 | 40%, -$41, n=5 (5 days) | 36%, -$245, n=11 |
| G1953-167216 intraday_mom | 2026-12-07, x1 | 40%, -$92, n=10 | 40%, -$41, n=5 (5 days) | 36%, -$245, n=11 |
| G1973-168942 intraday_mom | 2026-12-07, x1 | 42%, -$150, n=12 | 40%, -$41, n=5 (5 days) | 38%, -$298, n=13 |
| G2014-172685 intraday_mom | 2026-12-07, x1 | 40%, -$92, n=10 | 40%, -$41, n=5 (5 days) | 36%, -$245, n=11 |
| G2032-174329 intraday_mom | 2026-12-07, x1 | 40%, -$95, n=10 | 40%, -$41, n=5 (5 days) | 36%, -$245, n=11 |
| G2050-175915 intraday_mom | 2026-12-07, x1 | 40%, -$95, n=10 | 40%, -$41, n=5 (5 days) | 36%, -$245, n=11 |
| G2073-177967 intraday_mom | 2026-12-07, x1 | 42%, -$150, n=12 | 40%, -$41, n=5 (5 days) | 38%, -$298, n=13 |
| G2094-179892 intraday_mom | 2026-12-07, x1 | 40%, -$95, n=10 | 40%, -$41, n=5 (5 days) | 36%, -$245, n=11 |
| G2128-182937 intraday_mom | 2026-12-07, x1 | 40%, -$194, n=5 | 50%, +$3, n=6 (5 days) | 45%, -$189, n=11 |
| G2142-184246 intraday_mom | 2026-12-07, x1 | 29%, -$292, n=7 | 40%, -$33, n=5 (4 days) | 42%, -$198, n=12 |
| G2157-185539 intraday_mom | 2026-12-08, x9 | 38%, -$238, n=8 | 40%, -$33, n=5 (4 days) | 42%, -$198, n=12 |
| G2333-201451 intraday_mom | 2026-12-08, x1 | 38%, -$238, n=8 | 40%, -$47, n=5 (4 days) | 42%, -$211, n=12 |
| G2341-202210 intraday_mom | 2026-12-08, x1 | 64%, +$121, n=14 | 40%, -$8, n=5 (4 days) | 59%, +$110, n=17 |
| G2389-206523 intraday_mom | 2026-12-09, x18 | 75%, +$282, n=12 | 50%, +$45, n=4 (3 days) | 67%, +$249, n=15 |
| G2732-237480 intraday_mom | 2026-12-12, x46 | 69%, +$254, n=13 | no new days yet | 69%, +$254, n=13 |
| G3644-319662 intraday_mom | 2026-12-12, x2 | 57%, -$52, n=14 | no new days yet | 57%, -$52, n=14 |
| G3695-324281 intraday_mom (this run) | 2026-12-12, x1 | 57%, -$52, n=14 | no new days yet | 57%, -$52, n=14 |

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
