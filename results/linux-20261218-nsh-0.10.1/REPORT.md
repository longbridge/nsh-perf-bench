# NSH performance benchmark results (20261218-213214)

With several runs each cell is the median of the per-run statistics; with one run it is that run's value. CPU: one core = 100%.

Latency is from the update (or trigger) to the end of the first frame drawn after it, not physical scan-out. "verified" only counts a frame once the main thread has applied the commit carrying the update (NSH hosts); late frames only cover the work of the frames that were collected.

Implementations: `nsh-*` run on the platform's native NSH backend (Linux: GTK 4, macOS: AppKit, Windows: Win32 + Direct2D); `nsh-*-gpui` on nsh-platform-gpui; `rust-gpui` is plain gpui-kit on gpui-fast 0.1.10. In the quotes scenario fps reflects how often each implementation redraws, not its throughput: compare CPU.

Memory sampling is not implemented here; the 0 in the raw JSON is a placeholder and is shown as n/a.

## Scenario: animation (1 run each)

| Phase / metric | nsh-hybrid | nsh-rust | nsh-tsx | rust-gpui |
|---|---|---|---|---|
| Startup to first frame ms | 65 | 58 | 59 | 142 |
| Peak memory MB | n/a | n/a | n/a | n/a |
| **anim_js_200** |  |  |  |  |
| fps | 59.6 | 59.6 | 59.3 | 29.9 |
| CPU % | 10.8 | 8.5 | 9.1 | 4.1 |
| Top threads CPU % | nsh-engine 6.0, bench-nsh 4.8 | nsh-engine 5.1, bench-nsh 3.5 | nsh-engine 5.1, bench-nsh 3.9 | bench-rust 3.8, Timer 0.2 |
| Memory MB | n/a | n/a | n/a | n/a |
| Draw p50 / p99 ms | 0.62 / 0.71 | 0.40 / 0.56 | 0.49 / 0.63 | 0.49 / 0.60 |
| Frame work p50 / p99 ms | 0.62 / 0.72 | 0.40 / 0.57 | 0.49 / 0.63 | 0.53 / 0.72 |
| Push to frame p50 / p99 ms | no samples | no samples | no samples | no samples |
| Push to frame (verified) p50 / p99 ms | no samples | no samples | no samples | no samples |
| Late frames | 0 | 0 | 0 | 0 |
| **anim_js_1000** |  |  |  |  |
| fps | 59.8 | 59.8 | 59.7 | 30.0 |
| CPU % | 37.3 | 40.6 | 31.1 | 8.2 |
| Top threads CPU % | nsh-engine 23.0, bench-nsh 14.2 | nsh-engine 28.6, bench-nsh 11.9 | nsh-engine 20.9, bench-nsh 10.3 | bench-rust 8.0, Timer 0.2 |
| Memory MB | n/a | n/a | n/a | n/a |
| Draw p50 / p99 ms | 1.76 / 2.38 | 1.43 / 1.93 | 1.25 / 1.71 | 1.63 / 2.11 |
| Frame work p50 / p99 ms | 1.76 / 2.39 | 1.43 / 1.94 | 1.25 / 1.72 | 1.72 / 2.13 |
| Push to frame p50 / p99 ms | no samples | no samples | no samples | no samples |
| Push to frame (verified) p50 / p99 ms | no samples | no samples | no samples | no samples |
| Late frames | 0 | 0 | 0 | 0 |
| **anim_native_200** |  |  |  |  |
| fps | 60.1 | 60.1 | 60.1 | 30.0 |
| CPU % | 4.5 | 5.3 | 5.7 | 4.2 |
| Top threads CPU % | bench-nsh 4.1, nsh-engine 0.5 | bench-nsh 4.7, nsh-engine 0.5 | bench-nsh 5.1, nsh-engine 0.6 | bench-rust 4.0, Timer 0.1 |
| Memory MB | n/a | n/a | n/a | n/a |
| Draw p50 / p99 ms | 0.51 / 1.15 | 0.71 / 0.97 | 0.73 / 1.24 | 0.49 / 0.59 |
| Frame work p50 / p99 ms | 0.51 / 1.15 | 0.71 / 0.97 | 0.73 / 1.24 | 0.51 / 0.72 |
| Push to frame p50 / p99 ms | no samples | no samples | no samples | no samples |
| Push to frame (verified) p50 / p99 ms | no samples | no samples | no samples | no samples |
| Late frames | 0 | 0 | 0 | 0 |
| **anim_native_1000** |  |  |  |  |
| fps | 60.1 | 60.0 | 60.1 | 30.0 |
| CPU % | 13.7 | 13.2 | 14.9 | 8.2 |
| Top threads CPU % | bench-nsh 13.1, nsh-engine 0.6 | bench-nsh 12.8, nsh-engine 0.5 | bench-nsh 14.3, nsh-engine 0.5 | bench-rust 8.0, Timer 0.2 |
| Memory MB | n/a | n/a | n/a | n/a |
| Draw p50 / p99 ms | 1.65 / 3.87 | 1.95 / 3.18 | 2.40 / 3.44 | 1.64 / 2.05 |
| Frame work p50 / p99 ms | 1.65 / 3.87 | 1.95 / 3.18 | 2.40 / 3.44 | 1.72 / 2.11 |
| Push to frame p50 / p99 ms | no samples | no samples | no samples | no samples |
| Push to frame (verified) p50 / p99 ms | no samples | no samples | no samples | no samples |
| Late frames | 0 | 0 | 0 | 0 |
| **cooldown** |  |  |  |  |
| fps | 11.3 | 12.0 | 12.7 | 0.7 |
| CPU % | 3.1 | 3.1 | 3.1 | 0.9 |
| Top threads CPU % | nsh-engine 1.7, bench-nsh 1.3 | nsh-engine 1.7, bench-nsh 1.0 | nsh-engine 2.0, bench-nsh 1.0 | bench-rust 1.0, Timer 0.3 |
| Memory MB | n/a | n/a | n/a | n/a |
| Draw p50 / p99 ms | 0.23 / 4.72 | 0.23 / 3.19 | 0.24 / 4.02 | 2.53 / 2.53 |
| Frame work p50 / p99 ms | 0.23 / 4.72 | 0.24 / 3.20 | 0.24 / 4.02 | 2.53 / 2.53 |
| Push to frame p50 / p99 ms | no samples | no samples | no samples | no samples |
| Push to frame (verified) p50 / p99 ms | no samples | no samples | no samples | no samples |
| Late frames | 0 | 0 | 0 | 0 |

