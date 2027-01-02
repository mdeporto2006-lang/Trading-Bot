## Bot breeder, $10,000 account: $10,000 became $10,304 on the never-seen holdout days (+$304 over 19 trades). Hit 60%+ on days it never saw (68% over 19 trades, +0.16R a trade), but 19 trades over a few weeks is not proof: the 95% range runs 46%–85%. A candidate to paper trade, not a proven bot.

**Champion G5830-516860** (intraday_mom): follow the first 15 min move (from prev close) if > 0.18 ATR; 0.14 ATR stop, 3.25R target; trail 0.25R after 0.5R, time stop 48 bars; ES RTY YM

| Split | Trades | Win rate (95% range) | Balance from $10,000 | P&L | Worst drawdown |
|---|---|---|---|---|---|
| Train 2026-10-21→2026-11-23 (24 days) | 42 | 88% (75%–95%) | $12,853 | +$2,853 (+28.5R) | -$233 |
| Validate 2026-11-24→2026-12-11 (12 days) | 13 | 54% (29%–77%) | $9,812 | -$188 (-1.9R) | -$288 |
| **Holdout** 2026-12-14→2026-12-31 (12 days) | 19 | 68% (46%–85%) | $10,304 | +$304 (+3.0R) | -$295 |

- Continued from the last run's checkpoint: this run bred generations 5990–6010 on top of the 5990 already bred. The bloodlines trained on days up to 2026-11-23, so validate and holdout only use days after that. More generations always push the train numbers up; only the holdout shows whether the bots actually got better.
- YOUR BAR, 60%+ win rate with 1:3 reward:risk on never-seen days: PASSED on 19 holdout trades. Still a small sample: paper trade it before trusting it.
- Account: $10,000 to start, $100 risked a trade (1R = $100), sized in whole contracts. Each split starts again at $10,000. Ending balance: train $12,853 (+$2,853, worst drawdown -$233); validate $9,812 (-$188, worst drawdown -$288); holdout $10,304 (+$304, worst drawdown -$295).
- In-sample (TRAIN, the days it was bred on): 88% win rate over 42 trades, +0.679R per trade.
- VALIDATE (used to pick the champion): 54% over 13 trades, -0.145R per trade.
- HOLDOUT (never seen, the honest number): 68% over 19 trades, +0.160R per trade, profit factor 1.69. With only 19 trades the true win rate could be anywhere from 46% to 85% (95% range).
- Luck test: the same breeder run on scrambled prices (all real patterns destroyed) still bred a 69% in-sample bot (+0.407R over 32 trades), which then did 38% (-0.112R) over 13 trades on its holdout. That is what luck alone can do in-sample, so only the holdout number counts.
- Stress test, holdout with double slippage (2 ticks a fill): 65%, +0.125R per trade, profit factor 1.47, balance $10,212.

### Textbook versions (generation 0, no breeding)

| Family | Train | Validate | Holdout |
|---|---|---|---|
| orb | 40%, -$57, n=57 | 41%, -$259, n=27 | 39%, -$329, n=41 |
| vwap_revert | 25%, +$164, n=4 | - | - |
| intraday_mom | 43%, +$208, n=49 | 23%, -$1,310, n=30 | 59%, +$849, n=34 |
| trend_pullback | 30%, -$1,396, n=60 | 28%, -$85, n=25 | 41%, +$134, n=34 |

### Every breeding run (different random seeds)

| Seed | Champion | Train | Validate | Holdout |
|---|---|---|---|---|
| 1 | intraday_mom | 88%, +$2,853, n=42 | 54%, -$188, n=13 | 68%, +$304, n=19 |
| 2 | intraday_mom | 88%, +$2,853, n=42 | 54%, -$188, n=13 | 68%, +$304, n=19 |
| 3 | intraday_mom | 88%, +$2,853, n=42 | 54%, -$188, n=13 | 68%, +$304, n=19 |

### Hall of fame (every run's champion, re-tested on this run's data)

