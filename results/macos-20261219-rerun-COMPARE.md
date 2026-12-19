Cells are the median of the runs. CPU: one core = 100%. Lower is better except fps.
Flags: **slower** = NSH 0.10.1 is >10% worse than the previous NSH; **behind** = NSH 0.10.1 is >10% worse than GPUI Fast.

### quotes · nsh-tsx

| Phase | Metric | GPUI Fast | NSH 0.10.1 | NSH before | Change | Flags |
|---|---|---|---|---|---|---|
| startup | Startup to first frame ms | 242.6 | 174.9 | 193.0 | -9% |  |
| idle | CPU % | 1.22 | 1.06 | 0.88 | +21% |  |
| idle | Push to frame p50 ms | n/a | n/a | n/a | n/a |  |
| r200 | CPU % | 56.2 | 55.1 | 49.7 | +11% | **slower** |
| r200 | Push to frame p50 ms | 8.45 | 4.06 | 4.90 | -17% |  |
| r1000 | CPU % | 56.4 | 57.5 | 51.1 | +13% | **slower** |
| r1000 | Push to frame p50 ms | 8.57 | 4.38 | 5.04 | -13% |  |
| r5000 | CPU % | 56.3 | 65.0 | 53.2 | +22% | **slower** **behind** |
| r5000 | Push to frame p50 ms | 8.44 | 4.50 | 4.99 | -10% |  |
| r5000_scroll | CPU % | 60.3 | 77.7 | 68.8 | +13% | **slower** **behind** |
| r5000_scroll | Push to frame p50 ms | 8.35 | 3.97 | 4.13 | -4% |  |
| r20000 | CPU % | 56.2 | 91.4 | 92.5 | -1% | **behind** |
| r20000 | Push to frame p50 ms | 8.38 | 6.95 | 8.90 | -22% |  |

### quotes · nsh-hybrid

| Phase | Metric | GPUI Fast | NSH 0.10.1 | NSH before | Change | Flags |
|---|---|---|---|---|---|---|
| startup | Startup to first frame ms | 242.6 | 176.0 | 166.6 | +6% |  |
| idle | CPU % | 1.22 | 0.99 | 0.79 | +25% |  |
| idle | Push to frame p50 ms | n/a | n/a | n/a | n/a |  |
| r200 | CPU % | 56.2 | 55.1 | 49.8 | +11% | **slower** |
| r200 | Push to frame p50 ms | 8.45 | 4.10 | 4.97 | -18% |  |
| r1000 | CPU % | 56.4 | 57.6 | 51.1 | +13% | **slower** |
| r1000 | Push to frame p50 ms | 8.57 | 4.31 | 5.14 | -16% |  |
| r5000 | CPU % | 56.3 | 65.0 | 53.6 | +21% | **slower** **behind** |
| r5000 | Push to frame p50 ms | 8.44 | 4.56 | 5.06 | -10% |  |
| r5000_scroll | CPU % | 60.3 | 77.1 | 68.4 | +13% | **slower** **behind** |
| r5000_scroll | Push to frame p50 ms | 8.35 | 4.00 | 4.21 | -5% |  |
| r20000 | CPU % | 56.2 | 91.6 | 92.8 | -1% | **behind** |
| r20000 | Push to frame p50 ms | 8.38 | 7.02 | 8.97 | -22% |  |

### quotes · nsh-rust

| Phase | Metric | GPUI Fast | NSH 0.10.1 | NSH before | Change | Flags |
|---|---|---|---|---|---|---|
| startup | Startup to first frame ms | 242.6 | 177.5 | 168.0 | +6% |  |
| idle | CPU % | 1.22 | 0.84 | 0.76 | +10% |  |
| idle | Push to frame p50 ms | n/a | n/a | n/a | n/a |  |
| r200 | CPU % | 56.2 | 55.5 | 49.3 | +13% | **slower** |
| r200 | Push to frame p50 ms | 8.45 | 4.06 | 4.99 | -19% |  |
| r1000 | CPU % | 56.4 | 56.2 | 50.0 | +12% | **slower** |
| r1000 | Push to frame p50 ms | 8.57 | 4.32 | 5.05 | -15% |  |
| r5000 | CPU % | 56.3 | 62.3 | 53.0 | +18% | **slower** **behind** |
| r5000 | Push to frame p50 ms | 8.44 | 4.31 | 5.22 | -17% |  |
| r5000_scroll | CPU % | 60.3 | 77.0 | 67.7 | +14% | **slower** **behind** |
| r5000_scroll | Push to frame p50 ms | 8.35 | 3.96 | 4.01 | -1% |  |
| r20000 | CPU % | 56.2 | 75.9 | 67.3 | +13% | **slower** **behind** |
| r20000 | Push to frame p50 ms | 8.38 | 5.43 | 6.54 | -17% |  |

