# NSH performance benchmark results (20261218-214539)

With several runs each cell is the median of the per-run statistics; with one run it is that run's value. CPU: one core = 100%.

Latency is from the update (or trigger) to the end of the first frame drawn after it, not physical scan-out. "verified" only counts a frame once the main thread has applied the commit carrying the update (NSH hosts); late frames only cover the work of the frames that were collected.

Implementations: `nsh-*` run on the platform's native NSH backend (Linux: GTK 4, macOS: AppKit, Windows: Win32 + Direct2D); `nsh-*-gpui` on nsh-platform-gpui; `rust-gpui` is plain gpui-kit on gpui-fast 0.1.10. In the quotes scenario fps reflects how often each implementation redraws, not its throughput: compare CPU.

Memory sampling is not implemented here; the 0 in the raw JSON is a placeholder and is shown as n/a.

## Scenario: animation (1 run each)

| Phase / metric | nsh-hybrid | nsh-rust | nsh-tsx |
|---|---|---|---|
| Startup to first frame ms | 63 | 57 | 60 |
| Peak memory MB | n/a | n/a | n/a |
| **anim_js_200** |  |  |  |
| fps | 59.6 | 59.5 | 59.8 |
| CPU % | 8.5 | 7.3 | 8.5 |
| Top threads CPU % | bench-nsh 4.5, nsh-engine 4.0 | bench-nsh 4.1, nsh-engine 3.2 | bench-nsh 4.6, nsh-engine 3.8 |
| Memory MB | n/a | n/a | n/a |
| Draw p50 / p99 ms | 0.61 / 0.83 | 0.56 / 0.88 | 0.61 / 0.98 |
| Frame work p50 / p99 ms | 0.61 / 0.83 | 0.56 / 0.89 | 0.61 / 0.99 |
| Push to frame p50 / p99 ms | no samples | no samples | no samples |
| Push to frame (verified) p50 / p99 ms | no samples | no samples | no samples |
| Late frames | 0 | 0 | 0 |
| **anim_js_1000** |  |  |  |
| fps | 59.8 | 59.8 | 59.8 |
| CPU % | 31.3 | 30.5 | 32.2 |
| Top threads CPU % | nsh-engine 19.1, bench-nsh 12.3 | nsh-engine 16.4, bench-nsh 14.1 | nsh-engine 19.0, bench-nsh 13.2 |
| Memory MB | n/a | n/a | n/a |
| Draw p50 / p99 ms | 1.68 / 2.67 | 1.94 / 2.98 | 1.82 / 2.76 |
| Frame work p50 / p99 ms | 1.69 / 2.67 | 1.95 / 2.98 | 1.82 / 2.77 |
| Push to frame p50 / p99 ms | no samples | no samples | no samples |
| Push to frame (verified) p50 / p99 ms | no samples | no samples | no samples |
| Late frames | 0 | 0 | 0 |
| **anim_native_200** |  |  |  |
| fps | 60.2 | 60.1 | 60.1 |
| CPU % | 4.5 | 4.8 | 5.3 |
| Top threads CPU % | bench-nsh 4.0, nsh-engine 0.4 | bench-nsh 4.4, nsh-engine 0.4 | bench-nsh 4.9, nsh-engine 0.5 |
| Memory MB | n/a | n/a | n/a |
| Draw p50 / p99 ms | 0.61 / 1.22 | 0.68 / 1.46 | 0.73 / 1.07 |
| Frame work p50 / p99 ms | 0.61 / 1.23 | 0.68 / 1.46 | 0.73 / 1.07 |
| Push to frame p50 / p99 ms | no samples | no samples | no samples |
| Push to frame (verified) p50 / p99 ms | no samples | no samples | no samples |
| Late frames | 0 | 0 | 0 |
| **anim_native_1000** |  |  |  |
| fps | 59.8 | 59.9 | 60.1 |
| CPU % | 13.2 | 14.1 | 15.1 |
| Top threads CPU % | bench-nsh 12.8, nsh-engine 0.4 | bench-nsh 13.8, nsh-engine 0.4 | bench-nsh 14.5, nsh-engine 0.6 |
| Memory MB | n/a | n/a | n/a |
| Draw p50 / p99 ms | 2.06 / 3.03 | 2.25 / 3.00 | 2.31 / 3.29 |
| Frame work p50 / p99 ms | 2.06 / 3.03 | 2.25 / 3.00 | 2.31 / 3.29 |
| Push to frame p50 / p99 ms | no samples | no samples | no samples |
| Push to frame (verified) p50 / p99 ms | no samples | no samples | no samples |
| Late frames | 0 | 0 | 0 |
| **cooldown** |  |  |  |
| fps | 4.0 | 2.7 | 2.7 |
| CPU % | 2.0 | 1.9 | 2.4 |
| Top threads CPU % | nsh-engine 1.3, bench-nsh 0.7 | nsh-engine 1.0, bench-nsh 0.7 | bench-nsh 1.3, nsh-engine 1.3 |
| Memory MB | n/a | n/a | n/a |
| Draw p50 / p99 ms | 1.68 / 4.47 | 2.53 / 4.59 | 2.08 / 6.08 |
| Frame work p50 / p99 ms | 1.68 / 4.47 | 2.53 / 4.59 | 2.08 / 6.08 |
| Push to frame p50 / p99 ms | no samples | no samples | no samples |
| Push to frame (verified) p50 / p99 ms | no samples | no samples | no samples |
| Late frames | 0 | 0 | 0 |

