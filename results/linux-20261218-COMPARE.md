Cells are the median of the runs. CPU: one core = 100%. Lower is better except fps.
Flags: **slower** = NSH 0.10.1 is >10% worse than the previous NSH; **behind** = NSH 0.10.1 is >10% worse than GPUI Fast.

### quotes · nsh-tsx

| Phase | Metric | GPUI Fast | NSH 0.10.1 | NSH before | Change | Flags |
|---|---|---|---|---|---|---|
| startup | Startup to first frame ms | 145.7 | 58.8 | 51.3 | +15% | **slower** |
| idle | CPU % | 0.52 | 0.49 | 0.48 | +2% |  |
| idle | Push to frame p50 ms | n/a | n/a | n/a | n/a |  |
| r200 | CPU % | 3.70 | 16.0 | 23.5 | -32% | **behind** |
| r200 | Push to frame p50 ms | 1830.4 | 9.46 | 9.57 | -1% |  |
| r1000 | CPU % | 11.4 | 23.1 | 28.7 | -20% | **behind** |
| r1000 | Push to frame p50 ms | 20.2 | 9.81 | 10.1 | -2% |  |
| r5000 | CPU % | 12.2 | 36.7 | 43.6 | -16% | **behind** |
| r5000 | Push to frame p50 ms | 19.7 | 10.9 | 10.8 | +1% |  |
| r5000_scroll | CPU % | 12.8 | 41.0 | 53.4 | -23% | **behind** |
| r5000_scroll | Push to frame p50 ms | 19.9 | 11.3 | 11.0 | +2% |  |
| r20000 | CPU % | 14.1 | 73.2 | 75.5 | -3% | **behind** |
| r20000 | Push to frame p50 ms | 20.5 | 15.0 | 11.4 | +31% | **slower** |

### quotes · nsh-hybrid

| Phase | Metric | GPUI Fast | NSH 0.10.1 | NSH before | Change | Flags |
|---|---|---|---|---|---|---|
| startup | Startup to first frame ms | 145.7 | 64.9 | 58.0 | +12% | **slower** |
| idle | CPU % | 0.52 | 0.49 | 0.42 | +14% |  |
| idle | Push to frame p50 ms | n/a | n/a | n/a | n/a |  |
| r200 | CPU % | 3.70 | 16.6 | 22.8 | -27% | **behind** |
| r200 | Push to frame p50 ms | 1830.4 | 9.91 | 10.9 | -9% |  |
| r1000 | CPU % | 11.4 | 22.4 | 26.3 | -15% | **behind** |
| r1000 | Push to frame p50 ms | 20.2 | 10.3 | 10.8 | -5% |  |
| r5000 | CPU % | 12.2 | 36.5 | 39.6 | -8% | **behind** |
| r5000 | Push to frame p50 ms | 19.7 | 11.0 | 11.4 | -4% |  |
| r5000_scroll | CPU % | 12.8 | 39.1 | 45.4 | -14% | **behind** |
| r5000_scroll | Push to frame p50 ms | 19.9 | 11.1 | 11.9 | -7% |  |
| r20000 | CPU % | 14.1 | 74.4 | 81.2 | -8% | **behind** |
| r20000 | Push to frame p50 ms | 20.5 | 14.6 | 12.5 | +16% | **slower** |

### quotes · nsh-rust

| Phase | Metric | GPUI Fast | NSH 0.10.1 | NSH before | Change | Flags |
|---|---|---|---|---|---|---|
| startup | Startup to first frame ms | 145.7 | 69.5 | 60.9 | +14% | **slower** |
| idle | CPU % | 0.52 | 0.45 | 0.39 | +15% |  |
| idle | Push to frame p50 ms | n/a | n/a | n/a | n/a |  |
| r200 | CPU % | 3.70 | 14.5 | 18.3 | -21% | **behind** |
| r200 | Push to frame p50 ms | 1830.4 | 8.85 | 10.2 | -13% |  |
| r1000 | CPU % | 11.4 | 20.4 | 19.6 | +4% | **behind** |
| r1000 | Push to frame p50 ms | 20.2 | 9.23 | 10.2 | -9% |  |
| r5000 | CPU % | 12.2 | 33.9 | 31.2 | +9% | **behind** |
| r5000 | Push to frame p50 ms | 19.7 | 13.0 | 11.0 | +18% | **slower** |
| r5000_scroll | CPU % | 12.8 | 39.4 | 45.1 | -13% | **behind** |
| r5000_scroll | Push to frame p50 ms | 19.9 | 13.3 | 11.6 | +15% | **slower** |
| r20000 | CPU % | 14.1 | 65.4 | 93.6 | -30% | **behind** |
| r20000 | Push to frame p50 ms | 20.5 | 14.1 | 12.3 | +15% | **slower** |

### animation · nsh-tsx

