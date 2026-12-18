> **Correction (2026-12-19):** the push to frame and trigger to frame rows in this table are invalid for both NSH builds. The commit-version check compared the apply time with the frame start, but the macOS frame hook's frame starts before it applies the batch, so NSH 0.10.1 counted every update one frame late (select_row: until the next selection, ~208 ms); the previous NSH's patch did not count the first engine commit, so its check compared each update with the previous batch. Both are fixed (`core` compares with the frame end; `nsh-002` counts the first commit); the macOS quotes and interaction runs are to be redone. CPU, memory, startup and draw rows are unaffected.

Cells are the median of the runs. CPU: one core = 100%. Lower is better except fps.
Flags: **slower** = NSH 0.10.1 is >10% worse than the previous NSH; **behind** = NSH 0.10.1 is >10% worse than GPUI Fast.

### quotes · nsh-tsx

| Phase | Metric | GPUI Fast | NSH 0.10.1 | NSH before | Change | Flags |
|---|---|---|---|---|---|---|
| startup | Startup to first frame ms | 242.3 | 201.3 | 197.1 | +2% |  |
| idle | CPU % | 1.23 | 1.05 | 0.84 | +25% |  |
| idle | Push to frame p50 ms | n/a | n/a | n/a | n/a |  |
| r200 | CPU % | 56.1 | 55.2 | 49.7 | +11% | **slower** |
| r200 | Push to frame p50 ms | 8.85 | 13.4 | 4.97 | +170% | **slower** **behind** |
| r1000 | CPU % | 56.1 | 56.9 | 51.1 | +12% | **slower** |
| r1000 | Push to frame p50 ms | 8.69 | 14.0 | 5.03 | +178% | **slower** **behind** |
| r5000 | CPU % | 56.3 | 64.6 | 53.6 | +20% | **slower** **behind** |
| r5000 | Push to frame p50 ms | 9.21 | 14.5 | 5.12 | +183% | **slower** **behind** |
| r5000_scroll | CPU % | 60.0 | 77.4 | 68.5 | +13% | **slower** **behind** |
| r5000_scroll | Push to frame p50 ms | 8.80 | 5.74 | 3.26 | +76% | **slower** |
| r20000 | CPU % | 56.4 | 91.1 | 92.6 | -2% | **behind** |
| r20000 | Push to frame p50 ms | 8.04 | 16.9 | 8.84 | +91% | **slower** **behind** |

### quotes · nsh-hybrid

| Phase | Metric | GPUI Fast | NSH 0.10.1 | NSH before | Change | Flags |
|---|---|---|---|---|---|---|
| startup | Startup to first frame ms | 242.3 | 181.3 | 165.4 | +10% |  |
| idle | CPU % | 1.23 | 0.98 | 0.76 | +28% |  |
| idle | Push to frame p50 ms | n/a | n/a | n/a | n/a |  |
| r200 | CPU % | 56.1 | 55.2 | 49.8 | +11% | **slower** |
| r200 | Push to frame p50 ms | 8.85 | 13.4 | 5.03 | +166% | **slower** **behind** |
| r1000 | CPU % | 56.1 | 57.3 | 51.1 | +12% | **slower** |
| r1000 | Push to frame p50 ms | 8.69 | 13.8 | 5.17 | +168% | **slower** **behind** |
| r5000 | CPU % | 56.3 | 64.8 | 53.8 | +20% | **slower** **behind** |
| r5000 | Push to frame p50 ms | 9.21 | 14.5 | 5.20 | +180% | **slower** **behind** |
| r5000_scroll | CPU % | 60.0 | 77.6 | 69.6 | +11% | **slower** **behind** |
| r5000_scroll | Push to frame p50 ms | 8.80 | 6.08 | 3.14 | +94% | **slower** |
| r20000 | CPU % | 56.4 | 91.2 | 92.7 | -2% | **behind** |
| r20000 | Push to frame p50 ms | 8.04 | 16.9 | 8.77 | +92% | **slower** **behind** |