## Scenario: compute (1 run each)

| Phase / metric | nsh-hybrid | nsh-rust | nsh-tsx |
|---|---|---|---|
| Startup to first frame ms | 62 | 59 | 50 |
| Peak memory MB | n/a | n/a | n/a |
| **compute_100k** |  |  |  |
| fps | 0.1 | 0.1 | 0.1 |
| CPU % | 4.9 | 4.9 | 10.9 |
| Top threads CPU % | nsh-engine 4.8, bench-nsh 0.1 | nsh-engine 4.8, bench-nsh 0.1 | nsh-engine 10.8, bench-nsh 0.1 |
| Memory MB | n/a | n/a | n/a |
| Draw p50 / p99 ms | 1.86 / 1.86 | 2.16 / 2.16 | 2.65 / 2.65 |
| Frame work p50 / p99 ms | 1.86 / 1.86 | 2.16 / 2.16 | 2.65 / 2.65 |
| Push to frame p50 / p99 ms | no samples | no samples | no samples |
| Push to frame (verified) p50 / p99 ms | no samples | no samples | no samples |
| Late frames | 0 | 0 | 0 |
| Compute agg_100k p50 / p95 ms | 0.62 / 0.63 | 0.58 / 0.61 | 7.58 / 7.93 |
| Compute ema_100k p50 / p95 ms | 0.25 / 0.33 | 0.21 / 0.32 | 5.64 / 5.76 |
| Compute json_5mb p50 / p95 ms | 51.61 / 52.10 | 50.86 / 51.45 | 38.19 / 40.00 |
| Compute sort_100k p50 / p95 ms | 4.27 / 4.52 | 4.15 / 4.33 | 63.13 / 64.89 |
| **compute_under_load** |  |  |  |
| fps | 59.8 | 59.8 | 59.8 |
| CPU % | 23.5 | 20.6 | 26.8 |
| Top threads CPU % | nsh-engine 13.8, bench-nsh 9.6 | nsh-engine 11.1, bench-nsh 9.5 | nsh-engine 16.8, bench-nsh 10.1 |
| Memory MB | n/a | n/a | n/a |
| Draw p50 / p99 ms | 1.13 / 2.34 | 1.19 / 2.28 | 1.28 / 2.55 |
| Frame work p50 / p99 ms | 1.13 / 2.35 | 1.20 / 2.28 | 1.28 / 2.56 |
| Push to frame p50 / p99 ms | 8.7 / 18.8 | 9.7 / 17.4 | 10.7 / 18.3 |
| Push to frame (verified) p50 / p99 ms | 8.7 / 18.8 | 9.7 / 17.4 | 10.7 / 18.3 |
| Late frames | 0 | 0 | 0 |
| Compute agg_100k p50 / p95 ms | 0.62 / 0.74 | 0.58 / 1.03 | 7.96 / 10.96 |
| **cooldown** |  |  |  |
| fps | 3.0 | 3.3 | 3.0 |
| CPU % | 1.0 | 0.9 | 2.1 |
| Top threads CPU % | nsh-engine 0.7, bench-nsh 0.3 | nsh-engine 0.7 | nsh-engine 1.3, bench-nsh 0.3 |
| Memory MB | n/a | n/a | n/a |
| Draw p50 / p99 ms | 0.94 / 1.36 | 0.92 / 1.48 | 0.93 / 1.71 |
| Frame work p50 / p99 ms | 0.94 / 1.36 | 0.92 / 1.48 | 0.93 / 1.71 |
| Push to frame p50 / p99 ms | no samples | no samples | no samples |
| Push to frame (verified) p50 / p99 ms | no samples | no samples | no samples |
| Late frames | 0 | 0 | 0 |
| Compute agg_100k p50 / p95 ms | 0.00 / 0.00 | 0.00 / 0.00 | 10.73 / 10.73 |

