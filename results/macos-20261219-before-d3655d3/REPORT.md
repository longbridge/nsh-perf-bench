# NSH performance benchmark results (macos-20261219-before-d3655d3)

With several runs each cell is the median of the per-run statistics; with one run it is that run's value. CPU: one core = 100%.

Latency is from the update (or trigger) to the end of the first frame drawn after it, not physical scan-out. "verified" only counts a frame once the main thread has applied the commit carrying the update (NSH hosts); late frames only cover the work of the frames that were collected.

Implementations: `nsh-*` run on the platform's native NSH backend (Linux: GTK 4, macOS: AppKit, Windows: Win32 + Direct2D); `nsh-*-gpui` on nsh-platform-gpui; `rust-gpui` is plain gpui-kit on gpui-fast 0.1.10. In the quotes scenario fps reflects how often each implementation redraws, not its throughput: compare CPU.

## Scenario: animation (3 runs each)

| Phase / metric | nsh-hybrid | nsh-rust | nsh-tsx |
|---|---|---|---|
| Startup to first frame ms | 167 | 220 | 205 |
| Peak memory MB | 80.7 | 65.2 | 72.6 |
| **anim_js_200** |  |  |  |
| fps | 237.9 | 233.7 | 236.1 |
| CPU % | 46.7 | 48.8 | 46.6 |
| Top threads CPU % | - | - | - |
| Memory MB | 71.9 | 49.5 | 62.9 |
| Draw p50 / p99 ms | 0.90 / 3.14 | 0.78 / 3.31 | 0.80 / 3.06 |
| Frame work p50 / p99 ms | 0.90 / 3.14 | 0.78 / 3.31 | 0.80 / 3.06 |
| Push to frame p50 / p99 ms | no samples | no samples | no samples |
| Push to frame (verified) p50 / p99 ms | no samples | no samples | no samples |
| Late frames | 1 | 1 | 1 |
| **anim_js_1000** |  |  |  |
| fps | 238.7 | 238.5 | 238.7 |
| CPU % | 57.2 | 58.1 | 57.3 |
| Top threads CPU % | - | - | - |
| Memory MB | 72.3 | 57.7 | 62.4 |
| Draw p50 / p99 ms | 1.33 / 2.72 | 1.47 / 2.95 | 1.32 / 2.72 |
| Frame work p50 / p99 ms | 1.33 / 2.72 | 1.47 / 2.95 | 1.32 / 2.72 |
| Push to frame p50 / p99 ms | no samples | no samples | no samples |
| Push to frame (verified) p50 / p99 ms | no samples | no samples | no samples |
| Late frames | 1 | 1 | 1 |
| **anim_native_200** |  |  |  |
| fps | 120.0 | 120.3 | 120.6 |
| CPU % | 15.2 | 15.9 | 16.4 |
| Top threads CPU % | - | - | - |
| Memory MB | 73.2 | 58.8 | 63.5 |
| Draw p50 / p99 ms | 1.04 / 1.98 | 1.03 / 2.19 | 1.09 / 2.32 |
| Frame work p50 / p99 ms | 1.04 / 1.98 | 1.03 / 2.19 | 1.09 / 2.32 |
| Push to frame p50 / p99 ms | no samples | no samples | no samples |
| Push to frame (verified) p50 / p99 ms | no samples | no samples | no samples |
| Late frames | 1 | 1 | 1 |
| **anim_native_1000** |  |  |  |
| fps | 119.7 | 119.5 | 119.7 |
| CPU % | 48.8 | 49.0 | 49.3 |
| Top threads CPU % | - | - | - |
| Memory MB | 71.9 | 61.2 | 63.9 |
| Draw p50 / p99 ms | 3.99 / 5.97 | 3.83 / 5.89 | 4.11 / 6.02 |
| Frame work p50 / p99 ms | 3.99 / 5.97 | 3.83 / 5.89 | 4.11 / 6.02 |
| Push to frame p50 / p99 ms | no samples | no samples | no samples |
| Push to frame (verified) p50 / p99 ms | no samples | no samples | no samples |
| Late frames | 1 | 1 | 1 |
| **cooldown** |  |  |  |
| fps | 4.0 | 3.7 | 5.0 |
| CPU % | 5.4 | 4.8 | 6.1 |
| Top threads CPU % | - | - | - |
| Memory MB | 80.7 | 65.2 | 72.6 |
| Draw p50 / p99 ms | 3.02 / 42.27 | 3.13 / 47.02 | 2.71 / 42.08 |
| Frame work p50 / p99 ms | 3.02 / 42.27 | 3.13 / 47.02 | 2.71 / 42.08 |
| Push to frame p50 / p99 ms | no samples | no samples | no samples |
| Push to frame (verified) p50 / p99 ms | no samples | no samples | no samples |
| Late frames | 1 | 1 | 1 |