## Scenario: compute (1 run each)

| Phase / metric | nsh-hybrid | nsh-rust | nsh-tsx | rust-gpui |
|---|---|---|---|---|
| Startup to first frame ms | 65 | 71 | 62 | 135 |
| Peak memory MB | n/a | n/a | n/a | n/a |
| **compute_100k** |  |  |  |  |
| fps | 0.1 | 0.1 | 0.1 | 0.0 |
| CPU % | 5.2 | 5.3 | 13.8 | 4.8 |
| Top threads CPU % | nsh-engine 5.1, bench-nsh 0.1 | nsh-engine 5.1, bench-nsh 0.1 | nsh-engine 13.7, bench-nsh 0.1 | bench-rust 4.5, Timer 0.2 |
| Memory MB | n/a | n/a | n/a | n/a |
| Draw p50 / p99 ms | 1.93 / 1.93 | 1.91 / 1.91 | 1.42 / 1.42 | 0.00 / 0.00 |
| Frame work p50 / p99 ms | 1.93 / 1.93 | 1.92 / 1.92 | 1.42 / 1.42 | 0.00 / 0.00 |
| Push to frame p50 / p99 ms | no samples | no samples | no samples | no samples |
| Push to frame (verified) p50 / p99 ms | no samples | no samples | no samples | no samples |
| Late frames | 0 | 0 | 0 | 0 |
| Compute agg_100k p50 / p95 ms | 0.59 / 0.64 | 0.57 / 0.60 | 7.06 / 7.49 | 0.59 / 0.61 |
| Compute ema_100k p50 / p95 ms | 0.17 / 0.26 | 0.17 / 0.21 | 4.66 / 7.54 | 0.20 / 0.26 |
| Compute json_5mb p50 / p95 ms | 52.22 / 54.82 | 51.85 / 52.75 | 37.19 / 43.60 | 48.37 / 49.11 |
| Compute sort_100k p50 / p95 ms | 4.47 / 4.74 | 4.06 / 4.74 | 107.10 / 119.93 | 4.31 / 4.71 |
| **compute_under_load** |  |  |  |  |
| fps | 59.8 | 59.8 | 59.8 | 30.0 |
| CPU % | 22.6 | 17.9 | 22.6 | 10.3 |
| Top threads CPU % | nsh-engine 11.6, bench-nsh 11.1 | nsh-engine 9.1, bench-nsh 8.6 | nsh-engine 13.5, bench-nsh 9.2 | bench-rust 10.1, Timer 0.2 |
| Memory MB | n/a | n/a | n/a | n/a |
| Draw p50 / p99 ms | 1.29 / 2.77 | 1.07 / 2.45 | 1.11 / 2.52 | 2.31 / 3.14 |
| Frame work p50 / p99 ms | 1.29 / 2.77 | 1.07 / 2.45 | 1.11 / 2.52 | 2.38 / 3.23 |
| Push to frame p50 / p99 ms | 10.0 / 18.1 | 10.8 / 18.4 | 10.4 / 19.3 | 17.9 / 34.2 |
| Push to frame (verified) p50 / p99 ms | 10.0 / 18.1 | 10.8 / 18.5 | 10.4 / 19.3 | 17.9 / 34.2 |
| Late frames | 0 | 0 | 0 | 0 |
| Compute agg_100k p50 / p95 ms | 0.60 / 1.07 | 0.56 / 0.86 | 9.09 / 9.46 | 0.56 / 0.70 |
| Compute ema_100k p50 / p95 ms | 0.17 / 0.17 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 |
| **cooldown** |  |  |  |  |
| fps | 3.0 | 3.3 | 3.0 | 5.0 |
| CPU % | 0.9 | 0.8 | 0.9 | 2.1 |
| Top threads CPU % | bench-nsh 0.7, nsh-engine 0.7 | bench-nsh 0.7, nsh-engine 0.3 | nsh-engine 0.7 | bench-rust 2.0 |
| Memory MB | n/a | n/a | n/a | n/a |
| Draw p50 / p99 ms | 0.92 / 1.25 | 1.01 / 1.27 | 0.93 / 2.37 | 2.42 / 2.54 |
| Frame work p50 / p99 ms | 0.92 / 1.25 | 1.02 / 1.27 | 0.93 / 2.37 | 2.42 / 2.64 |
| Push to frame p50 / p99 ms | no samples | no samples | no samples | no samples |
| Push to frame (verified) p50 / p99 ms | no samples | no samples | no samples | no samples |
| Late frames | 0 | 0 | 0 | 0 |

