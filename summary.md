## Bot breeder, $10,000 account: $10,000 became $9,877 on the never-seen holdout days (-$123 over 15 trades). Did not reach 60% out of sample, and the champion lost money on the holdout. Its in-sample edge did not survive new days.

**Champion G5363-474779** (intraday_mom): follow the first 30 min move (from prev close) if > 0.08 ATR; 0.14 ATR stop, 4.5R target; against 5d trend, breakeven at 0.5R, trail 0.5R after 0.5R, time stop 48 bars; ES GC RTY YM

| Split | Trades | Win rate (95% range) | Balance from $10,000 | P&L | Worst drawdown |
|---|---|---|---|---|---|
| Train 2026-10-15→2026-11-17 (24 days) | 35 | 83% (67%–92%) | $12,326 | +$2,326 (+23.3R) | -$233 |
| Validate 2026-11-18→2026-12-07 (12 days) | 9 | 44% (19%–73%) | $9,830 | -$170 (-1.7R) | -$306 |
| **Holdout** 2026-12-08→2026-12-23 (12 days) | 15 | 53% (30%–75%) | $9,877 | -$123 (-1.2R) | -$334 |

- Continued from the last run's checkpoint: this run bred generations 5430–5450 on top of the 5430 already bred. The bloodlines trained on days up to 2026-11-17, so validate and holdout only use days after that. More generations always push the train numbers up; only the holdout shows whether the bots actually got better.
- YOUR BAR, 60%+ win rate with 1:3 reward:risk on never-seen days: NOT MET. On the holdout the champion won 53% of 15 trades and lost money. Nothing is loosened to make it pass.
- Account: $10,000 to start, $100 risked a trade (1R = $100), sized in whole contracts. Each split starts again at $10,000. Ending balance: train $12,326 (+$2,326, worst drawdown -$233); validate $9,830 (-$170, worst drawdown -$306); holdout $9,877 (-$123, worst drawdown -$334).
- In-sample (TRAIN, the days it was bred on): 83% win rate over 35 trades, +0.664R per trade.
- VALIDATE (used to pick the champion): 44% over 9 trades, -0.189R per trade.
- HOLDOUT (never seen, the honest number): 53% over 15 trades, -0.082R per trade, profit factor 0.75. With only 15 trades the true win rate could be anywhere from 30% to 75% (95% range).
- Luck test: the same breeder run on scrambled prices (all real patterns destroyed) still bred a 69% in-sample bot (+0.128R over 99 trades), which then did 43% (-0.224R) over 46 trades on its holdout. That is what luck alone can do in-sample, so only the holdout number counts.
- Stress test, holdout with double slippage (2 ticks a fill): 53%, -0.093R per trade, profit factor 0.72, balance $9,860.

### Textbook versions (generation 0, no breeding)

| Family | Train | Validate | Holdout |
|---|---|---|---|
| orb | 39%, -$143, n=64 | 46%, +$7, n=26 | 35%, -$389, n=34 |
| vwap_revert | 17%, +$58, n=6 | - | - |
| intraday_mom | 44%, +$186, n=52 | 27%, -$1,151, n=26 | 47%, +$373, n=36 |
| trend_pullback | 27%, -$1,835, n=60 | 35%, -$218, n=26 | 34%, -$256, n=32 |

### Every breeding run (different random seeds)

| Seed | Champion | Train | Validate | Holdout |
|---|---|---|---|---|
| 1 | intraday_mom | 83%, +$2,326, n=35 | 44%, -$170, n=9 | 53%, -$123, n=15 |
| 2 | intraday_mom | 83%, +$2,326, n=35 | 44%, -$170, n=9 | 53%, -$123, n=15 |
| 3 | intraday_mom | 83%, +$2,326, n=35 | 44%, -$170, n=9 | 53%, -$123, n=15 |

### Hall of fame (every run's champion, re-tested on this run's data)