## Scenario: interaction (1 run each)

| Phase / metric | nsh-hybrid | nsh-rust | nsh-tsx |
|---|---|---|---|
| Startup to first frame ms | 56 | 63 | 62 |
| Peak memory MB | n/a | n/a | n/a |
| **select_row** |  |  |  |
| fps | 4.9 | 4.9 | 5.0 |
| CPU % | 2.3 | 2.0 | 2.6 |
| Top threads CPU % | nsh-engine 1.4, bench-nsh 0.9 | nsh-engine 1.2, bench-nsh 0.7 | nsh-engine 1.7, bench-nsh 0.9 |
| Memory MB | n/a | n/a | n/a |
| Draw p50 / p99 ms | 1.24 / 4.73 | 1.04 / 4.45 | 1.22 / 4.93 |
| Frame work p50 / p99 ms | 1.24 / 4.73 | 1.04 / 4.45 | 1.23 / 4.93 |
| Trigger to frame p50 / p99 ms | 3.5 / 18.6 | 3.3 / 18.7 | 3.4 / 21.3 |
| Trigger to frame (verified) p50 / p99 ms | 3.5 / 18.6 | 3.3 / 18.7 | 3.4 / 21.3 |
| Late frames | 0 | 0 | 0 |
| **switch_tab** |  |  |  |
| fps | 2.6 | 2.5 | 2.5 |
| CPU % | 5.4 | 5.4 | 6.2 |
| Top threads CPU % | nsh-engine 3.5, bench-nsh 2.2 | nsh-engine 3.0, bench-nsh 2.4 | nsh-engine 3.9, bench-nsh 2.3 |
| Memory MB | n/a | n/a | n/a |
| Draw p50 / p99 ms | 3.94 / 5.91 | 5.60 / 7.16 | 3.99 / 7.60 |
| Frame work p50 / p99 ms | 3.94 / 5.91 | 5.60 / 7.16 | 3.99 / 7.60 |
| Trigger to frame p50 / p99 ms | 26.3 / 30.2 | 28.1 / 29.0 | 26.6 / 30.7 |
| Trigger to frame (verified) p50 / p99 ms | 26.3 / 30.2 | 28.1 / 29.0 | 26.6 / 30.7 |
| Late frames | 0 | 0 | 0 |
| **filter_50k** |  |  |  |
| fps | 6.7 | 4.0 | 4.1 |
| CPU % | 4.9 | 5.2 | 7.1 |
| Top threads CPU % | nsh-engine 3.5, bench-nsh 1.3 | nsh-engine 3.7, bench-nsh 1.4 | nsh-engine 5.8, bench-nsh 1.2 |
| Memory MB | n/a | n/a | n/a |
| Draw p50 / p99 ms | 1.94 / 2.74 | 2.64 / 3.97 | 1.97 / 3.14 |
| Frame work p50 / p99 ms | 1.94 / 2.75 | 2.65 / 3.97 | 1.97 / 3.15 |
| Trigger to frame p50 / p99 ms | 10.8 / 15.0 | 11.9 / 16.3 | 15.8 / 20.6 |
| Trigger to frame (verified) p50 / p99 ms | 10.8 / 15.0 | 11.9 / 16.3 | 15.8 / 20.6 |
| Late frames | 0 | 0 | 0 |
| **select_under_load** |  |  |  |
| fps | 59.8 | 59.8 | 59.8 |
| CPU % | 14.2 | 11.6 | 13.9 |
| Top threads CPU % | nsh-engine 7.7, bench-nsh 6.5 | bench-nsh 6.0, nsh-engine 5.7 | nsh-engine 8.3, bench-nsh 5.5 |
| Memory MB | n/a | n/a | n/a |
| Draw p50 / p99 ms | 0.73 / 1.82 | 0.70 / 1.69 | 0.66 / 1.60 |
| Frame work p50 / p99 ms | 0.73 / 1.82 | 0.70 / 1.69 | 0.66 / 1.60 |
| Trigger to frame p50 / p99 ms | 10.3 / 17.6 | 8.7 / 16.1 | 10.3 / 17.6 |
| Trigger to frame (verified) p50 / p99 ms | 10.3 / 17.7 | 8.7 / 16.1 | 10.3 / 17.7 |
| Late frames | 0 | 0 | 0 |
| **cooldown** |  |  |  |
| fps | 3.3 | 3.7 | 3.3 |
| CPU % | 1.4 | 1.0 | 1.5 |
| Top threads CPU % | nsh-engine 1.0, bench-nsh 0.3 | bench-nsh 0.7, nsh-engine 0.3 | nsh-engine 1.0, bench-nsh 0.7 |
| Memory MB | n/a | n/a | n/a |
| Draw p50 / p99 ms | 1.20 / 2.41 | 1.24 / 2.11 | 1.22 / 2.09 |
| Frame work p50 / p99 ms | 1.20 / 2.41 | 1.24 / 2.11 | 1.22 / 2.09 |
| Trigger to frame p50 / p99 ms | no samples | no samples | no samples |
| Trigger to frame (verified) p50 / p99 ms | no samples | no samples | no samples |
| Late frames | 0 | 0 | 0 |