## Scenario: compute (3 runs each)

| Phase / metric | nsh-hybrid | nsh-rust | nsh-tsx |
|---|---|---|---|
| Startup to first frame ms | 169 | 162 | 202 |
| Peak memory MB | 118.6 | 114.6 | 135.7 |
| **compute_100k** |  |  |  |
| fps | 0.1 | 0.1 | 0.1 |
| CPU % | 7.3 | 7.6 | 21.1 |
| Top threads CPU % | - | - | - |
| Memory MB | 112.6 | 105.5 | 122.8 |
| Draw p50 / p99 ms | 3.95 / 3.95 | 1.71 / 1.71 | 3.46 / 3.46 |
| Frame work p50 / p99 ms | 3.95 / 3.95 | 1.71 / 1.71 | 3.46 / 3.46 |
| Push to frame p50 / p99 ms | no samples | no samples | no samples |
| Push to frame (verified) p50 / p99 ms | no samples | no samples | no samples |
| Late frames | 0 | 0 | 0 |
| Compute agg_100k p50 / p95 ms | 0.80 / 0.88 | 0.81 / 0.94 | 30.79 / 33.37 |
| Compute ema_100k p50 / p95 ms | 1.04 / 1.05 | 1.03 / 1.05 | 29.88 / 31.69 |
| Compute json_5mb p50 / p95 ms | 65.26 / 69.33 | 65.65 / 70.43 | 76.41 / 80.56 |
| Compute sort_100k p50 / p95 ms | 15.50 / 15.84 | 15.41 / 16.36 | 104.43 / 107.26 |
| **compute_under_load** |  |  |  |
| fps | 107.1 | 109.3 | 103.9 |
| CPU % | 51.6 | 50.6 | 50.4 |
| Top threads CPU % | - | - | - |
| Memory MB | 118.6 | 114.6 | 135.7 |
| Draw p50 / p99 ms | 1.75 / 5.00 | 1.86 / 6.01 | 1.52 / 5.09 |
| Frame work p50 / p99 ms | 1.75 / 5.00 | 1.86 / 6.01 | 1.52 / 5.09 |
| Push to frame p50 / p99 ms | 5.1 / 13.3 | 5.0 / 13.8 | 4.5 / 22.8 |
| Push to frame (verified) p50 / p99 ms | 5.1 / 13.3 | 5.0 / 13.8 | 4.5 / 22.8 |
| Late frames | 1 | 1 | 0 |
| Compute agg_100k p50 / p95 ms | 0.58 / 0.65 | 0.60 / 0.80 | 18.35 / 21.34 |
| Compute ema_100k p50 / p95 ms | 0.74 / 0.74 | 0.42 / 0.42 | 13.64 / 13.64 |
| **cooldown** |  |  |  |
| fps | 2.3 | 2.3 | 2.3 |
| CPU % | 2.1 | 1.4 | 3.7 |
| Top threads CPU % | - | - | - |
| Memory MB | 114.3 | 110.8 | 131.4 |
| Draw p50 / p99 ms | 0.73 / 1.75 | 0.85 / 1.39 | 0.72 / 2.63 |
| Frame work p50 / p99 ms | 0.73 / 1.75 | 0.85 / 1.39 | 0.72 / 2.63 |
| Push to frame p50 / p99 ms | no samples | no samples | no samples |
| Push to frame (verified) p50 / p99 ms | no samples | no samples | no samples |
| Late frames | 0 | 0 | 0 |

## Scenario: interaction (3 runs each)