| Phase | Metric | GPUI Fast | NSH 0.10.1 | NSH before | Change | Flags |
|---|---|---|---|---|---|---|
| startup | Startup to first frame ms | 142.1 | 59.4 | 59.7 | -1% |  |
| anim_js_200 | CPU % | 4.05 | 9.08 | 8.49 | +7% | **behind** |
| anim_js_200 | fps | 29.9 | 59.3 | 59.8 | -1% |  |
| anim_js_1000 | CPU % | 8.20 | 31.1 | 32.2 | -3% | **behind** |
| anim_js_1000 | fps | 30.0 | 59.7 | 59.8 | -0% |  |
| anim_native_200 | CPU % | 4.25 | 5.67 | 5.31 | +7% | **behind** |
| anim_native_200 | fps | 30.0 | 60.1 | 60.1 | -0% |  |
| anim_native_1000 | CPU % | 8.23 | 14.9 | 15.1 | -1% | **behind** |
| anim_native_1000 | fps | 30.0 | 60.1 | 60.1 | -0% |  |

### animation · nsh-hybrid

| Phase | Metric | GPUI Fast | NSH 0.10.1 | NSH before | Change | Flags |
|---|---|---|---|---|---|---|
| startup | Startup to first frame ms | 142.1 | 64.8 | 62.9 | +3% |  |
| anim_js_200 | CPU % | 4.05 | 10.8 | 8.52 | +26% | **slower** **behind** |
| anim_js_200 | fps | 29.9 | 59.6 | 59.6 | -0% |  |
| anim_js_1000 | CPU % | 8.20 | 37.3 | 31.3 | +19% | **slower** **behind** |
| anim_js_1000 | fps | 30.0 | 59.8 | 59.8 | -0% |  |
| anim_native_200 | CPU % | 4.25 | 4.49 | 4.54 | -1% |  |
| anim_native_200 | fps | 30.0 | 60.1 | 60.2 | -0% |  |
| anim_native_1000 | CPU % | 8.23 | 13.7 | 13.2 | +4% | **behind** |
| anim_native_1000 | fps | 30.0 | 60.1 | 59.8 | +1% |  |

### animation · nsh-rust

| Phase | Metric | GPUI Fast | NSH 0.10.1 | NSH before | Change | Flags |
|---|---|---|---|---|---|---|
| startup | Startup to first frame ms | 142.1 | 57.7 | 56.7 | +2% |  |
| anim_js_200 | CPU % | 4.05 | 8.54 | 7.26 | +18% | **slower** **behind** |
| anim_js_200 | fps | 29.9 | 59.6 | 59.5 | +0% |  |
| anim_js_1000 | CPU % | 8.20 | 40.6 | 30.5 | +33% | **slower** **behind** |
| anim_js_1000 | fps | 30.0 | 59.8 | 59.8 | -0% |  |
| anim_native_200 | CPU % | 4.25 | 5.27 | 4.80 | +10% | **behind** |
| anim_native_200 | fps | 30.0 | 60.1 | 60.1 | +0% |  |
| anim_native_1000 | CPU % | 8.23 | 13.2 | 14.1 | -7% | **behind** |
| anim_native_1000 | fps | 30.0 | 60.0 | 59.9 | +0% |  |

### interaction · nsh-tsx

| Phase | Metric | GPUI Fast | NSH 0.10.1 | NSH before | Change | Flags |
|---|---|---|---|---|---|---|
| startup | Startup to first frame ms | 120.9 | 65.1 | 62.2 | +5% |  |
| select_row | CPU % | 2.12 | 2.28 | 2.59 | -12% |  |
| select_row | Trigger to frame p50 ms | 1.92 | 3.48 | 3.37 | +3% | **behind** |
| switch_tab | CPU % | 1.61 | 5.72 | 6.15 | -7% | **behind** |
| switch_tab | Trigger to frame p50 ms | 2.60 | 10.8 | 26.6 | -59% | **behind** |
| filter_50k | CPU % | 2.06 | 7.22 | 7.07 | +2% | **behind** |
| filter_50k | Trigger to frame p50 ms | 2.71 | 15.5 | 15.8 | -2% | **behind** |
| select_under_load | CPU % | 9.02 | 13.3 | 13.9 | -4% | **behind** |
| select_under_load | Trigger to frame p50 ms | 18.9 | 10.7 | 10.3 | +3% |  |

### interaction · nsh-hybrid

| Phase | Metric | GPUI Fast | NSH 0.10.1 | NSH before | Change | Flags |
|---|---|---|---|---|---|---|
| startup | Startup to first frame ms | 120.9 | 73.9 | 55.7 | +33% | **slower** |
| select_row | CPU % | 2.12 | 2.17 | 2.34 | -7% |  |
| select_row | Trigger to frame p50 ms | 1.92 | 3.51 | 3.46 | +2% | **behind** |
| switch_tab | CPU % | 1.61 | 5.84 | 5.45 | +7% | **behind** |
| switch_tab | Trigger to frame p50 ms | 2.60 | 27.0 | 26.3 | +3% | **behind** |
| filter_50k | CPU % | 2.06 | 5.73 | 4.88 | +17% | **slower** **behind** |
| filter_50k | Trigger to frame p50 ms | 2.71 | 11.5 | 10.8 | +7% | **behind** |
| select_under_load | CPU % | 9.02 | 14.3 | 14.2 | +1% | **behind** |
| select_under_load | Trigger to frame p50 ms | 18.9 | 8.75 | 10.3 | -15% |  |