Since crowned = only the days after that champion's own data ended: the honest test of an old champion. Re-tests use this run's rules (a reward:risk minimum raises older champions' targets).

| Champion | Crowned | Holdout when crowned | Since crowned | This run's holdout |
|---|---|---|---|---|
| G31-2879 intraday_mom | 2026-12-02, x1 | 30%, +$34, n=23 | 36%, +$17, n=28 (19 days) | 50%, +$616, n=16 |
| G46-4161 intraday_mom | 2026-12-02, x2 | 78%, +$103, n=9 | 68%, +$856, n=19 (19 days) | 79%, +$958, n=14 |
| G95-4101 trend_pullback | 2026-12-02, x1 | 32%, +$108, n=19 | 40%, -$482, n=30 (19 days) | 33%, -$479, n=18 |
| G129-2680 intraday_mom | 2026-12-02, x1 | 70%, +$189, n=10 | 46%, +$50, n=24 (19 days) | 53%, +$232, n=17 |
| G153-4791 intraday_mom | 2026-12-05, x11 | 45%, -$84, n=11 | 56%, +$392, n=16 (17 days) | 64%, +$447, n=11 |
| G332-20925 intraday_mom | 2026-12-03, x1 | 60%, +$104, n=10 | 46%, +$45, n=24 (19 days) | 53%, +$214, n=17 |
| G350-22603 intraday_mom | 2026-12-06, x2 | 40%, -$92, n=10 | 56%, +$387, n=16 (17 days) | 64%, +$428, n=11 |
| G372-24594 intraday_mom | 2026-12-06, x3 | 40%, -$95, n=10 | 50%, +$173, n=22 (17 days) | 53%, +$214, n=17 |
| G390-26184 intraday_mom | 2026-12-03, x1 | 60%, +$104, n=10 | 50%, +$260, n=18 (19 days) | 64%, +$428, n=11 |
| G414-28374 intraday_mom | 2026-12-03, x1 | 60%, +$107, n=10 | 50%, +$260, n=18 (19 days) | 64%, +$428, n=11 |
| G430-29765 intraday_mom | 2026-12-03, x1 | 60%, +$104, n=10 | 53%, +$324, n=17 (18 days) | 64%, +$428, n=11 |
| G453-31882 intraday_mom | 2026-12-07, x3 | 40%, -$95, n=10 | 56%, +$387, n=16 (17 days) | 64%, +$428, n=11 |
| G473-33684 intraday_mom | 2026-12-06, x2 | 40%, -$92, n=10 | 56%, +$387, n=16 (17 days) | 64%, +$428, n=11 |
| G490-35181 intraday_mom | 2026-12-04, x1 | 55%, +$40, n=11 | 53%, +$324, n=17 (18 days) | 64%, +$428, n=11 |
| G515-37505 intraday_mom | 2026-12-06, x2 | 45%, -$84, n=11 | 56%, +$387, n=16 (17 days) | 64%, +$428, n=11 |
| G530-38779 intraday_mom | 2026-12-04, x1 | 55%, +$43, n=11 | 53%, +$324, n=17 (18 days) | 64%, +$428, n=11 |
| G555-41091 intraday_mom | 2026-12-04, x1 | 55%, +$40, n=11 | 48%, +$110, n=23 (18 days) | 53%, +$214, n=17 |
| G574-42813 intraday_mom | 2026-12-04, x1 | 55%, -$10, n=11 | 53%, +$324, n=17 (18 days) | 64%, +$428, n=11 |
| G593-44488 intraday_mom | 2026-12-04, x1 | 50%, -$18, n=10 | 53%, +$324, n=17 (18 days) | 64%, +$428, n=11 |
| G630-47813 intraday_mom | 2026-12-06, x2 | 40%, -$95, n=10 | 56%, +$387, n=16 (17 days) | 64%, +$428, n=11 |
| G674-51769 intraday_mom | 2026-12-06, x2 | 45%, -$84, n=11 | 56%, +$387, n=16 (17 days) | 64%, +$428, n=11 |
| G691-53347 intraday_mom | 2026-12-04, x1 | 50%, -$18, n=10 | 53%, +$324, n=17 (18 days) | 64%, +$428, n=11 |
| G714-55435 intraday_mom | 2026-12-04, x1 | 50%, -$21, n=10 | 53%, +$324, n=17 (18 days) | 64%, +$428, n=11 |
| G731-56909 intraday_mom | 2026-12-04, x1 | 50%, -$21, n=10 | 48%, +$110, n=23 (18 days) | 53%, +$214, n=17 |
| G751-58772 intraday_mom | 2026-12-04, x1 | 50%, -$21, n=10 | 53%, +$324, n=17 (18 days) | 64%, +$428, n=11 |
| G774-60808 intraday_mom | 2026-12-04, x1 | 50%, -$21, n=10 | 56%, +$387, n=16 (17 days) | 64%, +$428, n=11 |
| G793-62543 intraday_mom | 2026-12-04, x1 | 50%, -$21, n=10 | 56%, +$387, n=16 (17 days) | 64%, +$428, n=11 |
| G833-66190 intraday_mom | 2026-12-04, x1 | 45%, -$84, n=11 | 50%, +$173, n=22 (17 days) | 53%, +$214, n=17 |
| G854-68060 intraday_mom | 2026-12-04, x1 | 45%, -$81, n=11 | 56%, +$387, n=16 (17 days) | 64%, +$428, n=11 |
| G874-69825 intraday_mom | 2026-12-04, x1 | 45%, -$84, n=11 | 56%, +$387, n=16 (17 days) | 64%, +$428, n=11 |
| G917-73747 intraday_mom | 2026-12-05, x1 | 45%, -$84, n=11 | 50%, +$173, n=22 (17 days) | 53%, +$214, n=17 |
| G934-75281 intraday_mom | 2026-12-05, x1 | 45%, -$84, n=11 | 50%, +$173, n=22 (17 days) | 53%, +$214, n=17 |
| G950-76685 intraday_mom | 2026-12-05, x1 | 45%, -$81, n=11 | 56%, +$387, n=16 (17 days) | 64%, +$428, n=11 |
| G971-78629 intraday_mom | 2026-12-05, x1 | 50%, -$73, n=12 | 56%, +$387, n=16 (17 days) | 64%, +$428, n=11 |
| G990-80271 intraday_mom | 2026-12-05, x1 | 45%, -$84, n=11 | 50%, +$173, n=22 (17 days) | 53%, +$214, n=17 |
| G1030-83949 intraday_mom | 2026-12-05, x1 | 45%, -$84, n=11 | 56%, +$387, n=16 (17 days) | 64%, +$428, n=11 |
| G1050-85683 intraday_mom | 2026-12-05, x1 | 45%, -$81, n=11 | 56%, +$387, n=16 (17 days) | 64%, +$428, n=11 |
| G1071-87609 intraday_mom | 2026-12-05, x1 | 45%, -$81, n=11 | 56%, +$387, n=16 (17 days) | 64%, +$428, n=11 |
| G1091-89468 intraday_mom | 2026-12-07, x3 | 40%, -$95, n=10 | 56%, +$387, n=16 (17 days) | 64%, +$428, n=11 |
| G1110-91138 intraday_mom | 2026-12-05, x1 | 45%, -$84, n=11 | 56%, +$387, n=16 (17 days) | 64%, +$428, n=11 |
| G1133-93196 intraday_mom | 2026-12-05, x1 | 45%, -$84, n=11 | 56%, +$387, n=16 (17 days) | 64%, +$428, n=11 |
| G1150-94703 intraday_mom | 2026-12-05, x1 | 45%, -$81, n=11 | 56%, +$387, n=16 (17 days) | 64%, +$428, n=11 |
| G1171-96667 intraday_mom | 2026-12-05, x1 | 45%, -$84, n=11 | 56%, +$387, n=16 (17 days) | 64%, +$428, n=11 |
| G1195-98786 intraday_mom | 2026-12-05, x1 | 45%, -$84, n=11 | 56%, +$387, n=16 (17 days) | 64%, +$428, n=11 |
| G1233-102241 intraday_mom | 2026-12-05, x1 | 45%, -$84, n=11 | 56%, +$387, n=16 (17 days) | 64%, +$428, n=11 |
| G1254-104139 intraday_mom | 2026-12-05, x1 | 45%, -$81, n=11 | 56%, +$387, n=16 (17 days) | 64%, +$428, n=11 |
| G1271-105683 intraday_mom | 2026-12-05, x1 | 45%, -$84, n=11 | 50%, +$173, n=22 (17 days) | 53%, +$214, n=17 |
| G1295-107784 intraday_mom | 2026-12-05, x1 | 45%, -$84, n=11 | 50%, +$173, n=22 (17 days) | 53%, +$214, n=17 |
| G1310-109207 intraday_mom | 2026-12-05, x1 | 45%, -$84, n=11 | 56%, +$387, n=16 (17 days) | 64%, +$428, n=11 |
| G1333-111289 intraday_mom | 2026-12-05, x1 | 45%, -$84, n=11 | 56%, +$387, n=16 (17 days) | 64%, +$428, n=11 |
| G1375-115061 intraday_mom | 2026-12-05, x1 | 45%, -$84, n=11 | 56%, +$387, n=16 (17 days) | 64%, +$428, n=11 |
| G1390-116356 intraday_mom | 2026-12-06, x1 | 45%, -$84, n=11 | 56%, +$387, n=16 (17 days) | 64%, +$428, n=11 |
| G1454-122137 intraday_mom | 2026-12-06, x1 | 45%, -$84, n=11 | 56%, +$387, n=16 (17 days) | 64%, +$428, n=11 |
| G1494-125784 intraday_mom | 2026-12-06, x1 | 40%, -$95, n=10 | 56%, +$387, n=16 (17 days) | 64%, +$428, n=11 |
| G1510-127180 intraday_mom | 2026-12-06, x1 | 40%, -$92, n=10 | 56%, +$387, n=16 (17 days) | 64%, +$428, n=11 |
| G1550-130851 intraday_mom | 2026-12-06, x1 | 40%, -$95, n=10 | 56%, +$387, n=16 (17 days) | 64%, +$428, n=11 |
| G1570-132643 intraday_mom | 2026-12-06, x1 | 40%, -$95, n=10 | 56%, +$387, n=16 (17 days) | 64%, +$428, n=11 |
| G1591-134481 intraday_mom | 2026-12-06, x1 | 40%, -$95, n=10 | 56%, +$387, n=16 (17 days) | 64%, +$428, n=11 |
| G1610-136269 intraday_mom | 2026-12-06, x1 | 40%, -$92, n=10 | 56%, +$387, n=16 (17 days) | 64%, +$428, n=11 |
| G1633-138353 intraday_mom | 2026-12-06, x1 | 40%, -$95, n=10 | 56%, +$387, n=16 (17 days) | 64%, +$428, n=11 |
| G1651-139906 intraday_mom | 2026-12-06, x1 | 40%, -$95, n=10 | 56%, +$387, n=16 (17 days) | 64%, +$428, n=11 |
| G1671-141712 intraday_mom | 2026-12-06, x1 | 40%, -$95, n=10 | 56%, +$387, n=16 (17 days) | 64%, +$428, n=11 |
| G1733-147342 intraday_mom | 2026-12-06, x1 | 40%, -$92, n=10 | 56%, +$387, n=16 (17 days) | 64%, +$428, n=11 |
| G1753-149140 intraday_mom | 2026-12-06, x1 | 40%, -$92, n=10 | 56%, +$387, n=16 (17 days) | 64%, +$428, n=11 |
| G1770-150666 intraday_mom | 2026-12-06, x1 | 42%, -$150, n=12 | 50%, +$173, n=22 (17 days) | 53%, +$214, n=17 |
| G1793-152770 intraday_mom | 2026-12-06, x1 | 42%, -$150, n=12 | 53%, +$291, n=17 (17 days) | 58%, +$332, n=12 |
| G1830-156060 intraday_mom | 2026-12-06, x1 | 40%, -$95, n=10 | 56%, +$387, n=16 (17 days) | 64%, +$428, n=11 |
| G1854-158213 intraday_mom | 2026-12-07, x1 | 40%, -$92, n=10 | 56%, +$387, n=16 (17 days) | 64%, +$428, n=11 |
| G1870-159660 intraday_mom | 2026-12-07, x1 | 40%, -$95, n=10 | 50%, +$173, n=22 (17 days) | 53%, +$214, n=17 |
| G1890-161454 intraday_mom | 2026-12-07, x1 | 40%, -$95, n=10 | 56%, +$387, n=16 (17 days) | 64%, +$428, n=11 |
| G1934-165422 intraday_mom | 2026-12-07, x1 | 40%, -$95, n=10 | 56%, +$387, n=16 (17 days) | 64%, +$428, n=11 |
| G1953-167216 intraday_mom | 2026-12-07, x1 | 40%, -$92, n=10 | 56%, +$387, n=16 (17 days) | 64%, +$428, n=11 |
| G1973-168942 intraday_mom | 2026-12-07, x1 | 42%, -$150, n=12 | 56%, +$387, n=16 (17 days) | 64%, +$428, n=11 |
| G2014-172685 intraday_mom | 2026-12-07, x1 | 40%, -$92, n=10 | 56%, +$387, n=16 (17 days) | 64%, +$428, n=11 |
| G2032-174329 intraday_mom | 2026-12-07, x1 | 40%, -$95, n=10 | 56%, +$387, n=16 (17 days) | 64%, +$428, n=11 |
| G2050-175915 intraday_mom | 2026-12-07, x1 | 40%, -$95, n=10 | 50%, +$173, n=22 (17 days) | 53%, +$214, n=17 |
| G2073-177967 intraday_mom | 2026-12-07, x1 | 42%, -$150, n=12 | 53%, +$291, n=17 (17 days) | 58%, +$332, n=12 |
| G2094-179892 intraday_mom | 2026-12-07, x1 | 40%, -$95, n=10 | 56%, +$387, n=16 (17 days) | 64%, +$428, n=11 |
| G2128-182937 intraday_mom | 2026-12-07, x1 | 40%, -$194, n=5 | 67%, +$684, n=21 (17 days) | 73%, +$681, n=15 |
| G2142-184246 intraday_mom | 2026-12-07, x1 | 29%, -$292, n=7 | 67%, +$278, n=24 (16 days) | 74%, +$311, n=19 |
| G2157-185539 intraday_mom | 2026-12-08, x9 | 38%, -$238, n=8 | 67%, +$278, n=24 (16 days) | 74%, +$311, n=19 |
| G2333-201451 intraday_mom | 2026-12-08, x1 | 38%, -$238, n=8 | 67%, +$309, n=21 (16 days) | 75%, +$356, n=16 |
| G2341-202210 intraday_mom | 2026-12-08, x1 | 64%, +$121, n=14 | 71%, +$441, n=21 (16 days) | 81%, +$448, n=16 |
| G2389-206523 intraday_mom | 2026-12-09, x18 | 75%, +$282, n=12 | 72%, +$302, n=18 (15 days) | 79%, +$257, n=14 |
| G2732-237480 intraday_mom | 2026-12-12, x46 | 69%, +$254, n=13 | 77%, +$225, n=13 (12 days) | 77%, +$225, n=13 |
| G3644-319662 intraday_mom | 2026-12-12, x2 | 57%, -$52, n=14 | 83%, +$279, n=12 (12 days) | 83%, +$279, n=12 |
| G3695-324281 intraday_mom | 2026-12-13, x15 | 57%, -$52, n=14 | 83%, +$279, n=12 (12 days) | 83%, +$279, n=12 |
| G4003-352084 intraday_mom | 2026-12-13, x1 | 54%, -$76, n=13 | 75%, +$138, n=12 (12 days) | 75%, +$138, n=12 |
| G4020-353620 intraday_mom | 2026-12-13, x1 | 44%, -$420, n=16 | 81%, +$455, n=21 (12 days) | 81%, +$455, n=21 |
| G4039-355346 intraday_mom | 2026-12-13, x1 | 44%, -$420, n=16 | 81%, +$455, n=21 (12 days) | 81%, +$455, n=21 |
| G4066-357763 intraday_mom | 2026-12-13, x1 | 33%, -$570, n=15 | 80%, +$273, n=15 (12 days) | 80%, +$273, n=15 |
| G4071-358211 intraday_mom | 2026-12-13, x1 | 33%, -$570, n=15 | 80%, +$273, n=15 (12 days) | 80%, +$273, n=15 |
| G4095-360403 intraday_mom | 2026-12-13, x1 | 44%, -$420, n=16 | 81%, +$455, n=21 (12 days) | 81%, +$455, n=21 |
| G4113-361971 intraday_mom | 2026-12-13, x1 | 11%, -$566, n=9 | 80%, +$276, n=15 (12 days) | 80%, +$276, n=15 |
| G4142-364594 intraday_mom | 2026-12-13, x1 | 11%, -$566, n=9 | 79%, +$249, n=14 (12 days) | 79%, +$249, n=14 |
| G4165-366667 intraday_mom | 2026-12-13, x1 | 44%, -$420, n=16 | 81%, +$455, n=21 (12 days) | 81%, +$455, n=21 |
| G4177-367794 intraday_mom | 2026-12-13, x1 | 14%, -$383, n=7 | 67%, +$674, n=15 (12 days) | 67%, +$674, n=15 |
| G4195-369427 intraday_mom | 2026-12-14, x5 | 14%, -$383, n=7 | 67%, +$647, n=15 (12 days) | 67%, +$647, n=15 |
| G4304-379220 intraday_mom | 2026-12-14, x1 | 11%, -$566, n=9 | 80%, +$278, n=15 (12 days) | 80%, +$278, n=15 |
| G4311-379835 intraday_mom | 2026-12-14, x1 | 11%, -$566, n=9 | 79%, +$251, n=14 (12 days) | 79%, +$251, n=14 |
| G4330-381618 intraday_mom | 2026-12-14, x1 | 25%, -$570, n=12 | 80%, +$278, n=15 (12 days) | 80%, +$278, n=15 |
| G4353-383696 intraday_mom | 2026-12-14, x1 | 11%, -$566, n=9 | 80%, +$278, n=15 (12 days) | 80%, +$278, n=15 |
| G4386-386630 intraday_mom | 2026-12-14, x2 | 11%, -$566, n=9 | 79%, +$251, n=14 (12 days) | 79%, +$251, n=14 |
| G4411-388879 intraday_mom | 2026-12-14, x1 | 25%, -$570, n=12 | 81%, +$290, n=16 (12 days) | 81%, +$290, n=16 |
| G4431-390664 intraday_mom | 2026-12-14, x1 | 11%, -$566, n=9 | 80%, +$276, n=15 (12 days) | 80%, +$276, n=15 |
| G4459-393195 intraday_mom | 2026-12-14, x1 | 11%, -$566, n=9 | 92%, +$396, n=12 (11 days) | 79%, +$251, n=14 |
| G4470-394184 intraday_mom | 2026-12-14, x1 | 21%, -$715, n=14 | 92%, +$423, n=13 (11 days) | 80%, +$278, n=15 |
| G4497-396686 intraday_mom | 2026-12-14, x1 | 11%, -$542, n=9 | 71%, +$805, n=14 (11 days) | 62%, +$646, n=16 |
| G4523-398952 intraday_mom | 2026-12-14, x1 | 28%, -$783, n=18 | 100%, +$497, n=13 (11 days) | 81%, +$284, n=16 |
| G4538-400382 intraday_mom | 2026-12-15, x2 | 28%, -$783, n=18 | 100%, +$497, n=13 (11 days) | 81%, +$284, n=16 |
| G4589-404977 intraday_mom | 2026-12-15, x1 | 59%, -$115, n=17 | 85%, +$400, n=13 (10 days) | 87%, +$472, n=15 |
| G4602-406079 intraday_mom | 2026-12-16, x1 | 50%, -$219, n=16 | 93%, +$1,120, n=15 (10 days) | 79%, +$934, n=19 |
| G4627-408335 intraday_mom | 2026-12-16, x1 | 43%, -$319, n=14 | 80%, +$270, n=15 (9 days) | 75%, +$241, n=20 |
| G4641-409658 intraday_mom | 2026-12-17, x1 | 58%, -$180, n=19 | 92%, +$1,226, n=12 (9 days) | 79%, +$1,112, n=19 |
| G4661-411436 intraday_mom | 2026-12-17, x1 | 61%, -$165, n=18 | 92%, +$1,099, n=12 (9 days) | 74%, +$881, n=19 |
| G4686-413722 intraday_mom | 2026-12-18, x4 | 67%, +$70, n=21 | 100%, +$876, n=9 (8 days) | 79%, +$883, n=19 |
| G4769-421217 intraday_mom | 2026-12-18, x1 | 47%, -$274, n=17 | 100%, +$514, n=6 (8 days) | 75%, +$522, n=16 |
| G4783-422430 intraday_mom | 2026-12-18, x1 | 41%, -$281, n=17 | 86%, +$546, n=7 (8 days) | 71%, +$554, n=17 |
| G4808-424697 intraday_mom | 2026-12-19, x4 | 68%, +$390, n=22 | 100%, +$531, n=7 (7 days) | 79%, +$883, n=19 |
| G4877-430909 intraday_mom | 2026-12-19, x1 | 63%, +$311, n=19 | 100%, +$547, n=6 (7 days) | 80%, +$903, n=15 |
| G4901-433044 intraday_mom | 2026-12-20, x3 | 68%, +$390, n=22 | 100%, +$531, n=7 (7 days) | 79%, +$883, n=19 |
| G4954-437823 intraday_mom | 2026-12-20, x1 | 67%, +$372, n=21 | 100%, +$544, n=7 (7 days) | 79%, +$893, n=19 |
| G4975-439793 intraday_mom | 2026-12-20, x1 | 50%, -$14, n=16 | 100%, +$275, n=4 (7 days) | 75%, +$539, n=16 |
| G5010-442939 intraday_mom | 2026-12-21, x6 | 50%, -$4, n=16 | 67%, +$179, n=3 (6 days) | 71%, +$583, n=17 |
| G5125-453287 intraday_mom | 2026-12-22, x1 | 56%, +$86, n=18 | 100%, +$184, n=2 (6 days) | 75%, +$548, n=16 |
| G5145-455093 intraday_mom | 2026-12-22, x1 | 40%, -$225, n=15 | 50%, +$35, n=8 (6 days) | 42%, -$139, n=19 |
| G5158-456250 intraday_mom | 2026-12-23, x2 | 31%, -$173, n=16 | 57%, -$7, n=7 (5 days) | 42%, -$146, n=19 |
| G5190-459177 intraday_mom | 2026-12-24, x5 | 28%, -$373, n=18 | 50%, -$17, n=6 (4 days) | 42%, -$146, n=19 |
| G5296-468684 intraday_mom | 2026-12-24, x1 | 32%, -$628, n=19 | 50%, +$91, n=4 (4 days) | 39%, -$283, n=18 |
| G5320-470922 intraday_mom | 2026-12-24, x1 | 50%, +$397, n=24 | 83%, +$843, n=6 (4 days) | 67%, +$1,598, n=24 |
| G5350-473583 intraday_mom | 2026-12-25, x1 | 53%, -$193, n=15 | 75%, +$174, n=4 (4 days) | 62%, +$104, n=16 |
| G5363-474779 intraday_mom | 2026-12-26, x7 | 53%, -$122, n=15 | 75%, +$188, n=4 (4 days) | 62%, +$189, n=16 |
| G5508-487872 intraday_mom | 2026-12-26, x1 | 29%, -$152, n=14 | 75%, +$649, n=4 (4 days) | 44%, +$658, n=16 |
| G5522-489127 intraday_mom | 2026-12-27, x1 | 27%, -$182, n=15 | 75%, +$512, n=4 (4 days) | 44%, +$550, n=16 |
| G5537-490420 intraday_mom | 2026-12-27, x1 | 31%, -$336, n=13 | 75%, +$133, n=4 (4 days) | 47%, -$56, n=15 |
| G5553-491857 intraday_mom | 2026-12-27, x1 | 46%, -$125, n=13 | 100%, +$236, n=5 (4 days) | 67%, +$244, n=15 |
| G5578-494162 intraday_mom | 2026-12-27, x1 | 31%, -$385, n=13 | 75%, +$170, n=4 (4 days) | 47%, -$66, n=15 |
| G5591-495359 intraday_mom | 2026-12-27, x1 | 31%, -$376, n=13 | 75%, +$170, n=4 (4 days) | 47%, -$55, n=15 |
| G5629-498717 intraday_mom | 2026-12-28, x1 | 58%, -$121, n=19 | 80%, +$163, n=5 (4 days) | 65%, +$128, n=20 |
| G5649-500587 intraday_mom | 2026-12-28, x1 | 50%, -$263, n=16 | 75%, +$37, n=4 (4 days) | 56%, -$138, n=16 |
| G5659-501426 intraday_mom | 2026-12-28, x1 | 65%, +$189, n=17 | 100%, +$178, n=4 (3 days) | 68%, +$304, n=19 |
| G5689-504198 intraday_mom | 2026-12-29, x1 | 57%, -$194, n=14 | 100%, +$96, n=3 (3 days) | 60%, -$165, n=15 |
| G5700-505165 intraday_mom | 2026-12-29, x1 | 57%, -$194, n=14 | 100%, +$96, n=3 (3 days) | 60%, -$165, n=15 |
| G5693-504560 intraday_mom | 2026-12-30, x2 | 57%, -$112, n=14 | 100%, +$96, n=3 (2 days) | 60%, -$79, n=15 |
| G5764-510885 intraday_mom | 2026-12-30, x1 | 46%, -$274, n=13 | 100%, +$96, n=3 (2 days) | 56%, -$180, n=16 |
| G5785-512832 intraday_mom | 2026-12-30, x1 | 11%, -$654, n=9 | 83%, +$283, n=6 (2 days) | 43%, -$278, n=14 |
| G5797-513871 intraday_mom | 2026-12-31, x2 | 62%, -$22, n=16 | 100%, +$166, n=3 (1 days) | 68%, +$143, n=19 |
| G5836-517403 intraday_mom | 2026-12-31, x1 | 62%, -$22, n=16 | 100%, +$166, n=3 (1 days) | 68%, +$143, n=19 |
| G5830-516860 intraday_mom (this run) | 2027-01-02, x3 | 68%, +$304, n=19 | no new days yet | 68%, +$304, n=19 |
| G5873-520791 intraday_mom | 2027-01-01, x1 | 68%, +$143, n=19 | no new days yet | 68%, +$143, n=19 |
| G5890-522313 intraday_mom | 2027-01-01, x1 | 68%, +$143, n=19 | no new days yet | 68%, +$143, n=19 |
| G5912-524302 intraday_mom | 2027-01-01, x1 | 68%, +$143, n=19 | no new days yet | 68%, +$143, n=19 |
| G5932-526048 intraday_mom | 2027-01-01, x1 | 68%, +$143, n=19 | no new days yet | 68%, +$143, n=19 |
| G5951-527753 intraday_mom | 2027-01-02, x1 | 68%, +$143, n=19 | no new days yet | 68%, +$143, n=19 |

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