### interaction · nsh-tsx

| Phase | Metric | GPUI Fast | NSH 0.10.1 | NSH before | Change | Flags |
|---|---|---|---|---|---|---|
| startup | Startup to first frame ms | 240.6 | 174.0 | 197.8 | -12% |  |
| select_row | CPU % | 6.14 | 6.61 | 8.99 | -26% |  |
| select_row | Trigger to frame p50 ms | 12.4 | 9.39 | 13.4 | -30% |  |
| switch_tab | CPU % | 4.71 | 19.3 | 22.3 | -13% | **behind** |
| switch_tab | Trigger to frame p50 ms | 19.3 | 54.8 | 91.3 | -40% | **behind** |
| filter_50k | CPU % | 6.45 | 22.9 | 21.1 | +9% | **behind** |
| filter_50k | Trigger to frame p50 ms | 15.7 | 49.2 | 49.0 | +0% | **behind** |
| select_under_load | CPU % | 58.2 | 48.4 | 52.2 | -7% |  |
| select_under_load | Trigger to frame p50 ms | 8.75 | 3.46 | 4.06 | -15% |  |

### interaction · nsh-hybrid

| Phase | Metric | GPUI Fast | NSH 0.10.1 | NSH before | Change | Flags |
|---|---|---|---|---|---|---|
| startup | Startup to first frame ms | 240.6 | 173.1 | 170.4 | +2% |  |
| select_row | CPU % | 6.14 | 6.54 | 8.33 | -21% |  |
| select_row | Trigger to frame p50 ms | 12.4 | 9.68 | 13.8 | -30% |  |
| switch_tab | CPU % | 4.71 | 19.5 | 22.1 | -12% | **behind** |
| switch_tab | Trigger to frame p50 ms | 19.3 | 27.1 | 91.0 | -70% | **behind** |
| filter_50k | CPU % | 6.45 | 20.5 | 17.3 | +18% | **slower** **behind** |
| filter_50k | Trigger to frame p50 ms | 15.7 | 41.9 | 40.4 | +4% | **behind** |
| select_under_load | CPU % | 58.2 | 48.5 | 52.7 | -8% |  |
| select_under_load | Trigger to frame p50 ms | 8.75 | 3.58 | 4.21 | -15% |  |

### interaction · nsh-rust

| Phase | Metric | GPUI Fast | NSH 0.10.1 | NSH before | Change | Flags |
|---|---|---|---|---|---|---|
| startup | Startup to first frame ms | 240.6 | 183.0 | 214.6 | -15% |  |
| select_row | CPU % | 6.14 | 7.27 | 8.10 | -10% | **behind** |
| select_row | Trigger to frame p50 ms | 12.4 | 11.1 | 14.2 | -21% |  |
| switch_tab | CPU % | 4.71 | 20.2 | 21.0 | -4% | **behind** |
| switch_tab | Trigger to frame p50 ms | 19.3 | 57.0 | 81.7 | -30% | **behind** |
| filter_50k | CPU % | 6.45 | 17.7 | 15.2 | +17% | **slower** **behind** |
| filter_50k | Trigger to frame p50 ms | 15.7 | 36.5 | 33.9 | +8% | **behind** |
| select_under_load | CPU % | 58.2 | 41.4 | 46.7 | -11% |  |
| select_under_load | Trigger to frame p50 ms | 8.75 | 2.82 | 3.67 | -23% |  |