### interaction · nsh-rust

| Phase | Metric | GPUI Fast | NSH 0.10.1 | NSH before | Change | Flags |
|---|---|---|---|---|---|---|
| startup | Startup to first frame ms | 120.9 | 67.4 | 62.9 | +7% |  |
| select_row | CPU % | 2.12 | 2.49 | 2.02 | +23% |  |
| select_row | Trigger to frame p50 ms | 1.92 | 3.85 | 3.25 | +18% | **slower** **behind** |
| switch_tab | CPU % | 1.61 | 5.36 | 5.39 | -1% | **behind** |
| switch_tab | Trigger to frame p50 ms | 2.60 | 25.3 | 28.1 | -10% | **behind** |
| filter_50k | CPU % | 2.06 | 5.56 | 5.16 | +8% | **behind** |
| filter_50k | Trigger to frame p50 ms | 2.71 | 12.7 | 11.9 | +6% | **behind** |
| select_under_load | CPU % | 9.02 | 11.6 | 11.6 | -0% | **behind** |
| select_under_load | Trigger to frame p50 ms | 18.9 | 9.57 | 8.72 | +10% |  |

### compute · nsh-tsx

| Phase | Metric | GPUI Fast | NSH 0.10.1 | NSH before | Change | Flags |
|---|---|---|---|---|---|---|
| startup | Startup to first frame ms | 135.1 | 61.7 | 50.2 | +23% | **slower** |
| compute_100k | CPU % | 4.80 | 13.8 | 10.9 | +27% | **slower** **behind** |
| compute_100k | agg_100k p50 ms | 0.59 | 7.06 | 7.58 | -7% | **behind** |
| compute_100k | ema_100k p50 ms | 0.20 | 4.66 | 5.64 | -17% | **behind** |
| compute_100k | json_5mb p50 ms | 48.4 | 37.2 | 38.2 | -3% |  |
| compute_100k | sort_100k p50 ms | 4.31 | 107.1 | 63.1 | +70% | **slower** **behind** |
| compute_under_load | CPU % | 10.3 | 22.6 | 26.8 | -16% | **behind** |
| compute_under_load | agg_100k p50 ms | 0.56 | 9.09 | 7.96 | +14% | **slower** **behind** |

### compute · nsh-hybrid

| Phase | Metric | GPUI Fast | NSH 0.10.1 | NSH before | Change | Flags |
|---|---|---|---|---|---|---|
| startup | Startup to first frame ms | 135.1 | 65.0 | 61.8 | +5% |  |
| compute_100k | CPU % | 4.80 | 5.18 | 4.94 | +5% |  |
| compute_100k | agg_100k p50 ms | 0.59 | 0.59 | 0.62 | -4% |  |
| compute_100k | ema_100k p50 ms | 0.20 | 0.17 | 0.25 | -31% |  |
| compute_100k | json_5mb p50 ms | 48.4 | 52.2 | 51.6 | +1% |  |
| compute_100k | sort_100k p50 ms | 4.31 | 4.47 | 4.27 | +5% |  |
| compute_under_load | CPU % | 10.3 | 22.6 | 23.5 | -4% | **behind** |
| compute_under_load | agg_100k p50 ms | 0.56 | 0.60 | 0.62 | -4% |  |
| compute_under_load | ema_100k p50 ms | n/a | 0.17 | n/a | n/a |  |

### compute · nsh-rust

| Phase | Metric | GPUI Fast | NSH 0.10.1 | NSH before | Change | Flags |
|---|---|---|---|---|---|---|
| startup | Startup to first frame ms | 135.1 | 70.5 | 59.4 | +19% | **slower** |
| compute_100k | CPU % | 4.80 | 5.26 | 4.91 | +7% |  |
| compute_100k | agg_100k p50 ms | 0.59 | 0.57 | 0.58 | -3% |  |
| compute_100k | ema_100k p50 ms | 0.20 | 0.17 | 0.21 | -20% |  |
| compute_100k | json_5mb p50 ms | 48.4 | 51.8 | 50.9 | +2% |  |
| compute_100k | sort_100k p50 ms | 4.31 | 4.06 | 4.15 | -2% |  |
| compute_under_load | CPU % | 10.3 | 17.9 | 20.6 | -13% | **behind** |
| compute_under_load | agg_100k p50 ms | 0.56 | 0.56 | 0.58 | -4% |  |