## Scenario: interaction (1 run each)

| Phase / metric | nsh-hybrid | nsh-rust | nsh-tsx | rust-gpui |
|---|---|---|---|---|
| Startup to first frame ms | 74 | 67 | 65 | 121 |
| Peak memory MB | n/a | n/a | n/a | n/a |
| **select_row** |  |  |  |  |
| fps | 4.9 | 4.9 | 4.7 | 4.9 |
| CPU % | 2.2 | 2.5 | 2.3 | 2.1 |
| Top threads CPU % | nsh-engine 1.4, bench-nsh 0.8 | nsh-engine 1.6, bench-nsh 0.8 | nsh-engine 1.6, bench-nsh 0.9 | bench-rust 1.9, Timer 0.2 |
| Memory MB | n/a | n/a | n/a | n/a |
| Draw p50 / p99 ms | 1.27 / 2.77 | 1.30 / 2.87 | 1.13 / 2.82 | 1.88 / 3.68 |
| Frame work p50 / p99 ms | 1.28 / 2.77 | 1.30 / 2.87 | 1.13 / 2.82 | 1.89 / 3.69 |
| Trigger to frame p50 / p99 ms | 3.5 / 5.1 | 3.8 / 5.1 | 3.5 / 6.8 | 1.9 / 3.7 |
| Trigger to frame (verified) p50 / p99 ms | 3.5 / 17.7 | 3.9 / 9.6 | 3.5 / 6.8 | 1.9 / 3.7 |
| Late frames | 0 | 0 | 0 | 0 |
| **switch_tab** |  |  |  |  |
| fps | 2.5 | 2.5 | 2.6 | 2.5 |
| CPU % | 5.8 | 5.4 | 5.7 | 1.6 |
| Top threads CPU % | nsh-engine 3.6, bench-nsh 2.3 | nsh-engine 3.1, bench-nsh 2.3 | nsh-engine 3.8, bench-nsh 1.9 | bench-rust 1.3, Timer 0.3 |
| Memory MB | n/a | n/a | n/a | n/a |
| Draw p50 / p99 ms | 4.10 / 6.10 | 4.15 / 5.52 | 2.94 / 4.13 | 2.58 / 5.43 |
| Frame work p50 / p99 ms | 4.10 / 6.10 | 4.15 / 5.53 | 2.94 / 4.13 | 2.59 / 5.43 |
| Trigger to frame p50 / p99 ms | 27.0 / 29.2 | 25.3 / 27.1 | 10.8 / 27.3 | 2.6 / 5.5 |
| Trigger to frame (verified) p50 / p99 ms | 27.0 / 29.2 | 25.3 / 27.1 | 10.8 / 27.3 | 2.6 / 5.5 |
| Late frames | 0 | 0 | 0 | 0 |
| **filter_50k** |  |  |  |  |
| fps | 9.5 | 5.6 | 9.2 | 3.8 |
| CPU % | 5.7 | 5.6 | 7.2 | 2.1 |
| Top threads CPU % | nsh-engine 4.1, bench-nsh 1.5 | nsh-engine 4.0, bench-nsh 1.4 | nsh-engine 5.8, bench-nsh 1.4 | bench-rust 1.8, Timer 0.3 |
| Memory MB | n/a | n/a | n/a | n/a |
| Draw p50 / p99 ms | 0.37 / 2.89 | 2.05 / 3.23 | 0.32 / 2.22 | 1.59 / 2.74 |
| Frame work p50 / p99 ms | 0.37 / 2.89 | 2.06 / 3.23 | 0.32 / 2.22 | 1.60 / 2.75 |
| Trigger to frame p50 / p99 ms | 11.5 / 13.4 | 12.7 / 13.6 | 15.5 / 31.2 | 2.7 / 4.4 |
| Trigger to frame (verified) p50 / p99 ms | 11.5 / 13.4 | 12.7 / 23.3 | 15.5 / 31.2 | 2.7 / 4.4 |
| Late frames | 0 | 0 | 0 | 0 |
| **select_under_load** |  |  |  |  |
| fps | 60.0 | 60.0 | 59.9 | 30.0 |
| CPU % | 14.3 | 11.6 | 13.3 | 9.0 |
| Top threads CPU % | nsh-engine 8.2, bench-nsh 6.1 | nsh-engine 6.5, bench-nsh 5.2 | nsh-engine 7.8, bench-nsh 5.5 | bench-rust 8.7, Timer 0.2 |
| Memory MB | n/a | n/a | n/a | n/a |
| Draw p50 / p99 ms | 0.62 / 1.87 | 0.56 / 1.71 | 0.60 / 1.53 | 1.93 / 2.59 |
| Frame work p50 / p99 ms | 0.62 / 1.88 | 0.56 / 1.71 | 0.60 / 1.53 | 1.99 / 2.64 |
| Trigger to frame p50 / p99 ms | 8.7 / 16.2 | 7.8 / 17.6 | 10.4 / 17.8 | 18.9 / 35.7 |
| Trigger to frame (verified) p50 / p99 ms | 8.8 / 16.3 | 9.6 / 18.3 | 10.7 / 18.1 | 18.9 / 35.7 |
| Late frames | 0 | 0 | 0 | 0 |
| **cooldown** |  |  |  |  |
| fps | 3.3 | 3.0 | 3.3 | 5.0 |
| CPU % | 1.3 | 1.1 | 1.3 | 2.1 |
| Top threads CPU % | bench-nsh 0.7, nsh-engine 0.7 | nsh-engine 0.7, bench-nsh 0.3 | nsh-engine 1.0, bench-nsh 0.3 | bench-rust 1.7, Timer 0.3 |
| Memory MB | n/a | n/a | n/a | n/a |
| Draw p50 / p99 ms | 1.06 / 2.03 | 1.10 / 1.90 | 1.19 / 2.16 | 2.53 / 2.88 |
| Frame work p50 / p99 ms | 1.06 / 2.03 | 1.10 / 1.90 | 1.19 / 2.16 | 2.53 / 2.89 |
| Trigger to frame p50 / p99 ms | no samples | no samples | no samples | no samples |
| Trigger to frame (verified) p50 / p99 ms | no samples | no samples | no samples | no samples |
| Late frames | 0 | 0 | 0 | 0 |