| Phase / metric | nsh-hybrid | nsh-rust | nsh-tsx |
|---|---|---|---|
| Startup to first frame ms | 163 | 209 | 200 |
| Peak memory MB | 81.0 | 72.8 | 74.5 |
| **select_row** |  |  |  |
| fps | 4.9 | 5.0 | 4.9 |
| CPU % | 8.2 | 8.1 | 8.7 |
| Top threads CPU % | - | - | - |
| Memory MB | 79.4 | 53.7 | 69.2 |
| Draw p50 / p99 ms | 5.73 / 18.99 | 5.90 / 21.34 | 5.58 / 18.07 |
| Frame work p50 / p99 ms | 5.73 / 18.99 | 5.90 / 21.34 | 5.58 / 18.07 |
| Trigger to frame p50 / p99 ms | 13.9 / 33.5 | 13.9 / 21.3 | 13.6 / 15.1 |
| Trigger to frame (verified) p50 / p99 ms | 13.9 / 33.5 | 13.9 / 24.4 | 13.6 / 15.1 |
| Late frames | 1 | 1 | 1 |
| **switch_tab** |  |  |  |
| fps | 2.6 | 2.5 | 2.7 |
| CPU % | 22.3 | 21.0 | 22.5 |
| Top threads CPU % | - | - | - |
| Memory MB | 73.4 | 61.5 | 67.1 |
| Draw p50 / p99 ms | 28.24 / 34.43 | 33.11 / 42.35 | 27.66 / 32.80 |
| Frame work p50 / p99 ms | 28.24 / 34.43 | 33.11 / 42.35 | 27.66 / 32.80 |
| Trigger to frame p50 / p99 ms | 86.7 / 99.1 | 81.0 / 89.3 | 69.3 / 99.4 |
| Trigger to frame (verified) p50 / p99 ms | 86.7 / 99.1 | 81.0 / 89.3 | 69.3 / 99.4 |
| Late frames | 25 | 25 | 25 |
| **filter_50k** |  |  |  |
| fps | 7.8 | 4.0 | 7.8 |
| CPU % | 17.5 | 15.1 | 20.9 |
| Top threads CPU % | - | - | - |
| Memory MB | 77.6 | 71.9 | 71.3 |
| Draw p50 / p99 ms | 1.84 / 14.03 | 5.77 / 23.80 | 1.52 / 14.02 |
| Frame work p50 / p99 ms | 1.84 / 14.03 | 5.77 / 23.80 | 1.52 / 14.02 |
| Trigger to frame p50 / p99 ms | 40.5 / 61.8 | 34.4 / 46.5 | 48.1 / 58.5 |
| Trigger to frame (verified) p50 / p99 ms | 40.6 / 62.9 | 34.4 / 61.5 | 48.5 / 61.1 |
| Late frames | 2 | 3 | 2 |
| **select_under_load** |  |  |  |
| fps | 109.9 | 109.0 | 110.2 |
| CPU % | 52.8 | 45.3 | 51.9 |
| Top threads CPU % | - | - | - |
| Memory MB | 80.8 | 72.8 | 74.5 |
| Draw p50 / p99 ms | 1.96 / 5.70 | 1.97 / 6.13 | 1.83 / 5.60 |
| Frame work p50 / p99 ms | 1.96 / 5.70 | 1.97 / 6.13 | 1.83 / 5.60 |
| Trigger to frame p50 / p99 ms | 4.2 / 19.3 | 3.7 / 16.5 | 4.0 / 16.1 |
| Trigger to frame (verified) p50 / p99 ms | 4.2 / 20.8 | 3.7 / 16.8 | 4.1 / 16.1 |
| Late frames | 1 | 1 | 1 |
| **cooldown** |  |  |  |
| fps | 2.3 | 2.3 | 2.3 |
| CPU % | 3.4 | 2.7 | 4.0 |
| Top threads CPU % | - | - | - |
| Memory MB | 80.0 | 71.4 | 73.6 |
| Draw p50 / p99 ms | 0.78 / 22.00 | 0.72 / 24.70 | 0.72 / 21.52 |
| Frame work p50 / p99 ms | 0.78 / 22.00 | 0.72 / 24.70 | 0.72 / 21.52 |
| Trigger to frame p50 / p99 ms | no samples | no samples | no samples |
| Trigger to frame (verified) p50 / p99 ms | no samples | no samples | no samples |
| Late frames | 1 | 1 | 1 |

## Scenario: quotes (3 runs each)

