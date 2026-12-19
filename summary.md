## Bot breeder, $10,000 account: $10,000 became $10,390 on the never-seen holdout days (+$390 over 22 trades). Hit 60%+ on days it never saw (68% over 22 trades, +0.18R a trade), but 22 trades over a few weeks is not proof: the 95% range runs 47%–84%. A candidate to paper trade, not a proven bot.

**Champion G4901-433044** (intraday_mom): follow the first 45 min move (from prev close) if > 0.14 ATR; 0.18 ATR stop, 3.0R target; against 10d trend, breakeven at 1.5R, trail 0.5R after 0.5R, time stop 48 bars; CL GC NQ RTY YM

| Split | Trades | Win rate (95% range) | Balance from $10,000 | P&L | Worst drawdown |
|---|---|---|---|---|---|
| Train 2026-10-09→2026-11-11 (24 days) | 34 | 85% (70%–94%) | $11,684 | +$1,684 (+16.8R) | -$82 |
| Validate 2026-11-12→2026-12-01 (12 days) | 10 | 40% (17%–69%) | $9,837 | -$163 (-1.6R) | -$294 |
| **Holdout** 2026-12-02→2026-12-18 (13 days) | 22 | 68% (47%–84%) | $10,390 | +$390 (+3.9R) | -$270 |

- Continued from the last run's checkpoint: this run bred generations 4890–4910 on top of the 4890 already bred. The bloodlines trained on days up to 2026-11-11, so validate and holdout only use days after that. More generations always push the train numbers up; only the holdout shows whether the bots actually got better.
- YOUR BAR, 60%+ win rate with 1:3 reward:risk on never-seen days: PASSED on 22 holdout trades. Still a small sample: paper trade it before trusting it.
- Account: $10,000 to start, $100 risked a trade (1R = $100), sized in whole contracts. Each split starts again at $10,000. Ending balance: train $11,684 (+$1,684, worst drawdown -$82); validate $9,837 (-$163, worst drawdown -$294); holdout $10,390 (+$390, worst drawdown -$270).
- In-sample (TRAIN, the days it was bred on): 85% win rate over 34 trades, +0.495R per trade.
- VALIDATE (used to pick the champion): 40% over 10 trades, -0.163R per trade.
- HOLDOUT (never seen, the honest number): 68% over 22 trades, +0.177R per trade, profit factor 1.79. With only 22 trades the true win rate could be anywhere from 47% to 84% (95% range).
- Luck test: the same breeder run on scrambled prices (all real patterns destroyed) still bred a 74% in-sample bot (+0.282R over 61 trades), which then did 50% (-0.091R) over 26 trades on its holdout. That is what luck alone can do in-sample, so only the holdout number counts.
- Stress test, holdout with double slippage (2 ticks a fill): 68%, +0.166R per trade, profit factor 1.73, balance $10,364.

### Textbook versions (generation 0, no breeding)

| Family | Train | Validate | Holdout |
|---|---|---|---|
| orb | 41%, -$329, n=68 | 58%, +$685, n=26 | 41%, +$3, n=32 |
| vwap_revert | 17%, +$60, n=6 | - | - |
| intraday_mom | 54%, +$1,085, n=56 | 29%, -$810, n=21 | 41%, -$25, n=37 |
| trend_pullback | 30%, -$1,517, n=64 | 39%, +$3, n=23 | 36%, +$146, n=28 |

### Every breeding run (different random seeds)

| Seed | Champion | Train | Validate | Holdout |
|---|---|---|---|---|
| 1 | intraday_mom | 84%, +$1,666, n=32 | 38%, -$265, n=8 | 53%, +$73, n=19 |
| 2 | intraday_mom | 85%, +$1,684, n=34 | 40%, -$163, n=10 | 68%, +$390, n=22 |
| 3 | intraday_mom | 84%, +$1,666, n=32 | 38%, -$265, n=8 | 53%, +$73, n=19 |

### Hall of fame (every run's champion, re-tested on this run's data)