### quotes · nsh-rust

| Phase | Metric | GPUI Fast | NSH 0.10.1 | NSH before | Change | Flags |
|---|---|---|---|---|---|---|
| startup | Startup to first frame ms | 242.3 | 176.7 | 203.0 | -13% |  |
| idle | CPU % | 1.23 | 0.90 | 0.73 | +22% |  |
| idle | Push to frame p50 ms | n/a | n/a | n/a | n/a |  |
| r200 | CPU % | 56.1 | 55.1 | 49.6 | +11% | **slower** |
| r200 | Push to frame p50 ms | 8.85 | 13.4 | 5.06 | +166% | **slower** **behind** |
| r1000 | CPU % | 56.1 | 56.2 | 49.8 | +13% | **slower** |
| r1000 | Push to frame p50 ms | 8.69 | 14.1 | 5.01 | +182% | **slower** **behind** |
| r5000 | CPU % | 56.3 | 62.4 | 52.6 | +19% | **slower** **behind** |
| r5000 | Push to frame p50 ms | 9.21 | 14.5 | 5.05 | +186% | **slower** **behind** |
| r5000_scroll | CPU % | 60.0 | 75.4 | 67.8 | +11% | **slower** **behind** |
| r5000_scroll | Push to frame p50 ms | 8.80 | 6.05 | 2.58 | +134% | **slower** |
| r20000 | CPU % | 56.4 | 76.0 | 67.3 | +13% | **slower** **behind** |
| r20000 | Push to frame p50 ms | 8.04 | 15.4 | 6.41 | +141% | **slower** **behind** |

### animation · nsh-tsx

| Phase | Metric | GPUI Fast | NSH 0.10.1 | NSH before | Change | Flags |
|---|---|---|---|---|---|---|
| startup | Startup to first frame ms | 235.1 | 171.6 | 204.8 | -16% |  |
| anim_js_200 | CPU % | 27.6 | 61.6 | 46.6 | +32% | **slower** **behind** |
| anim_js_200 | fps | 118.8 | 237.9 | 236.1 | +1% |  |
| anim_js_1000 | CPU % | 66.1 | 57.8 | 57.3 | +1% |  |
| anim_js_1000 | fps | 120.1 | 238.0 | 238.7 | -0% |  |
| anim_native_200 | CPU % | 28.3 | 17.0 | 16.4 | +4% |  |
| anim_native_200 | fps | 119.9 | 120.5 | 120.6 | -0% |  |
| anim_native_1000 | CPU % | 65.7 | 50.3 | 49.3 | +2% |  |
| anim_native_1000 | fps | 120.3 | 119.2 | 119.7 | -0% |  |

### animation · nsh-hybrid

| Phase | Metric | GPUI Fast | NSH 0.10.1 | NSH before | Change | Flags |
|---|---|---|---|---|---|---|
| startup | Startup to first frame ms | 235.1 | 174.0 | 166.7 | +4% |  |
| anim_js_200 | CPU % | 27.6 | 60.4 | 46.7 | +29% | **slower** **behind** |
| anim_js_200 | fps | 118.8 | 237.4 | 237.9 | -0% |  |
| anim_js_1000 | CPU % | 66.1 | 57.9 | 57.2 | +1% |  |
| anim_js_1000 | fps | 120.1 | 238.1 | 238.7 | -0% |  |
| anim_native_200 | CPU % | 28.3 | 17.5 | 15.2 | +15% | **slower** |
| anim_native_200 | fps | 119.9 | 121.0 | 120.0 | +1% |  |
| anim_native_1000 | CPU % | 65.7 | 50.1 | 48.8 | +3% |  |
| anim_native_1000 | fps | 120.3 | 119.3 | 119.7 | -0% |  |

### animation · nsh-rust