## Scenario: quotes (1 run each)

| Phase / metric | nsh-hybrid | nsh-rust | nsh-tsx | rust-gpui |
|---|---|---|---|---|
| Startup to first frame ms | 65 | 69 | 59 | 146 |
| Peak memory MB | n/a | n/a | n/a | n/a |
| **idle** |  |  |  |  |
| fps | 0.1 | 0.1 | 0.1 | 0.0 |
| CPU % | 0.5 | 0.4 | 0.5 | 0.5 |
| Top threads CPU % | nsh-engine 0.4 | nsh-engine 0.3 | nsh-engine 0.4 | bench-rust 0.2, Timer 0.2 |
| Memory MB | n/a | n/a | n/a | n/a |
| Draw p50 / p99 ms | 1.92 / 1.92 | 2.19 / 2.19 | 2.41 / 2.41 | 0.00 / 0.00 |
| Frame work p50 / p99 ms | 1.93 / 1.93 | 2.19 / 2.19 | 2.41 / 2.41 | 0.00 / 0.00 |
| Push to frame p50 / p99 ms | no samples | no samples | no samples | no samples |
| Push to frame (verified) p50 / p99 ms | no samples | no samples | no samples | no samples |
| Late frames | 0 | 0 | 0 | 0 |
| **r200** |  |  |  |  |
| fps | 59.9 | 59.5 | 59.9 | 9.1 |
| CPU % | 16.6 | 14.5 | 16.0 | 3.7 |
| Top threads CPU % | nsh-engine 8.3, bench-nsh 8.2 | bench-nsh 8.0, nsh-engine 6.5 | nsh-engine 8.4, bench-nsh 7.6 | bench-rust 3.5, Timer 0.2 |
| Memory MB | n/a | n/a | n/a | n/a |
| Draw p50 / p99 ms | 0.94 / 2.05 | 1.00 / 2.00 | 0.89 / 2.20 | 2.73 / 3.95 |
| Frame work p50 / p99 ms | 0.94 / 2.05 | 1.00 / 2.00 | 0.89 / 2.20 | 2.82 / 3.95 |
| Push to frame p50 / p99 ms | 9.9 / 17.0 | 8.8 / 16.5 | 9.5 / 16.8 | 1830.4 / 6710.3 |
| Push to frame (verified) p50 / p99 ms | 9.9 / 17.0 | 8.8 / 16.5 | 9.5 / 16.8 | 1830.4 / 6710.3 |
| Late frames | 0 | 0 | 0 | 0 |
| **r1000** |  |  |  |  |
| fps | 59.7 | 59.9 | 59.8 | 29.9 |
| CPU % | 22.4 | 20.4 | 23.1 | 11.4 |
| Top threads CPU % | nsh-engine 11.2, bench-nsh 11.1 | bench-nsh 10.9, nsh-engine 9.4 | nsh-engine 12.7, bench-nsh 10.4 | bench-rust 11.2, Timer 0.2 |
| Memory MB | n/a | n/a | n/a | n/a |
| Draw p50 / p99 ms | 1.36 / 2.90 | 1.34 / 3.08 | 1.26 / 2.75 | 2.46 / 3.51 |
| Frame work p50 / p99 ms | 1.36 / 2.91 | 1.35 / 3.08 | 1.26 / 2.75 | 2.56 / 3.60 |
| Push to frame p50 / p99 ms | 10.3 / 18.1 | 9.2 / 17.0 | 9.8 / 17.5 | 20.2 / 35.9 |
| Push to frame (verified) p50 / p99 ms | 10.3 / 18.1 | 9.2 / 17.0 | 9.8 / 17.5 | 20.2 / 35.9 |
| Late frames | 0 | 0 | 0 | 0 |
| **r5000** |  |  |  |  |
| fps | 60.2 | 60.1 | 60.0 | 30.0 |
| CPU % | 36.5 | 33.9 | 36.7 | 12.2 |
| Top threads CPU % | nsh-engine 20.9, bench-nsh 15.8 | nsh-engine 18.9, bench-nsh 15.0 | nsh-engine 21.9, bench-nsh 14.8 | bench-rust 12.0, Timer 0.2 |
| Memory MB | n/a | n/a | n/a | n/a |
| Draw p50 / p99 ms | 1.87 / 3.02 | 1.94 / 3.16 | 1.93 / 3.00 | 2.92 / 3.86 |
| Frame work p50 / p99 ms | 1.87 / 3.02 | 1.94 / 3.16 | 1.93 / 3.01 | 3.02 / 3.97 |
| Push to frame p50 / p99 ms | 10.8 / 18.3 | 10.1 / 17.7 | 10.6 / 18.4 | 19.7 / 36.3 |
| Push to frame (verified) p50 / p99 ms | 11.0 / 21.2 | 13.0 / 21.1 | 10.9 / 21.0 | 19.7 / 36.3 |
| Late frames | 0 | 0 | 0 | 0 |
| **r5000_scroll** |  |  |  |  |
| fps | 59.8 | 59.8 | 59.9 | 30.0 |
| CPU % | 39.1 | 39.4 | 41.0 | 12.8 |
| Top threads CPU % | nsh-engine 23.7, bench-nsh 15.3 | nsh-engine 21.8, bench-nsh 17.7 | nsh-engine 25.4, bench-nsh 15.6 | bench-rust 12.5, Timer 0.2 |
| Memory MB | n/a | n/a | n/a | n/a |
| Draw p50 / p99 ms | 1.79 / 3.14 | 2.38 / 3.59 | 2.07 / 3.33 | 3.02 / 4.12 |
| Frame work p50 / p99 ms | 1.80 / 3.14 | 2.38 / 3.60 | 2.07 / 3.33 | 3.12 / 4.20 |
| Push to frame p50 / p99 ms | 11.0 / 18.4 | 10.6 / 18.2 | 11.0 / 18.6 | 19.9 / 36.5 |
| Push to frame (verified) p50 / p99 ms | 11.1 / 21.4 | 13.3 / 21.2 | 11.3 / 21.4 | 19.9 / 36.5 |
| Late frames | 0 | 0 | 0 | 0 |
| **r20000** |  |  |  |  |
| fps | 60.1 | 60.1 | 60.1 | 30.1 |
| CPU % | 74.4 | 65.4 | 73.2 | 14.1 |
| Top threads CPU % | nsh-engine 50.6, bench-nsh 23.7 | nsh-engine 44.5, bench-nsh 21.0 | nsh-engine 53.5, bench-nsh 19.6 | bench-rust 14.1, Timer 0.2 |
| Memory MB | n/a | n/a | n/a | n/a |
| Draw p50 / p99 ms | 2.41 / 3.79 | 2.47 / 3.98 | 2.31 / 3.60 | 3.53 / 4.57 |
| Frame work p50 / p99 ms | 2.41 / 3.79 | 2.47 / 3.98 | 2.31 / 3.60 | 3.60 / 4.67 |
| Push to frame p50 / p99 ms | 11.6 / 19.6 | 10.8 / 18.4 | 11.3 / 18.9 | 20.5 / 37.0 |
| Push to frame (verified) p50 / p99 ms | 14.6 / 24.8 | 14.1 / 24.7 | 15.0 / 25.0 | 20.5 / 37.0 |
| Late frames | 0 | 0 | 0 | 0 |
| **cooldown** |  |  |  |  |
| fps | 1.2 | 1.2 | 1.0 | 3.0 |
| CPU % | 0.9 | 0.5 | 1.0 | 1.7 |
| Top threads CPU % | nsh-engine 0.8, bench-nsh 0.2 | bench-nsh 0.4, nsh-engine 0.2 | nsh-engine 0.8, bench-nsh 0.4 | bench-rust 1.2, Timer 0.4 |
| Memory MB | n/a | n/a | n/a | n/a |
| Draw p50 / p99 ms | 2.75 / 3.59 | 2.86 / 2.98 | 2.05 / 2.72 | 2.57 / 3.76 |
| Frame work p50 / p99 ms | 2.75 / 3.59 | 2.86 / 2.98 | 2.05 / 2.72 | 2.58 / 3.85 |
| Push to frame p50 / p99 ms | no samples | no samples | no samples | no samples |
| Push to frame (verified) p50 / p99 ms | no samples | no samples | no samples | no samples |
| Late frames | 0 | 0 | 0 | 0 |