| Phase / metric | nsh-hybrid | nsh-rust | nsh-tsx |
|---|---|---|---|
| Startup to first frame ms | 165 | 203 | 197 |
| Peak memory MB | 116.9 | 91.8 | 109.2 |
| **idle** |  |  |  |
| fps | 0.1 | 0.1 | 0.1 |
| CPU % | 0.8 | 0.7 | 0.8 |
| Top threads CPU % | - | - | - |
| Memory MB | 75.5 | 47.8 | 65.1 |
| Draw p50 / p99 ms | 3.68 / 3.68 | 3.96 / 3.96 | 3.78 / 3.78 |
| Frame work p50 / p99 ms | 3.68 / 3.68 | 3.96 / 3.96 | 3.78 / 3.78 |
| Push to frame p50 / p99 ms | no samples | no samples | no samples |
| Push to frame (verified) p50 / p99 ms | no samples | no samples | no samples |
| Late frames | 0 | 0 | 0 |
| **r200** |  |  |  |
| fps | 106.3 | 108.6 | 107.0 |
| CPU % | 49.8 | 49.6 | 49.7 |
| Top threads CPU % | - | - | - |
| Memory MB | 88.0 | 65.1 | 78.6 |
| Draw p50 / p99 ms | 1.75 / 5.92 | 2.00 / 6.53 | 1.84 / 5.48 |
| Frame work p50 / p99 ms | 1.75 / 5.92 | 2.00 / 6.53 | 1.84 / 5.48 |
| Push to frame p50 / p99 ms | 5.0 / 14.4 | 5.1 / 14.0 | 5.0 / 14.3 |
| Push to frame (verified) p50 / p99 ms | 5.0 / 14.4 | 5.1 / 14.0 | 5.0 / 14.3 |
| Late frames | 1 | 2 | 1 |
| **r1000** |  |  |  |
| fps | 107.1 | 108.4 | 107.8 |
| CPU % | 51.1 | 49.8 | 51.1 |
| Top threads CPU % | - | - | - |
| Memory MB | 89.7 | 67.8 | 80.7 |
| Draw p50 / p99 ms | 1.69 / 4.96 | 1.87 / 5.53 | 1.68 / 4.87 |
| Frame work p50 / p99 ms | 1.69 / 4.96 | 1.87 / 5.53 | 1.68 / 4.87 |
| Push to frame p50 / p99 ms | 5.2 / 14.3 | 5.0 / 13.5 | 5.0 / 14.3 |
| Push to frame (verified) p50 / p99 ms | 5.2 / 14.3 | 5.0 / 13.5 | 5.0 / 14.3 |
| Late frames | 0 | 0 | 0 |
| **r5000** |  |  |  |
| fps | 101.2 | 101.8 | 101.6 |
| CPU % | 53.8 | 52.6 | 53.6 |
| Top threads CPU % | - | - | - |
| Memory MB | 88.6 | 66.6 | 80.1 |
| Draw p50 / p99 ms | 1.66 / 3.66 | 2.00 / 4.51 | 1.66 / 3.65 |
| Frame work p50 / p99 ms | 1.66 / 3.66 | 2.00 / 4.51 | 1.66 / 3.65 |
| Push to frame p50 / p99 ms | 5.2 / 11.0 | 5.0 / 11.1 | 5.1 / 11.1 |
| Push to frame (verified) p50 / p99 ms | 5.2 / 11.0 | 5.0 / 11.1 | 5.1 / 11.1 |
| Late frames | 0 | 0 | 0 |
| **r5000_scroll** |  |  |  |
| fps | 333.1 | 329.1 | 331.3 |
| CPU % | 69.6 | 67.8 | 68.5 |
| Top threads CPU % | - | - | - |
| Memory MB | 116.9 | 91.8 | 109.2 |
| Draw p50 / p99 ms | 0.32 / 3.10 | 0.36 / 3.60 | 0.31 / 3.02 |
| Frame work p50 / p99 ms | 0.32 / 3.10 | 0.36 / 3.60 | 0.31 / 3.02 |
| Push to frame p50 / p99 ms | 2.9 / 7.1 | 2.4 / 7.2 | 3.2 / 8.2 |
| Push to frame (verified) p50 / p99 ms | 3.1 / 7.2 | 2.6 / 8.3 | 3.3 / 8.2 |
| Late frames | 0 | 1 | 0 |
| **r20000** |  |  |  |
| fps | 112.2 | 112.5 | 112.2 |
| CPU % | 92.7 | 67.3 | 92.6 |
| Top threads CPU % | - | - | - |
| Memory MB | 114.4 | 88.9 | 105.7 |
| Draw p50 / p99 ms | 2.03 / 3.63 | 1.91 / 3.40 | 2.02 / 3.65 |
| Frame work p50 / p99 ms | 2.03 / 3.63 | 1.91 / 3.40 | 2.02 / 3.65 |
| Push to frame p50 / p99 ms | 8.8 / 12.9 | 6.4 / 9.8 | 8.8 / 12.8 |
| Push to frame (verified) p50 / p99 ms | 8.8 / 12.9 | 6.4 / 9.8 | 8.8 / 12.8 |
| Late frames | 0 | 0 | 0 |
| **cooldown** |  |  |  |
| fps | 0.8 | 0.8 | 0.6 |
| CPU % | 1.7 | 1.1 | 2.0 |
| Top threads CPU % | - | - | - |
| Memory MB | 106.3 | 80.6 | 97.9 |
| Draw p50 / p99 ms | 1.74 / 2.11 | 1.12 / 2.65 | 0.92 / 3.26 |
| Frame work p50 / p99 ms | 1.74 / 2.11 | 1.12 / 2.65 | 0.92 / 3.26 |
| Push to frame p50 / p99 ms | no samples | no samples | no samples |
| Push to frame (verified) p50 / p99 ms | no samples | no samples | no samples |
| Late frames | 0 | 0 | 0 |