| Phase | Metric | GPUI Fast | NSH 0.10.1 | NSH before | Change | Flags |
|---|---|---|---|---|---|---|
| startup | Startup to first frame ms | 235.1 | 175.9 | 219.7 | -20% |  |
| anim_js_200 | CPU % | 27.6 | 53.7 | 48.8 | +10% | **slower** **behind** |
| anim_js_200 | fps | 118.8 | 227.9 | 233.7 | -2% |  |
| anim_js_1000 | CPU % | 66.1 | 58.8 | 58.1 | +1% |  |
| anim_js_1000 | fps | 120.1 | 238.6 | 238.5 | +0% |  |
| anim_native_200 | CPU % | 28.3 | 16.5 | 15.9 | +4% |  |
| anim_native_200 | fps | 119.9 | 120.3 | 120.3 | -0% |  |
| anim_native_1000 | CPU % | 65.7 | 50.5 | 49.0 | +3% |  |
| anim_native_1000 | fps | 120.3 | 119.6 | 119.5 | +0% |  |

### interaction · nsh-tsx

| Phase | Metric | GPUI Fast | NSH 0.10.1 | NSH before | Change | Flags |
|---|---|---|---|---|---|---|
| startup | Startup to first frame ms | 224.8 | 170.0 | 199.8 | -15% |  |
| select_row | CPU % | 6.12 | 6.62 | 8.67 | -24% |  |
| select_row | Trigger to frame p50 ms | 12.1 | 217.7 | 13.6 | +1502% | **slower** **behind** |
| switch_tab | CPU % | 4.74 | 19.5 | 22.5 | -13% | **behind** |
| switch_tab | Trigger to frame p50 ms | 17.3 | 70.4 | 69.3 | +2% | **behind** |
| filter_50k | CPU % | 6.47 | 23.1 | 20.9 | +11% | **slower** **behind** |
| filter_50k | Trigger to frame p50 ms | 15.4 | 51.2 | 48.5 | +6% | **behind** |
| select_under_load | CPU % | 57.8 | 46.5 | 51.9 | -10% |  |
| select_under_load | Trigger to frame p50 ms | 8.56 | 13.0 | 4.06 | +220% | **slower** **behind** |

### interaction · nsh-hybrid

| Phase | Metric | GPUI Fast | NSH 0.10.1 | NSH before | Change | Flags |
|---|---|---|---|---|---|---|
| startup | Startup to first frame ms | 224.8 | 172.4 | 162.6 | +6% |  |
| select_row | CPU % | 6.12 | 6.75 | 8.21 | -18% | **behind** |
| select_row | Trigger to frame p50 ms | 12.1 | 217.7 | 13.9 | +1467% | **slower** **behind** |
| switch_tab | CPU % | 4.74 | 19.6 | 22.3 | -12% | **behind** |
| switch_tab | Trigger to frame p50 ms | 17.3 | 71.1 | 86.7 | -18% | **behind** |
| filter_50k | CPU % | 6.47 | 20.5 | 17.5 | +17% | **slower** **behind** |
| filter_50k | Trigger to frame p50 ms | 15.4 | 44.2 | 40.6 | +9% | **behind** |
| select_under_load | CPU % | 57.8 | 48.1 | 52.8 | -9% |  |
| select_under_load | Trigger to frame p50 ms | 8.56 | 13.2 | 4.17 | +217% | **slower** **behind** |

### interaction · nsh-rust