## Scenario: quotes (1 run each)

| Phase / metric | nsh-hybrid | nsh-rust | nsh-tsx |
|---|---|---|---|
| Startup to first frame ms | 58 | 61 | 51 |
| Peak memory MB | n/a | n/a | n/a |
| **idle** |  |  |  |
| fps | 0.1 | 0.1 | 0.1 |
| CPU % | 0.4 | 0.4 | 0.5 |
| Top threads CPU % | nsh-engine 0.3 | nsh-engine 0.2, bench-nsh 0.1 | nsh-engine 0.4, bench-nsh 0.2 |
| Memory MB | n/a | n/a | n/a |
| Draw p50 / p99 ms | 2.19 / 2.19 | 2.06 / 2.06 | 1.90 / 1.90 |
| Frame work p50 / p99 ms | 2.19 / 2.19 | 2.06 / 2.06 | 1.91 / 1.91 |
| Push to frame p50 / p99 ms | no samples | no samples | no samples |
| Push to frame (verified) p50 / p99 ms | no samples | no samples | no samples |
| Late frames | 0 | 0 | 0 |
| **r200** |  |  |  |
| fps | 59.7 | 59.7 | 59.6 |
| CPU % | 22.8 | 18.3 | 23.5 |
| Top threads CPU % | nsh-engine 12.4, bench-nsh 10.5 | nsh-engine 9.3, bench-nsh 9.1 | nsh-engine 12.5, bench-nsh 10.9 |
| Memory MB | n/a | n/a | n/a |
| Draw p50 / p99 ms | 1.20 / 2.84 | 1.12 / 2.47 | 1.31 / 3.07 |
| Frame work p50 / p99 ms | 1.20 / 2.84 | 1.12 / 2.47 | 1.31 / 3.07 |
| Push to frame p50 / p99 ms | 10.9 / 18.9 | 10.2 / 18.1 | 9.6 / 17.7 |
| Push to frame (verified) p50 / p99 ms | 10.9 / 18.9 | 10.2 / 18.1 | 9.6 / 17.7 |
| Late frames | 0 | 0 | 0 |
| **r1000** |  |  |  |
| fps | 60.1 | 60.1 | 60.1 |
| CPU % | 26.3 | 19.6 | 28.7 |
| Top threads CPU % | nsh-engine 15.5, bench-nsh 10.9 | nsh-engine 10.0, bench-nsh 9.4 | nsh-engine 16.4, bench-nsh 12.4 |
| Memory MB | n/a | n/a | n/a |
| Draw p50 / p99 ms | 1.31 / 2.47 | 1.20 / 2.55 | 1.78 / 2.97 |
| Frame work p50 / p99 ms | 1.31 / 2.47 | 1.20 / 2.55 | 1.78 / 2.97 |
| Push to frame p50 / p99 ms | 10.8 / 18.6 | 10.2 / 18.1 | 10.1 / 17.8 |
| Push to frame (verified) p50 / p99 ms | 10.8 / 18.6 | 10.2 / 18.1 | 10.1 / 17.8 |
| Late frames | 0 | 0 | 0 |
| **r5000** |  |  |  |
| fps | 60.1 | 60.1 | 60.1 |
| CPU % | 39.6 | 31.2 | 43.6 |
| Top threads CPU % | nsh-engine 22.7, bench-nsh 16.9 | nsh-engine 16.5, bench-nsh 14.8 | nsh-engine 26.4, bench-nsh 17.1 |
| Memory MB | n/a | n/a | n/a |
| Draw p50 / p99 ms | 2.06 / 3.35 | 1.96 / 3.16 | 2.25 / 3.79 |
| Frame work p50 / p99 ms | 2.06 / 3.35 | 1.97 / 3.16 | 2.25 / 3.79 |
| Push to frame p50 / p99 ms | 11.4 / 19.3 | 11.0 / 18.8 | 10.8 / 18.3 |
| Push to frame (verified) p50 / p99 ms | 11.4 / 19.3 | 11.0 / 18.8 | 10.8 / 18.3 |
| Late frames | 0 | 0 | 0 |
| **r5000_scroll** |  |  |  |
| fps | 59.9 | 59.8 | 59.8 |
| CPU % | 45.4 | 45.1 | 53.4 |
| Top threads CPU % | nsh-engine 24.9, bench-nsh 20.5 | nsh-engine 27.0, bench-nsh 18.1 | nsh-engine 34.9, bench-nsh 18.4 |
| Memory MB | n/a | n/a | n/a |
| Draw p50 / p99 ms | 2.57 / 3.78 | 2.48 / 4.11 | 2.42 / 4.26 |
| Frame work p50 / p99 ms | 2.57 / 3.78 | 2.48 / 4.11 | 2.42 / 4.26 |
| Push to frame p50 / p99 ms | 11.9 / 19.8 | 11.6 / 19.3 | 11.0 / 19.5 |
| Push to frame (verified) p50 / p99 ms | 11.9 / 19.8 | 11.6 / 19.3 | 11.0 / 19.5 |
| Late frames | 0 | 0 | 0 |
| **r20000** |  |  |  |
| fps | 60.1 | 60.1 | 60.2 |
| CPU % | 81.2 | 93.6 | 75.5 |
| Top threads CPU % | nsh-engine 55.6, bench-nsh 25.5 | nsh-engine 67.7, bench-nsh 25.9 | nsh-engine 52.8, bench-nsh 22.8 |
| Memory MB | n/a | n/a | n/a |
| Draw p50 / p99 ms | 2.81 / 4.28 | 3.09 / 4.75 | 2.80 / 4.97 |
| Frame work p50 / p99 ms | 2.81 / 4.29 | 3.09 / 4.75 | 2.80 / 4.97 |
| Push to frame p50 / p99 ms | 12.5 / 20.4 | 12.3 / 19.3 | 11.4 / 21.4 |
| Push to frame (verified) p50 / p99 ms | 12.5 / 20.4 | 12.3 / 19.3 | 11.4 / 21.4 |
| Late frames | 0 | 0 | 0 |
| **cooldown** |  |  |  |
| fps | 1.0 | 1.4 | 1.0 |
| CPU % | 0.9 | 0.7 | 1.0 |
| Top threads CPU % | nsh-engine 0.8, bench-nsh 0.4 | bench-nsh 0.4, nsh-engine 0.4 | nsh-engine 0.6, bench-nsh 0.2 |
| Memory MB | n/a | n/a | n/a |
| Draw p50 / p99 ms | 2.57 / 2.97 | 2.20 / 2.80 | 2.86 / 3.10 |
| Frame work p50 / p99 ms | 2.57 / 2.97 | 2.20 / 2.80 | 2.86 / 3.10 |
| Push to frame p50 / p99 ms | no samples | no samples | no samples |
| Push to frame (verified) p50 / p99 ms | no samples | no samples | no samples |
| Late frames | 0 | 0 | 0 |