Since crowned = only the days after that champion's own data ended: the honest test of an old champion. Re-tests use this run's rules (a reward:risk minimum raises older champions' targets).

| Champion | Crowned | Holdout when crowned | Since crowned | This run's holdout |
|---|---|---|---|---|
| G31-2879 intraday_mom | 2026-12-02, x1 | 30%, +$34, n=23 | 19%, -$692, n=16 (15 days) | 11%, -$442, n=9 |
| G46-4161 intraday_mom | 2026-12-02, x2 | 78%, +$103, n=9 | 64%, +$282, n=14 (15 days) | 67%, +$300, n=12 |
| G95-4101 trend_pullback | 2026-12-02, x1 | 32%, +$108, n=19 | 42%, -$366, n=24 (15 days) | 47%, -$200, n=19 |
| G129-2680 intraday_mom | 2026-12-02, x1 | 70%, +$189, n=10 | 35%, -$420, n=17 (15 days) | 36%, -$380, n=14 |
| G153-4791 intraday_mom | 2026-12-05, x11 | 45%, -$84, n=11 | 46%, -$175, n=13 (13 days) | 42%, -$262, n=12 |
| G332-20925 intraday_mom | 2026-12-03, x1 | 60%, +$104, n=10 | 35%, -$407, n=17 (15 days) | 36%, -$366, n=14 |
| G350-22603 intraday_mom | 2026-12-06, x2 | 40%, -$92, n=10 | 46%, -$161, n=13 (13 days) | 42%, -$248, n=12 |
| G372-24594 intraday_mom | 2026-12-06, x3 | 40%, -$95, n=10 | 40%, -$279, n=15 (13 days) | 36%, -$366, n=14 |
| G390-26184 intraday_mom | 2026-12-03, x1 | 60%, +$104, n=10 | 40%, -$289, n=15 (15 days) | 42%, -$248, n=12 |
| G414-28374 intraday_mom | 2026-12-03, x1 | 60%, +$107, n=10 | 40%, -$289, n=15 (15 days) | 42%, -$248, n=12 |
| G430-29765 intraday_mom | 2026-12-03, x1 | 60%, +$104, n=10 | 43%, -$224, n=14 (14 days) | 42%, -$248, n=12 |
| G453-31882 intraday_mom | 2026-12-07, x3 | 40%, -$95, n=10 | 46%, -$161, n=13 (13 days) | 42%, -$248, n=12 |
| G473-33684 intraday_mom | 2026-12-06, x2 | 40%, -$92, n=10 | 46%, -$161, n=13 (13 days) | 42%, -$248, n=12 |
| G490-35181 intraday_mom | 2026-12-04, x1 | 55%, +$40, n=11 | 43%, -$224, n=14 (14 days) | 42%, -$248, n=12 |
| G515-37505 intraday_mom | 2026-12-06, x2 | 45%, -$84, n=11 | 46%, -$161, n=13 (13 days) | 42%, -$248, n=12 |
| G530-38779 intraday_mom | 2026-12-04, x1 | 55%, +$43, n=11 | 43%, -$224, n=14 (14 days) | 42%, -$248, n=12 |
| G555-41091 intraday_mom | 2026-12-04, x1 | 55%, +$40, n=11 | 38%, -$342, n=16 (14 days) | 36%, -$366, n=14 |
| G574-42813 intraday_mom | 2026-12-04, x1 | 55%, -$10, n=11 | 43%, -$224, n=14 (14 days) | 42%, -$248, n=12 |
| G593-44488 intraday_mom | 2026-12-04, x1 | 50%, -$18, n=10 | 43%, -$224, n=14 (14 days) | 42%, -$248, n=12 |
| G630-47813 intraday_mom | 2026-12-06, x2 | 40%, -$95, n=10 | 46%, -$161, n=13 (13 days) | 42%, -$248, n=12 |
| G674-51769 intraday_mom | 2026-12-06, x2 | 45%, -$84, n=11 | 46%, -$161, n=13 (13 days) | 42%, -$248, n=12 |
| G691-53347 intraday_mom | 2026-12-04, x1 | 50%, -$18, n=10 | 43%, -$224, n=14 (14 days) | 42%, -$248, n=12 |
| G714-55435 intraday_mom | 2026-12-04, x1 | 50%, -$21, n=10 | 43%, -$224, n=14 (14 days) | 42%, -$248, n=12 |
| G731-56909 intraday_mom | 2026-12-04, x1 | 50%, -$21, n=10 | 38%, -$342, n=16 (14 days) | 36%, -$366, n=14 |
| G751-58772 intraday_mom | 2026-12-04, x1 | 50%, -$21, n=10 | 43%, -$224, n=14 (14 days) | 42%, -$248, n=12 |
| G774-60808 intraday_mom | 2026-12-04, x1 | 50%, -$21, n=10 | 46%, -$161, n=13 (13 days) | 42%, -$248, n=12 |
| G793-62543 intraday_mom | 2026-12-04, x1 | 50%, -$21, n=10 | 46%, -$161, n=13 (13 days) | 42%, -$248, n=12 |
| G833-66190 intraday_mom | 2026-12-04, x1 | 45%, -$84, n=11 | 40%, -$279, n=15 (13 days) | 36%, -$366, n=14 |
| G854-68060 intraday_mom | 2026-12-04, x1 | 45%, -$81, n=11 | 46%, -$161, n=13 (13 days) | 42%, -$248, n=12 |
| G874-69825 intraday_mom | 2026-12-04, x1 | 45%, -$84, n=11 | 46%, -$161, n=13 (13 days) | 42%, -$248, n=12 |
| G917-73747 intraday_mom | 2026-12-05, x1 | 45%, -$84, n=11 | 40%, -$279, n=15 (13 days) | 36%, -$366, n=14 |
| G934-75281 intraday_mom | 2026-12-05, x1 | 45%, -$84, n=11 | 40%, -$279, n=15 (13 days) | 36%, -$366, n=14 |
| G950-76685 intraday_mom | 2026-12-05, x1 | 45%, -$81, n=11 | 46%, -$161, n=13 (13 days) | 42%, -$248, n=12 |
| G971-78629 intraday_mom | 2026-12-05, x1 | 50%, -$73, n=12 | 46%, -$161, n=13 (13 days) | 42%, -$248, n=12 |
| G990-80271 intraday_mom | 2026-12-05, x1 | 45%, -$84, n=11 | 40%, -$279, n=15 (13 days) | 36%, -$366, n=14 |
| G1030-83949 intraday_mom | 2026-12-05, x1 | 45%, -$84, n=11 | 46%, -$161, n=13 (13 days) | 42%, -$248, n=12 |
| G1050-85683 intraday_mom | 2026-12-05, x1 | 45%, -$81, n=11 | 46%, -$161, n=13 (13 days) | 42%, -$248, n=12 |
| G1071-87609 intraday_mom | 2026-12-05, x1 | 45%, -$81, n=11 | 46%, -$161, n=13 (13 days) | 42%, -$248, n=12 |
| G1091-89468 intraday_mom | 2026-12-07, x3 | 40%, -$95, n=10 | 46%, -$161, n=13 (13 days) | 42%, -$248, n=12 |
| G1110-91138 intraday_mom | 2026-12-05, x1 | 45%, -$84, n=11 | 46%, -$161, n=13 (13 days) | 42%, -$248, n=12 |
| G1133-93196 intraday_mom | 2026-12-05, x1 | 45%, -$84, n=11 | 46%, -$161, n=13 (13 days) | 42%, -$248, n=12 |
| G1150-94703 intraday_mom | 2026-12-05, x1 | 45%, -$81, n=11 | 46%, -$161, n=13 (13 days) | 42%, -$248, n=12 |
| G1171-96667 intraday_mom | 2026-12-05, x1 | 45%, -$84, n=11 | 46%, -$161, n=13 (13 days) | 42%, -$248, n=12 |
| G1195-98786 intraday_mom | 2026-12-05, x1 | 45%, -$84, n=11 | 46%, -$161, n=13 (13 days) | 42%, -$248, n=12 |
| G1233-102241 intraday_mom | 2026-12-05, x1 | 45%, -$84, n=11 | 46%, -$161, n=13 (13 days) | 42%, -$248, n=12 |
| G1254-104139 intraday_mom | 2026-12-05, x1 | 45%, -$81, n=11 | 46%, -$161, n=13 (13 days) | 42%, -$248, n=12 |
| G1271-105683 intraday_mom | 2026-12-05, x1 | 45%, -$84, n=11 | 40%, -$279, n=15 (13 days) | 36%, -$366, n=14 |
| G1295-107784 intraday_mom | 2026-12-05, x1 | 45%, -$84, n=11 | 40%, -$279, n=15 (13 days) | 36%, -$366, n=14 |
| G1310-109207 intraday_mom | 2026-12-05, x1 | 45%, -$84, n=11 | 46%, -$161, n=13 (13 days) | 42%, -$248, n=12 |
| G1333-111289 intraday_mom | 2026-12-05, x1 | 45%, -$84, n=11 | 46%, -$161, n=13 (13 days) | 42%, -$248, n=12 |
| G1375-115061 intraday_mom | 2026-12-05, x1 | 45%, -$84, n=11 | 46%, -$161, n=13 (13 days) | 42%, -$248, n=12 |
| G1390-116356 intraday_mom | 2026-12-06, x1 | 45%, -$84, n=11 | 46%, -$161, n=13 (13 days) | 42%, -$248, n=12 |
| G1454-122137 intraday_mom | 2026-12-06, x1 | 45%, -$84, n=11 | 46%, -$161, n=13 (13 days) | 42%, -$248, n=12 |
| G1494-125784 intraday_mom | 2026-12-06, x1 | 40%, -$95, n=10 | 46%, -$161, n=13 (13 days) | 42%, -$248, n=12 |
| G1510-127180 intraday_mom | 2026-12-06, x1 | 40%, -$92, n=10 | 46%, -$161, n=13 (13 days) | 42%, -$248, n=12 |
| G1550-130851 intraday_mom | 2026-12-06, x1 | 40%, -$95, n=10 | 46%, -$161, n=13 (13 days) | 42%, -$248, n=12 |
| G1570-132643 intraday_mom | 2026-12-06, x1 | 40%, -$95, n=10 | 46%, -$161, n=13 (13 days) | 42%, -$248, n=12 |
| G1591-134481 intraday_mom | 2026-12-06, x1 | 40%, -$95, n=10 | 46%, -$161, n=13 (13 days) | 42%, -$248, n=12 |
| G1610-136269 intraday_mom | 2026-12-06, x1 | 40%, -$92, n=10 | 46%, -$161, n=13 (13 days) | 42%, -$248, n=12 |
| G1633-138353 intraday_mom | 2026-12-06, x1 | 40%, -$95, n=10 | 46%, -$161, n=13 (13 days) | 42%, -$248, n=12 |
| G1651-139906 intraday_mom | 2026-12-06, x1 | 40%, -$95, n=10 | 46%, -$161, n=13 (13 days) | 42%, -$248, n=12 |
| G1671-141712 intraday_mom | 2026-12-06, x1 | 40%, -$95, n=10 | 46%, -$161, n=13 (13 days) | 42%, -$248, n=12 |
| G1733-147342 intraday_mom | 2026-12-06, x1 | 40%, -$92, n=10 | 46%, -$161, n=13 (13 days) | 42%, -$248, n=12 |
| G1753-149140 intraday_mom | 2026-12-06, x1 | 40%, -$92, n=10 | 46%, -$161, n=13 (13 days) | 42%, -$248, n=12 |
| G1770-150666 intraday_mom | 2026-12-06, x1 | 42%, -$150, n=12 | 40%, -$279, n=15 (13 days) | 36%, -$366, n=14 |
| G1793-152770 intraday_mom | 2026-12-06, x1 | 42%, -$150, n=12 | 46%, -$161, n=13 (13 days) | 42%, -$248, n=12 |
| G1830-156060 intraday_mom | 2026-12-06, x1 | 40%, -$95, n=10 | 46%, -$161, n=13 (13 days) | 42%, -$248, n=12 |
| G1854-158213 intraday_mom | 2026-12-07, x1 | 40%, -$92, n=10 | 46%, -$161, n=13 (13 days) | 42%, -$248, n=12 |
| G1870-159660 intraday_mom | 2026-12-07, x1 | 40%, -$95, n=10 | 40%, -$279, n=15 (13 days) | 36%, -$366, n=14 |
| G1890-161454 intraday_mom | 2026-12-07, x1 | 40%, -$95, n=10 | 46%, -$161, n=13 (13 days) | 42%, -$248, n=12 |
| G1934-165422 intraday_mom | 2026-12-07, x1 | 40%, -$95, n=10 | 46%, -$161, n=13 (13 days) | 42%, -$248, n=12 |
| G1953-167216 intraday_mom | 2026-12-07, x1 | 40%, -$92, n=10 | 46%, -$161, n=13 (13 days) | 42%, -$248, n=12 |
| G1973-168942 intraday_mom | 2026-12-07, x1 | 42%, -$150, n=12 | 46%, -$161, n=13 (13 days) | 42%, -$248, n=12 |
| G2014-172685 intraday_mom | 2026-12-07, x1 | 40%, -$92, n=10 | 46%, -$161, n=13 (13 days) | 42%, -$248, n=12 |
| G2032-174329 intraday_mom | 2026-12-07, x1 | 40%, -$95, n=10 | 46%, -$161, n=13 (13 days) | 42%, -$248, n=12 |
| G2050-175915 intraday_mom | 2026-12-07, x1 | 40%, -$95, n=10 | 40%, -$279, n=15 (13 days) | 36%, -$366, n=14 |
| G2073-177967 intraday_mom | 2026-12-07, x1 | 42%, -$150, n=12 | 46%, -$161, n=13 (13 days) | 42%, -$248, n=12 |
| G2094-179892 intraday_mom | 2026-12-07, x1 | 40%, -$95, n=10 | 46%, -$161, n=13 (13 days) | 42%, -$248, n=12 |
| G2128-182937 intraday_mom | 2026-12-07, x1 | 40%, -$194, n=5 | 59%, +$243, n=17 (13 days) | 56%, +$156, n=16 |
| G2142-184246 intraday_mom | 2026-12-07, x1 | 29%, -$292, n=7 | 58%, +$13, n=19 (12 days) | 58%, +$13, n=19 |
| G2157-185539 intraday_mom | 2026-12-08, x9 | 38%, -$238, n=8 | 58%, +$13, n=19 (12 days) | 58%, +$13, n=19 |
| G2333-201451 intraday_mom | 2026-12-08, x1 | 38%, -$238, n=8 | 61%, +$98, n=18 (12 days) | 61%, +$98, n=18 |
| G2341-202210 intraday_mom | 2026-12-08, x1 | 64%, +$121, n=14 | 65%, +$163, n=17 (12 days) | 65%, +$163, n=17 |
| G2389-206523 intraday_mom | 2026-12-09, x18 | 75%, +$282, n=12 | 67%, +$169, n=15 (11 days) | 62%, +$108, n=16 |
| G2732-237480 intraday_mom | 2026-12-12, x46 | 69%, +$254, n=13 | 70%, +$92, n=10 (8 days) | 64%, +$136, n=14 |
| G3644-319662 intraday_mom | 2026-12-12, x2 | 57%, -$52, n=14 | 78%, +$175, n=9 (8 days) | 67%, +$80, n=12 |
| G3695-324281 intraday_mom | 2026-12-13, x15 | 57%, -$52, n=14 | 78%, +$175, n=9 (8 days) | 67%, +$80, n=12 |
| G4003-352084 intraday_mom | 2026-12-13, x1 | 54%, -$76, n=13 | 67%, +$70, n=9 (8 days) | 58%, -$13, n=12 |
| G4020-353620 intraday_mom | 2026-12-13, x1 | 44%, -$420, n=16 | 80%, +$321, n=15 (8 days) | 65%, +$34, n=20 |
| G4039-355346 intraday_mom | 2026-12-13, x1 | 44%, -$420, n=16 | 80%, +$321, n=15 (8 days) | 65%, +$34, n=20 |
| G4066-357763 intraday_mom | 2026-12-13, x1 | 33%, -$570, n=15 | 77%, +$204, n=13 (8 days) | 59%, -$81, n=17 |
| G4071-358211 intraday_mom | 2026-12-13, x1 | 33%, -$570, n=15 | 77%, +$204, n=13 (8 days) | 59%, -$81, n=17 |
| G4095-360403 intraday_mom | 2026-12-13, x1 | 44%, -$420, n=16 | 80%, +$321, n=15 (8 days) | 65%, +$34, n=20 |
| G4113-361971 intraday_mom | 2026-12-13, x1 | 11%, -$566, n=9 | 80%, +$170, n=10 (8 days) | 67%, +$17, n=12 |
| G4142-364594 intraday_mom | 2026-12-13, x1 | 11%, -$566, n=9 | 80%, +$170, n=10 (8 days) | 67%, +$17, n=12 |
| G4165-366667 intraday_mom | 2026-12-13, x1 | 44%, -$420, n=16 | 80%, +$321, n=15 (8 days) | 65%, +$34, n=20 |
| G4177-367794 intraday_mom | 2026-12-13, x1 | 14%, -$383, n=7 | 60%, +$256, n=10 (8 days) | 55%, +$191, n=11 |
| G4195-369427 intraday_mom | 2026-12-14, x5 | 14%, -$383, n=7 | 60%, +$256, n=10 (8 days) | 55%, +$191, n=11 |
| G4304-379220 intraday_mom | 2026-12-14, x1 | 11%, -$566, n=9 | 80%, +$170, n=10 (8 days) | 67%, +$17, n=12 |
| G4311-379835 intraday_mom | 2026-12-14, x1 | 11%, -$566, n=9 | 80%, +$170, n=10 (8 days) | 67%, +$17, n=12 |
| G4330-381618 intraday_mom | 2026-12-14, x1 | 25%, -$570, n=12 | 80%, +$170, n=10 (8 days) | 64%, -$23, n=14 |
| G4353-383696 intraday_mom | 2026-12-14, x1 | 11%, -$566, n=9 | 80%, +$170, n=10 (8 days) | 67%, +$17, n=12 |
| G4386-386630 intraday_mom | 2026-12-14, x2 | 11%, -$566, n=9 | 80%, +$170, n=10 (8 days) | 67%, +$17, n=12 |
| G4411-388879 intraday_mom | 2026-12-14, x1 | 25%, -$570, n=12 | 80%, +$170, n=10 (8 days) | 64%, -$23, n=14 |
| G4431-390664 intraday_mom | 2026-12-14, x1 | 11%, -$566, n=9 | 80%, +$170, n=10 (8 days) | 67%, +$17, n=12 |
| G4459-393195 intraday_mom | 2026-12-14, x1 | 11%, -$566, n=9 | 100%, +$314, n=8 (7 days) | 67%, +$17, n=12 |
| G4470-394184 intraday_mom | 2026-12-14, x1 | 21%, -$715, n=14 | 100%, +$314, n=8 (7 days) | 64%, -$23, n=14 |
| G4497-396686 intraday_mom | 2026-12-14, x1 | 11%, -$542, n=9 | 75%, +$415, n=8 (7 days) | 55%, +$191, n=11 |
| G4523-398952 intraday_mom | 2026-12-14, x1 | 28%, -$783, n=18 | 100%, +$417, n=10 (7 days) | 59%, -$81, n=17 |
| G4538-400382 intraday_mom | 2026-12-15, x2 | 28%, -$783, n=18 | 100%, +$417, n=10 (7 days) | 59%, -$81, n=17 |
| G4589-404977 intraday_mom | 2026-12-15, x1 | 59%, -$115, n=17 | 75%, +$9, n=4 (6 days) | 82%, +$212, n=11 |
| G4602-406079 intraday_mom | 2026-12-16, x1 | 50%, -$219, n=16 | 91%, +$637, n=11 (6 days) | 74%, +$527, n=19 |
| G4627-408335 intraday_mom | 2026-12-16, x1 | 43%, -$319, n=14 | 78%, +$80, n=9 (5 days) | 68%, +$45, n=19 |
| G4641-409658 intraday_mom | 2026-12-17, x1 | 58%, -$180, n=19 | 100%, +$597, n=8 (5 days) | 79%, +$542, n=19 |
| G4661-411436 intraday_mom | 2026-12-17, x1 | 61%, -$165, n=18 | 100%, +$669, n=8 (5 days) | 74%, +$527, n=19 |
| G4686-413722 intraday_mom | 2026-12-18, x4 | 67%, +$70, n=21 | 100%, +$447, n=5 (4 days) | 74%, +$530, n=19 |
| G4769-421217 intraday_mom | 2026-12-18, x1 | 47%, -$274, n=17 | 100%, +$484, n=5 (4 days) | 58%, +$233, n=19 |
| G4783-422430 intraday_mom | 2026-12-18, x1 | 41%, -$281, n=17 | 100%, +$520, n=5 (4 days) | 58%, +$270, n=19 |
| G4808-424697 intraday_mom | 2026-12-19, x4 | 68%, +$390, n=22 | 100%, +$102, n=3 (3 days) | 74%, +$530, n=19 |
| G4877-430909 intraday_mom | 2026-12-19, x1 | 63%, +$311, n=19 | 100%, +$120, n=3 (3 days) | 71%, +$473, n=17 |
| G4901-433044 intraday_mom | 2026-12-20, x3 | 68%, +$390, n=22 | 100%, +$102, n=3 (3 days) | 74%, +$530, n=19 |
| G4954-437823 intraday_mom | 2026-12-20, x1 | 67%, +$372, n=21 | 100%, +$102, n=3 (3 days) | 74%, +$527, n=19 |
| G4975-439793 intraday_mom | 2026-12-20, x1 | 50%, -$14, n=16 | 100%, +$208, n=3 (3 days) | 58%, +$194, n=19 |
| G5010-442939 intraday_mom | 2026-12-21, x6 | 50%, -$4, n=16 | 100%, +$117, n=1 (2 days) | 58%, +$243, n=19 |
| G5125-453287 intraday_mom | 2026-12-22, x1 | 56%, +$86, n=18 | 100%, +$117, n=1 (2 days) | 58%, +$203, n=19 |
| G5145-455093 intraday_mom | 2026-12-22, x1 | 40%, -$225, n=15 | 50%, +$8, n=2 (2 days) | 33%, -$310, n=15 |
| G5158-456250 intraday_mom | 2026-12-23, x2 | 31%, -$173, n=16 | 100%, +$10, n=1 (1 days) | 33%, -$272, n=15 |
| G5190-459177 intraday_mom | 2026-12-24, x5 | 28%, -$373, n=18 | no new days yet | 29%, -$445, n=17 |
| G5296-468684 intraday_mom | 2026-12-24, x1 | 32%, -$628, n=19 | no new days yet | 32%, -$631, n=19 |
| G5320-470922 intraday_mom | 2026-12-24, x1 | 50%, +$397, n=24 | no new days yet | 50%, +$395, n=24 |
| G5350-473583 intraday_mom | 2026-12-25, x1 | 53%, -$193, n=15 | no new days yet | 53%, -$194, n=15 |
| G5363-474779 intraday_mom (this run) | 2026-12-26, x5 | 53%, -$123, n=15 | no new days yet | 53%, -$123, n=15 |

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