Since crowned = only the days after that champion's own data ended: the honest test of an old champion. Re-tests use this run's rules (a reward:risk minimum raises older champions' targets).

| Champion | Crowned | Holdout when crowned | Since crowned | This run's holdout |
|---|---|---|---|---|
| G31-2879 intraday_mom | 2026-12-02, x1 | 30%, +$34, n=23 | 17%, -$611, n=12 (12 days) | 15%, -$695, n=13 |
| G46-4161 intraday_mom | 2026-12-02, x2 | 78%, +$103, n=9 | 58%, +$220, n=12 (12 days) | 62%, +$239, n=13 |
| G95-4101 trend_pullback | 2026-12-02, x1 | 32%, +$108, n=19 | 44%, -$214, n=18 (12 days) | 47%, -$36, n=19 |
| G129-2680 intraday_mom | 2026-12-02, x1 | 70%, +$189, n=10 | 42%, -$229, n=12 (12 days) | 38%, -$293, n=13 |
| G153-4791 intraday_mom | 2026-12-05, x11 | 45%, -$84, n=11 | 50%, -$101, n=10 (10 days) | 38%, -$293, n=13 |
| G332-20925 intraday_mom | 2026-12-03, x1 | 60%, +$104, n=10 | 42%, -$215, n=12 (12 days) | 38%, -$280, n=13 |
| G350-22603 intraday_mom | 2026-12-06, x2 | 40%, -$92, n=10 | 50%, -$88, n=10 (10 days) | 38%, -$280, n=13 |
| G372-24594 intraday_mom | 2026-12-06, x3 | 40%, -$95, n=10 | 50%, -$88, n=10 (10 days) | 38%, -$280, n=13 |
| G390-26184 intraday_mom | 2026-12-03, x1 | 60%, +$104, n=10 | 42%, -$215, n=12 (12 days) | 38%, -$280, n=13 |
| G414-28374 intraday_mom | 2026-12-03, x1 | 60%, +$107, n=10 | 42%, -$215, n=12 (12 days) | 38%, -$280, n=13 |
| G430-29765 intraday_mom | 2026-12-03, x1 | 60%, +$104, n=10 | 45%, -$151, n=11 (11 days) | 38%, -$280, n=13 |
| G453-31882 intraday_mom | 2026-12-07, x3 | 40%, -$95, n=10 | 50%, -$88, n=10 (10 days) | 38%, -$280, n=13 |
| G473-33684 intraday_mom | 2026-12-06, x2 | 40%, -$92, n=10 | 50%, -$88, n=10 (10 days) | 38%, -$280, n=13 |
| G490-35181 intraday_mom | 2026-12-04, x1 | 55%, +$40, n=11 | 45%, -$151, n=11 (11 days) | 38%, -$280, n=13 |
| G515-37505 intraday_mom | 2026-12-06, x2 | 45%, -$84, n=11 | 50%, -$88, n=10 (10 days) | 38%, -$280, n=13 |
| G530-38779 intraday_mom | 2026-12-04, x1 | 55%, +$43, n=11 | 45%, -$151, n=11 (11 days) | 38%, -$280, n=13 |
| G555-41091 intraday_mom | 2026-12-04, x1 | 55%, +$40, n=11 | 45%, -$151, n=11 (11 days) | 38%, -$280, n=13 |
| G574-42813 intraday_mom | 2026-12-04, x1 | 55%, -$10, n=11 | 45%, -$151, n=11 (11 days) | 38%, -$280, n=13 |
| G593-44488 intraday_mom | 2026-12-04, x1 | 50%, -$18, n=10 | 45%, -$151, n=11 (11 days) | 38%, -$280, n=13 |
| G630-47813 intraday_mom | 2026-12-06, x2 | 40%, -$95, n=10 | 50%, -$88, n=10 (10 days) | 38%, -$280, n=13 |
| G674-51769 intraday_mom | 2026-12-06, x2 | 45%, -$84, n=11 | 50%, -$88, n=10 (10 days) | 38%, -$280, n=13 |
| G691-53347 intraday_mom | 2026-12-04, x1 | 50%, -$18, n=10 | 45%, -$151, n=11 (11 days) | 38%, -$280, n=13 |
| G714-55435 intraday_mom | 2026-12-04, x1 | 50%, -$21, n=10 | 45%, -$151, n=11 (11 days) | 38%, -$280, n=13 |
| G731-56909 intraday_mom | 2026-12-04, x1 | 50%, -$21, n=10 | 45%, -$151, n=11 (11 days) | 38%, -$280, n=13 |
| G751-58772 intraday_mom | 2026-12-04, x1 | 50%, -$21, n=10 | 45%, -$151, n=11 (11 days) | 38%, -$280, n=13 |
| G774-60808 intraday_mom | 2026-12-04, x1 | 50%, -$21, n=10 | 50%, -$88, n=10 (10 days) | 38%, -$280, n=13 |
| G793-62543 intraday_mom | 2026-12-04, x1 | 50%, -$21, n=10 | 50%, -$88, n=10 (10 days) | 38%, -$280, n=13 |
| G833-66190 intraday_mom | 2026-12-04, x1 | 45%, -$84, n=11 | 50%, -$88, n=10 (10 days) | 38%, -$280, n=13 |
| G854-68060 intraday_mom | 2026-12-04, x1 | 45%, -$81, n=11 | 50%, -$88, n=10 (10 days) | 38%, -$280, n=13 |
| G874-69825 intraday_mom | 2026-12-04, x1 | 45%, -$84, n=11 | 50%, -$88, n=10 (10 days) | 38%, -$280, n=13 |
| G917-73747 intraday_mom | 2026-12-05, x1 | 45%, -$84, n=11 | 50%, -$88, n=10 (10 days) | 38%, -$280, n=13 |
| G934-75281 intraday_mom | 2026-12-05, x1 | 45%, -$84, n=11 | 50%, -$88, n=10 (10 days) | 38%, -$280, n=13 |
| G950-76685 intraday_mom | 2026-12-05, x1 | 45%, -$81, n=11 | 50%, -$88, n=10 (10 days) | 38%, -$280, n=13 |
| G971-78629 intraday_mom | 2026-12-05, x1 | 50%, -$73, n=12 | 50%, -$88, n=10 (10 days) | 38%, -$280, n=13 |
| G990-80271 intraday_mom | 2026-12-05, x1 | 45%, -$84, n=11 | 50%, -$88, n=10 (10 days) | 38%, -$280, n=13 |
| G1030-83949 intraday_mom | 2026-12-05, x1 | 45%, -$84, n=11 | 50%, -$88, n=10 (10 days) | 38%, -$280, n=13 |
| G1050-85683 intraday_mom | 2026-12-05, x1 | 45%, -$81, n=11 | 50%, -$88, n=10 (10 days) | 38%, -$280, n=13 |
| G1071-87609 intraday_mom | 2026-12-05, x1 | 45%, -$81, n=11 | 50%, -$88, n=10 (10 days) | 38%, -$280, n=13 |
| G1091-89468 intraday_mom | 2026-12-07, x3 | 40%, -$95, n=10 | 50%, -$88, n=10 (10 days) | 38%, -$280, n=13 |
| G1110-91138 intraday_mom | 2026-12-05, x1 | 45%, -$84, n=11 | 50%, -$88, n=10 (10 days) | 38%, -$280, n=13 |
| G1133-93196 intraday_mom | 2026-12-05, x1 | 45%, -$84, n=11 | 50%, -$88, n=10 (10 days) | 38%, -$280, n=13 |
| G1150-94703 intraday_mom | 2026-12-05, x1 | 45%, -$81, n=11 | 50%, -$88, n=10 (10 days) | 38%, -$280, n=13 |
| G1171-96667 intraday_mom | 2026-12-05, x1 | 45%, -$84, n=11 | 50%, -$88, n=10 (10 days) | 38%, -$280, n=13 |
| G1195-98786 intraday_mom | 2026-12-05, x1 | 45%, -$84, n=11 | 50%, -$88, n=10 (10 days) | 38%, -$280, n=13 |
| G1233-102241 intraday_mom | 2026-12-05, x1 | 45%, -$84, n=11 | 50%, -$88, n=10 (10 days) | 38%, -$280, n=13 |
| G1254-104139 intraday_mom | 2026-12-05, x1 | 45%, -$81, n=11 | 50%, -$88, n=10 (10 days) | 38%, -$280, n=13 |
| G1271-105683 intraday_mom | 2026-12-05, x1 | 45%, -$84, n=11 | 50%, -$88, n=10 (10 days) | 38%, -$280, n=13 |
| G1295-107784 intraday_mom | 2026-12-05, x1 | 45%, -$84, n=11 | 50%, -$88, n=10 (10 days) | 38%, -$280, n=13 |
| G1310-109207 intraday_mom | 2026-12-05, x1 | 45%, -$84, n=11 | 50%, -$88, n=10 (10 days) | 38%, -$280, n=13 |
| G1333-111289 intraday_mom | 2026-12-05, x1 | 45%, -$84, n=11 | 50%, -$88, n=10 (10 days) | 38%, -$280, n=13 |
| G1375-115061 intraday_mom | 2026-12-05, x1 | 45%, -$84, n=11 | 50%, -$88, n=10 (10 days) | 38%, -$280, n=13 |
| G1390-116356 intraday_mom | 2026-12-06, x1 | 45%, -$84, n=11 | 50%, -$88, n=10 (10 days) | 38%, -$280, n=13 |
| G1454-122137 intraday_mom | 2026-12-06, x1 | 45%, -$84, n=11 | 50%, -$88, n=10 (10 days) | 38%, -$280, n=13 |
| G1494-125784 intraday_mom | 2026-12-06, x1 | 40%, -$95, n=10 | 50%, -$88, n=10 (10 days) | 38%, -$280, n=13 |
| G1510-127180 intraday_mom | 2026-12-06, x1 | 40%, -$92, n=10 | 50%, -$88, n=10 (10 days) | 38%, -$280, n=13 |
| G1550-130851 intraday_mom | 2026-12-06, x1 | 40%, -$95, n=10 | 50%, -$88, n=10 (10 days) | 38%, -$280, n=13 |
| G1570-132643 intraday_mom | 2026-12-06, x1 | 40%, -$95, n=10 | 50%, -$88, n=10 (10 days) | 38%, -$280, n=13 |
| G1591-134481 intraday_mom | 2026-12-06, x1 | 40%, -$95, n=10 | 50%, -$88, n=10 (10 days) | 38%, -$280, n=13 |
| G1610-136269 intraday_mom | 2026-12-06, x1 | 40%, -$92, n=10 | 50%, -$88, n=10 (10 days) | 38%, -$280, n=13 |
| G1633-138353 intraday_mom | 2026-12-06, x1 | 40%, -$95, n=10 | 50%, -$88, n=10 (10 days) | 38%, -$280, n=13 |
| G1651-139906 intraday_mom | 2026-12-06, x1 | 40%, -$95, n=10 | 50%, -$88, n=10 (10 days) | 38%, -$280, n=13 |
| G1671-141712 intraday_mom | 2026-12-06, x1 | 40%, -$95, n=10 | 50%, -$88, n=10 (10 days) | 38%, -$280, n=13 |
| G1733-147342 intraday_mom | 2026-12-06, x1 | 40%, -$92, n=10 | 50%, -$88, n=10 (10 days) | 38%, -$280, n=13 |
| G1753-149140 intraday_mom | 2026-12-06, x1 | 40%, -$92, n=10 | 50%, -$88, n=10 (10 days) | 38%, -$280, n=13 |
| G1770-150666 intraday_mom | 2026-12-06, x1 | 42%, -$150, n=12 | 50%, -$88, n=10 (10 days) | 38%, -$280, n=13 |
| G1793-152770 intraday_mom | 2026-12-06, x1 | 42%, -$150, n=12 | 50%, -$88, n=10 (10 days) | 38%, -$280, n=13 |
| G1830-156060 intraday_mom | 2026-12-06, x1 | 40%, -$95, n=10 | 50%, -$88, n=10 (10 days) | 38%, -$280, n=13 |
| G1854-158213 intraday_mom | 2026-12-07, x1 | 40%, -$92, n=10 | 50%, -$88, n=10 (10 days) | 38%, -$280, n=13 |
| G1870-159660 intraday_mom | 2026-12-07, x1 | 40%, -$95, n=10 | 50%, -$88, n=10 (10 days) | 38%, -$280, n=13 |
| G1890-161454 intraday_mom | 2026-12-07, x1 | 40%, -$95, n=10 | 50%, -$88, n=10 (10 days) | 38%, -$280, n=13 |
| G1934-165422 intraday_mom | 2026-12-07, x1 | 40%, -$95, n=10 | 50%, -$88, n=10 (10 days) | 38%, -$280, n=13 |
| G1953-167216 intraday_mom | 2026-12-07, x1 | 40%, -$92, n=10 | 50%, -$88, n=10 (10 days) | 38%, -$280, n=13 |
| G1973-168942 intraday_mom | 2026-12-07, x1 | 42%, -$150, n=12 | 50%, -$88, n=10 (10 days) | 38%, -$280, n=13 |
| G2014-172685 intraday_mom | 2026-12-07, x1 | 40%, -$92, n=10 | 50%, -$88, n=10 (10 days) | 38%, -$280, n=13 |
| G2032-174329 intraday_mom | 2026-12-07, x1 | 40%, -$95, n=10 | 50%, -$88, n=10 (10 days) | 38%, -$280, n=13 |
| G2050-175915 intraday_mom | 2026-12-07, x1 | 40%, -$95, n=10 | 50%, -$88, n=10 (10 days) | 38%, -$280, n=13 |
| G2073-177967 intraday_mom | 2026-12-07, x1 | 42%, -$150, n=12 | 50%, -$88, n=10 (10 days) | 38%, -$280, n=13 |
| G2094-179892 intraday_mom | 2026-12-07, x1 | 40%, -$95, n=10 | 50%, -$88, n=10 (10 days) | 38%, -$280, n=13 |
| G2128-182937 intraday_mom | 2026-12-07, x1 | 40%, -$194, n=5 | 62%, +$326, n=13 (10 days) | 50%, +$65, n=16 |
| G2142-184246 intraday_mom | 2026-12-07, x1 | 29%, -$292, n=7 | 64%, +$143, n=14 (9 days) | 53%, -$128, n=19 |
| G2157-185539 intraday_mom | 2026-12-08, x9 | 38%, -$238, n=8 | 64%, +$143, n=14 (9 days) | 53%, -$128, n=19 |
| G2333-201451 intraday_mom | 2026-12-08, x1 | 38%, -$238, n=8 | 64%, +$130, n=14 (9 days) | 53%, -$142, n=19 |
| G2341-202210 intraday_mom | 2026-12-08, x1 | 64%, +$121, n=14 | 62%, +$94, n=13 (9 days) | 63%, +$78, n=19 |
| G2389-206523 intraday_mom | 2026-12-09, x18 | 75%, +$282, n=12 | 64%, +$100, n=11 (8 days) | 65%, +$87, n=17 |
| G2732-237480 intraday_mom | 2026-12-12, x46 | 69%, +$254, n=13 | 67%, +$24, n=6 (5 days) | 64%, +$62, n=14 |
| G3644-319662 intraday_mom | 2026-12-12, x2 | 57%, -$52, n=14 | 71%, +$89, n=7 (5 days) | 64%, +$21, n=14 |
| G3695-324281 intraday_mom | 2026-12-13, x15 | 57%, -$52, n=14 | 71%, +$89, n=7 (5 days) | 64%, +$21, n=14 |
| G4003-352084 intraday_mom | 2026-12-13, x1 | 54%, -$76, n=13 | 71%, +$129, n=7 (5 days) | 64%, +$86, n=14 |
| G4020-353620 intraday_mom | 2026-12-13, x1 | 44%, -$420, n=16 | 75%, +$206, n=12 (5 days) | 59%, -$151, n=22 |
| G4039-355346 intraday_mom | 2026-12-13, x1 | 44%, -$420, n=16 | 75%, +$206, n=12 (5 days) | 59%, -$151, n=22 |
| G4066-357763 intraday_mom | 2026-12-13, x1 | 33%, -$570, n=15 | 73%, +$141, n=11 (5 days) | 55%, -$222, n=20 |
| G4071-358211 intraday_mom | 2026-12-13, x1 | 33%, -$570, n=15 | 73%, +$141, n=11 (5 days) | 55%, -$222, n=20 |
| G4095-360403 intraday_mom | 2026-12-13, x1 | 44%, -$420, n=16 | 75%, +$206, n=12 (5 days) | 59%, -$151, n=22 |
| G4113-361971 intraday_mom | 2026-12-13, x1 | 11%, -$566, n=9 | 75%, +$125, n=8 (5 days) | 50%, -$223, n=14 |
| G4142-364594 intraday_mom | 2026-12-13, x1 | 11%, -$566, n=9 | 75%, +$125, n=8 (5 days) | 50%, -$223, n=14 |
| G4165-366667 intraday_mom | 2026-12-13, x1 | 44%, -$420, n=16 | 75%, +$206, n=12 (5 days) | 59%, -$151, n=22 |
| G4177-367794 intraday_mom | 2026-12-13, x1 | 14%, -$383, n=7 | 62%, +$273, n=8 (5 days) | 50%, +$128, n=12 |
| G4195-369427 intraday_mom | 2026-12-14, x5 | 14%, -$383, n=7 | 62%, +$273, n=8 (5 days) | 50%, +$128, n=12 |
| G4304-379220 intraday_mom | 2026-12-14, x1 | 11%, -$566, n=9 | 75%, +$125, n=8 (5 days) | 50%, -$223, n=14 |
| G4311-379835 intraday_mom | 2026-12-14, x1 | 11%, -$566, n=9 | 75%, +$125, n=8 (5 days) | 50%, -$223, n=14 |
| G4330-381618 intraday_mom | 2026-12-14, x1 | 25%, -$570, n=12 | 75%, +$125, n=8 (5 days) | 53%, -$229, n=17 |
| G4353-383696 intraday_mom | 2026-12-14, x1 | 11%, -$566, n=9 | 75%, +$125, n=8 (5 days) | 50%, -$223, n=14 |
| G4386-386630 intraday_mom | 2026-12-14, x2 | 11%, -$566, n=9 | 75%, +$125, n=8 (5 days) | 50%, -$223, n=14 |
| G4411-388879 intraday_mom | 2026-12-14, x1 | 25%, -$570, n=12 | 75%, +$125, n=8 (5 days) | 53%, -$229, n=17 |
| G4431-390664 intraday_mom | 2026-12-14, x1 | 11%, -$566, n=9 | 75%, +$125, n=8 (5 days) | 50%, -$223, n=14 |
| G4459-393195 intraday_mom | 2026-12-14, x1 | 11%, -$566, n=9 | 100%, +$269, n=6 (4 days) | 50%, -$223, n=14 |
| G4470-394184 intraday_mom | 2026-12-14, x1 | 21%, -$715, n=14 | 100%, +$269, n=6 (4 days) | 53%, -$229, n=17 |
| G4497-396686 intraday_mom | 2026-12-14, x1 | 11%, -$542, n=9 | 83%, +$432, n=6 (4 days) | 50%, +$128, n=12 |
| G4523-398952 intraday_mom | 2026-12-14, x1 | 28%, -$783, n=18 | 100%, +$354, n=8 (4 days) | 55%, -$222, n=20 |
| G4538-400382 intraday_mom | 2026-12-15, x2 | 28%, -$783, n=18 | 100%, +$354, n=8 (4 days) | 55%, -$222, n=20 |
| G4589-404977 intraday_mom | 2026-12-15, x1 | 59%, -$115, n=17 | 0%, -$62, n=1 (3 days) | 67%, +$37, n=15 |
| G4602-406079 intraday_mom | 2026-12-16, x1 | 50%, -$219, n=16 | 88%, +$536, n=8 (3 days) | 64%, +$355, n=22 |
| G4627-408335 intraday_mom | 2026-12-16, x1 | 43%, -$319, n=14 | 100%, +$173, n=4 (2 days) | 63%, +$21, n=19 |
| G4641-409658 intraday_mom | 2026-12-17, x1 | 58%, -$180, n=19 | 100%, +$531, n=5 (2 days) | 68%, +$398, n=22 |
| G4661-411436 intraday_mom | 2026-12-17, x1 | 61%, -$165, n=18 | 100%, +$568, n=5 (2 days) | 68%, +$375, n=22 |
| G4686-413722 intraday_mom | 2026-12-18, x4 | 67%, +$70, n=21 | 100%, +$349, n=2 (1 days) | 68%, +$390, n=22 |
| G4769-421217 intraday_mom | 2026-12-18, x1 | 47%, -$274, n=17 | 100%, +$349, n=2 (1 days) | 53%, +$73, n=19 |
| G4783-422430 intraday_mom | 2026-12-18, x1 | 41%, -$281, n=17 | 100%, +$386, n=2 (1 days) | 47%, +$102, n=19 |
| G4808-424697 intraday_mom | 2026-12-19, x4 | 68%, +$390, n=22 | no new days yet | 68%, +$390, n=22 |
| G4877-430909 intraday_mom | 2026-12-19, x1 | 63%, +$311, n=19 | no new days yet | 63%, +$313, n=19 |
| G4901-433044 intraday_mom (this run) | 2026-12-19, x1 | 68%, +$390, n=22 | no new days yet | 68%, +$390, n=22 |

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