| Phase | Metric | GPUI Fast | NSH 0.10.1 | NSH before | Change | Flags |
|---|---|---|---|---|---|---|
| startup | Startup to first frame ms | 224.8 | 176.8 | 209.4 | -16% |  |
| select_row | CPU % | 6.12 | 7.19 | 8.08 | -11% | **behind** |
| select_row | Trigger to frame p50 ms | 12.1 | 218.8 | 13.9 | +1474% | **slower** **behind** |
| switch_tab | CPU % | 4.74 | 20.7 | 21.0 | -2% | **behind** |
| switch_tab | Trigger to frame p50 ms | 17.3 | 56.7 | 81.0 | -30% | **behind** |
| filter_50k | CPU % | 6.47 | 17.6 | 15.1 | +17% | **slower** **behind** |
| filter_50k | Trigger to frame p50 ms | 15.4 | 38.5 | 34.4 | +12% | **slower** **behind** |
| select_under_load | CPU % | 57.8 | 39.8 | 45.3 | -12% |  |
| select_under_load | Trigger to frame p50 ms | 8.56 | 12.4 | 3.68 | +238% | **slower** **behind** |

### compute · nsh-tsx

| Phase | Metric | GPUI Fast | NSH 0.10.1 | NSH before | Change | Flags |
|---|---|---|---|---|---|---|
| startup | Startup to first frame ms | 236.3 | 166.8 | 202.0 | -17% |  |
| compute_100k | CPU % | 7.72 | 21.9 | 21.1 | +4% | **behind** |
| compute_100k | agg_100k p50 ms | 0.82 | 27.3 | 30.8 | -11% | **behind** |
| compute_100k | ema_100k p50 ms | 1.03 | 30.8 | 29.9 | +3% | **behind** |
| compute_100k | json_5mb p50 ms | 65.4 | 76.5 | 76.4 | +0% | **behind** |
| compute_100k | sort_100k p50 ms | 15.5 | 116.3 | 104.4 | +11% | **slower** **behind** |
| compute_under_load | CPU % | 56.5 | 57.0 | 50.4 | +13% | **slower** |
| compute_under_load | agg_100k p50 ms | 0.65 | 18.1 | 18.4 | -1% | **behind** |
| compute_under_load | ema_100k p50 ms | n/a | 30.3 | 13.6 | +122% | **slower** |

### compute · nsh-hybrid

| Phase | Metric | GPUI Fast | NSH 0.10.1 | NSH before | Change | Flags |
|---|---|---|---|---|---|---|
| startup | Startup to first frame ms | 236.3 | 177.3 | 168.5 | +5% |  |
| compute_100k | CPU % | 7.72 | 7.56 | 7.27 | +4% |  |
| compute_100k | agg_100k p50 ms | 0.82 | 0.83 | 0.80 | +4% |  |
| compute_100k | ema_100k p50 ms | 1.03 | 1.04 | 1.04 | +0% |  |
| compute_100k | json_5mb p50 ms | 65.4 | 66.2 | 65.3 | +1% |  |
| compute_100k | sort_100k p50 ms | 15.5 | 15.0 | 15.5 | -3% |  |
| compute_under_load | CPU % | 56.5 | 57.5 | 51.6 | +11% | **slower** |
| compute_under_load | agg_100k p50 ms | 0.65 | 0.44 | 0.58 | -25% |  |

### compute · nsh-rust

| Phase | Metric | GPUI Fast | NSH 0.10.1 | NSH before | Change | Flags |
|---|---|---|---|---|---|---|
| startup | Startup to first frame ms | 236.3 | 173.3 | 162.0 | +7% |  |
| compute_100k | CPU % | 7.72 | 7.69 | 7.58 | +1% |  |
| compute_100k | agg_100k p50 ms | 0.82 | 0.81 | 0.81 | +0% |  |
| compute_100k | ema_100k p50 ms | 1.03 | 1.03 | 1.03 | -0% |  |
| compute_100k | json_5mb p50 ms | 65.4 | 65.8 | 65.7 | +0% |  |
| compute_100k | sort_100k p50 ms | 15.5 | 15.4 | 15.4 | -0% |  |
| compute_under_load | CPU % | 56.5 | 56.5 | 50.6 | +12% | **slower** |
| compute_under_load | agg_100k p50 ms | 0.65 | 0.45 | 0.60 | -25% |  |
| compute_under_load | ema_100k p50 ms | n/a | 0.63 | n/a | n/a |  |

