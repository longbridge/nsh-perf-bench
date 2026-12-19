# NSH performance benchmark results (macos-20261219-nsh-0.10.1)

With several runs each cell is the median of the per-run statistics; with one run it is that run's value. CPU: one core = 100%.

Latency is from the update (or trigger) to the end of the first frame drawn after it, not physical scan-out. "verified" only counts a frame once the main thread has applied the commit carrying the update (NSH hosts); late frames only cover the work of the frames that were collected.

Implementations: `nsh-*` run on the platform's native NSH backend (Linux: GTK 4, macOS: AppKit, Windows: Win32 + Direct2D); `nsh-*-gpui` on nsh-platform-gpui; `rust-gpui` is plain gpui-kit on gpui-fast 0.1.10. In the quotes scenario fps reflects how often each implementation redraws, not its throughput: compare CPU.

## Scenario: animation (3 runs each)

| Phase / metric | nsh-hybrid | nsh-rust | nsh-tsx | rust-gpui |
|---|---|---|---|---|
| Startup to first frame ms | 174 | 176 | 172 | 235 |
| Peak memory MB | 98.1 | 82.4 | 91.2 | 197.9 |
| **anim_js_200** |  |  |  |  |
| fps | 237.4 | 227.9 | 237.9 | 118.8 |
| CPU % | 60.4 | 53.7 | 61.6 | 27.6 |
| Top threads CPU % | - | - | - | - |
| Memory MB | 85.0 | 41.6 | 75.1 | 190.3 |
| Draw p50 / p99 ms | 1.02 / 2.99 | 0.79 / 2.86 | 1.15 / 3.01 | 1.10 / 2.30 |
| Frame work p50 / p99 ms | 1.02 / 2.99 | 0.79 / 2.86 | 1.15 / 3.01 | 1.11 / 2.30 |
| Push to frame p50 / p99 ms | no samples | no samples | no samples | no samples |
| Push to frame (verified) p50 / p99 ms | no samples | no samples | no samples | no samples |
| Late frames | 1 | 1 | 2 | 0 |
| **anim_js_1000** |  |  |  |  |
| fps | 238.1 | 238.6 | 238.0 | 120.1 |
| CPU % | 57.9 | 58.8 | 57.8 | 66.1 |
| Top threads CPU % | - | - | - | - |
| Memory MB | 94.3 | 50.5 | 84.2 | 197.4 |
| Draw p50 / p99 ms | 1.37 / 2.18 | 1.42 / 2.25 | 1.33 / 2.14 | 4.14 / 5.64 |
| Frame work p50 / p99 ms | 1.37 / 2.18 | 1.42 / 2.25 | 1.33 / 2.14 | 4.15 / 5.65 |
| Push to frame p50 / p99 ms | no samples | no samples | no samples | no samples |
| Push to frame (verified) p50 / p99 ms | no samples | no samples | no samples | no samples |
| Late frames | 1 | 1 | 1 | 1 |
| **anim_native_200** |  |  |  |  |
| fps | 121.0 | 120.3 | 120.5 | 119.9 |
| CPU % | 17.5 | 16.5 | 17.0 | 28.3 |
| Top threads CPU % | - | - | - | - |
| Memory MB | 86.8 | 51.2 | 77.0 | 197.8 |
| Draw p50 / p99 ms | 1.15 / 2.21 | 1.10 / 2.21 | 1.12 / 2.28 | 1.13 / 2.28 |
| Frame work p50 / p99 ms | 1.15 / 2.21 | 1.10 / 2.21 | 1.12 / 2.28 | 1.14 / 2.29 |
| Push to frame p50 / p99 ms | no samples | no samples | no samples | no samples |
| Push to frame (verified) p50 / p99 ms | no samples | no samples | no samples | no samples |
| Late frames | 0 | 0 | 0 | 0 |
| **anim_native_1000** |  |  |  |  |
| fps | 119.3 | 119.6 | 119.2 | 120.3 |
| CPU % | 50.1 | 50.5 | 50.3 | 65.7 |
| Top threads CPU % | - | - | - | - |
| Memory MB | 94.7 | 59.5 | 87.5 | 197.9 |
| Draw p50 / p99 ms | 3.63 / 6.48 | 3.83 / 6.59 | 3.96 / 6.44 | 4.17 / 5.68 |
| Frame work p50 / p99 ms | 3.63 / 6.48 | 3.83 / 6.59 | 3.96 / 6.44 | 4.18 / 5.68 |
| Push to frame p50 / p99 ms | no samples | no samples | no samples | no samples |
| Push to frame (verified) p50 / p99 ms | no samples | no samples | no samples | no samples |
| Late frames | 1 | 2 | 2 | 0 |
| **cooldown** |  |  |  |  |
| fps | 19.7 | 16.0 | 18.0 | 1.3 |
| CPU % | 6.9 | 5.8 | 6.0 | 1.5 |
| Top threads CPU % | - | - | - | - |
| Memory MB | 98.1 | 82.4 | 91.2 | 145.1 |
| Draw p50 / p99 ms | 0.90 / 5.69 | 1.61 / 20.64 | 0.81 / 5.51 | 4.61 / 6.54 |
| Frame work p50 / p99 ms | 0.90 / 5.69 | 1.61 / 20.64 | 0.81 / 5.51 | 4.62 / 6.54 |
| Push to frame p50 / p99 ms | no samples | no samples | no samples | no samples |
| Push to frame (verified) p50 / p99 ms | no samples | no samples | no samples | no samples |
| Late frames | 1 | 1 | 1 | 0 |

## Scenario: compute (3 runs each)

| Phase / metric | nsh-hybrid | nsh-rust | nsh-tsx | rust-gpui |
|---|---|---|---|---|
| Startup to first frame ms | 177 | 173 | 167 | 236 |
| Peak memory MB | 184.0 | 184.8 | 194.5 | 224.4 |
| **compute_100k** |  |  |  |  |
| fps | 0.1 | 0.1 | 0.1 | 0.0 |
| CPU % | 7.6 | 7.7 | 21.9 | 7.7 |
| Top threads CPU % | - | - | - | - |
| Memory MB | 130.5 | 126.5 | 143.8 | 145.9 |
| Draw p50 / p99 ms | 1.58 / 1.58 | 1.62 / 1.62 | 1.46 / 1.46 | 0.00 / 0.00 |
| Frame work p50 / p99 ms | 1.58 / 1.58 | 1.62 / 1.62 | 1.46 / 1.46 | 0.00 / 0.00 |
| Push to frame p50 / p99 ms | no samples | no samples | no samples | no samples |
| Push to frame (verified) p50 / p99 ms | no samples | no samples | no samples | no samples |
| Late frames | 0 | 0 | 0 | 0 |
| Compute agg_100k p50 / p95 ms | 0.83 / 0.96 | 0.81 / 0.86 | 27.27 / 28.44 | 0.82 / 0.87 |
| Compute ema_100k p50 / p95 ms | 1.04 / 1.06 | 1.03 / 1.04 | 30.85 / 32.28 | 1.03 / 1.06 |
| Compute json_5mb p50 / p95 ms | 66.20 / 68.73 | 65.84 / 70.27 | 76.48 / 78.96 | 65.44 / 69.27 |
| Compute sort_100k p50 / p95 ms | 14.99 / 16.42 | 15.36 / 16.48 | 116.27 / 119.47 | 15.46 / 16.01 |
| **compute_under_load** |  |  |  |  |
| fps | 107.1 | 109.4 | 106.4 | 102.2 |
| CPU % | 57.5 | 56.5 | 57.0 | 56.5 |
| Top threads CPU % | - | - | - | - |
| Memory MB | 184.0 | 184.8 | 194.5 | 224.4 |
| Draw p50 / p99 ms | 1.30 / 5.18 | 1.87 / 6.13 | 1.11 / 4.67 | 4.71 / 7.30 |
| Frame work p50 / p99 ms | 1.30 / 5.18 | 1.87 / 6.13 | 1.11 / 4.67 | 4.73 / 7.32 |
| Push to frame p50 / p99 ms | 4.2 / 11.9 | 4.3 / 12.1 | 3.8 / 22.5 | 9.2 / 14.9 |
| Push to frame (verified) p50 / p99 ms | 13.7 / 22.4 | 14.0 / 22.2 | 13.3 / 32.4 | 9.2 / 14.9 |
| Late frames | 0 | 1 | 0 | 2 |
| Compute agg_100k p50 / p95 ms | 0.44 / 0.87 | 0.45 / 0.85 | 18.13 / 22.78 | 0.65 / 0.90 |
| Compute ema_100k p50 / p95 ms | 1.04 / 1.04 | 0.63 / 0.63 | 30.31 / 30.31 | 0.00 / 0.00 |
| **cooldown** |  |  |  |  |
| fps | 2.3 | 2.3 | 2.3 | 5.3 |
| CPU % | 1.9 | 1.6 | 2.0 | 4.9 |
| Top threads CPU % | - | - | - | - |
| Memory MB | 161.1 | 169.2 | 179.5 | 169.2 |
| Draw p50 / p99 ms | 1.37 / 1.70 | 1.51 / 1.86 | 1.31 / 1.69 | 6.23 / 7.51 |
| Frame work p50 / p99 ms | 1.37 / 1.70 | 1.51 / 1.86 | 1.31 / 1.69 | 6.25 / 7.53 |
| Push to frame p50 / p99 ms | no samples | no samples | no samples | no samples |
| Push to frame (verified) p50 / p99 ms | no samples | no samples | no samples | no samples |
| Late frames | 0 | 0 | 0 | 0 |

## Scenario: interaction (3 runs each)

| Phase / metric | nsh-hybrid | nsh-rust | nsh-tsx | rust-gpui |
|---|---|---|---|---|
| Startup to first frame ms | 172 | 177 | 170 | 225 |
| Peak memory MB | 114.1 | 102.3 | 109.2 | 195.7 |
| **select_row** |  |  |  |  |
| fps | 5.0 | 5.0 | 5.1 | 4.9 |
| CPU % | 6.8 | 7.2 | 6.6 | 6.1 |
| Top threads CPU % | - | - | - | - |
| Memory MB | 98.4 | 73.7 | 88.2 | 169.5 |
| Draw p50 / p99 ms | 3.06 / 7.13 | 3.04 / 6.45 | 2.97 / 3.79 | 7.43 / 18.71 |
| Frame work p50 / p99 ms | 3.06 / 7.13 | 3.04 / 6.45 | 2.97 / 3.79 | 7.45 / 18.73 |
| Trigger to frame p50 / p99 ms | 9.7 / 14.6 | 11.0 / 14.6 | 9.5 / 13.3 | 12.1 / 22.8 |
| Trigger to frame (verified) p50 / p99 ms | 217.7 / 223.4 | 218.8 / 223.5 | 217.7 / 222.2 | 12.1 / 22.8 |
| Late frames | 0 | 0 | 0 | 2 |
| **switch_tab** |  |  |  |  |
| fps | 5.2 | 31.0 | 5.0 | 2.4 |
| CPU % | 19.6 | 20.7 | 19.5 | 4.7 |
| Top threads CPU % | - | - | - | - |
| Memory MB | 108.6 | 72.1 | 97.3 | 172.3 |
| Draw p50 / p99 ms | 1.13 / 21.87 | 1.12 / 28.64 | 8.37 / 22.14 | 14.72 / 28.29 |
| Frame work p50 / p99 ms | 1.13 / 21.87 | 1.12 / 28.64 | 8.37 / 22.14 | 14.73 / 28.31 |
| Trigger to frame p50 / p99 ms | 67.5 / 76.9 | 55.8 / 67.7 | 65.6 / 76.9 | 17.3 / 32.9 |
| Trigger to frame (verified) p50 / p99 ms | 71.1 / 80.3 | 56.7 / 68.6 | 70.4 / 81.1 | 17.3 / 32.9 |
| Late frames | 25 | 25 | 25 | 13 |
| **filter_50k** |  |  |  |  |
| fps | 19.3 | 12.8 | 18.9 | 3.9 |
| CPU % | 20.5 | 17.6 | 23.1 | 6.5 |
| Top threads CPU % | - | - | - | - |
| Memory MB | 103.2 | 79.6 | 93.5 | 173.3 |
| Draw p50 / p99 ms | 0.47 / 5.61 | 0.61 / 7.55 | 0.45 / 5.09 | 4.80 / 13.98 |
| Frame work p50 / p99 ms | 0.47 / 5.61 | 0.61 / 7.55 | 0.45 / 5.09 | 4.82 / 13.99 |
| Trigger to frame p50 / p99 ms | 41.7 / 47.0 | 35.7 / 42.5 | 49.7 / 54.3 | 15.4 / 24.5 |
| Trigger to frame (verified) p50 / p99 ms | 44.2 / 51.0 | 38.5 / 47.7 | 51.2 / 60.3 | 15.4 / 24.5 |
| Late frames | 0 | 1 | 1 | 6 |
| **select_under_load** |  |  |  |  |
| fps | 114.5 | 116.1 | 117.2 | 103.2 |
| CPU % | 48.1 | 39.8 | 46.5 | 57.8 |
| Top threads CPU % | - | - | - | - |
| Memory MB | 113.1 | 102.3 | 109.2 | 195.7 |
| Draw p50 / p99 ms | 0.96 / 7.32 | 0.94 / 7.12 | 0.95 / 7.33 | 4.74 / 6.30 |
| Frame work p50 / p99 ms | 0.96 / 7.32 | 0.94 / 7.12 | 0.95 / 7.33 | 4.76 / 6.32 |
| Trigger to frame p50 / p99 ms | 3.5 / 14.6 | 2.7 / 13.3 | 3.4 / 14.5 | 8.6 / 13.8 |
| Trigger to frame (verified) p50 / p99 ms | 13.2 / 24.4 | 12.4 / 22.1 | 13.0 / 24.6 | 8.6 / 13.8 |
| Late frames | 6 | 7 | 7 | 1 |
| **cooldown** |  |  |  |  |
| fps | 3.0 | 3.0 | 3.0 | 4.7 |
| CPU % | 3.2 | 2.3 | 3.5 | 5.1 |
| Top threads CPU % | - | - | - | - |
| Memory MB | 109.4 | 95.8 | 102.8 | 140.7 |
| Draw p50 / p99 ms | 1.43 / 9.85 | 1.22 / 10.51 | 1.36 / 10.58 | 6.46 / 11.88 |
| Frame work p50 / p99 ms | 1.43 / 9.85 | 1.22 / 10.51 | 1.36 / 10.58 | 6.47 / 11.90 |
| Trigger to frame p50 / p99 ms | no samples | no samples | no samples | no samples |
| Trigger to frame (verified) p50 / p99 ms | no samples | no samples | no samples | no samples |
| Late frames | 1 | 1 | 1 | 1 |

## Scenario: quotes (3 runs each)

| Phase / metric | nsh-hybrid | nsh-rust | nsh-tsx | rust-gpui |
|---|---|---|---|---|
| Startup to first frame ms | 181 | 177 | 201 | 242 |
| Peak memory MB | 209.0 | 213.8 | 216.1 | 208.0 |
| **idle** |  |  |  |  |
| fps | 0.1 | 0.1 | 0.1 | 0.0 |
| CPU % | 1.0 | 0.9 | 1.1 | 1.2 |
| Top threads CPU % | - | - | - | - |
| Memory MB | 92.0 | 66.5 | 82.0 | 109.5 |
| Draw p50 / p99 ms | 1.53 / 1.53 | 1.57 / 1.57 | 1.47 / 1.47 | 0.00 / 0.00 |
| Frame work p50 / p99 ms | 1.53 / 1.53 | 1.57 / 1.57 | 1.47 / 1.47 | 0.00 / 0.00 |
| Push to frame p50 / p99 ms | no samples | no samples | no samples | no samples |
| Push to frame (verified) p50 / p99 ms | no samples | no samples | no samples | no samples |
| Late frames | 0 | 0 | 0 | 0 |
| **r200** |  |  |  |  |
| fps | 108.9 | 109.0 | 108.9 | 102.5 |
| CPU % | 55.2 | 55.1 | 55.2 | 56.1 |
| Top threads CPU % | - | - | - | - |
| Memory MB | 144.0 | 135.4 | 131.7 | 190.8 |
| Draw p50 / p99 ms | 1.63 / 6.68 | 1.88 / 8.36 | 1.63 / 6.72 | 4.72 / 6.88 |
| Frame work p50 / p99 ms | 1.63 / 6.68 | 1.88 / 8.36 | 1.63 / 6.72 | 4.74 / 6.89 |
| Push to frame p50 / p99 ms | 4.1 / 12.8 | 4.1 / 12.8 | 4.1 / 13.0 | 8.9 / 14.3 |
| Push to frame (verified) p50 / p99 ms | 13.4 / 23.1 | 13.4 / 23.0 | 13.4 / 23.2 | 8.9 / 14.3 |
| Late frames | 0 | 13 | 1 | 1 |
| **r1000** |  |  |  |  |
| fps | 109.8 | 109.9 | 104.7 | 102.9 |
| CPU % | 57.3 | 56.2 | 56.9 | 56.1 |
| Top threads CPU % | - | - | - | - |
| Memory MB | 155.1 | 142.8 | 142.9 | 191.8 |
| Draw p50 / p99 ms | 1.25 / 3.69 | 1.71 / 4.31 | 1.28 / 3.72 | 4.76 / 7.02 |
| Frame work p50 / p99 ms | 1.25 / 3.69 | 1.71 / 4.31 | 1.28 / 3.72 | 4.77 / 7.04 |
| Push to frame p50 / p99 ms | 4.3 / 11.8 | 4.3 / 11.1 | 4.3 / 11.9 | 8.7 / 14.7 |
| Push to frame (verified) p50 / p99 ms | 13.8 / 22.6 | 14.1 / 21.8 | 14.0 / 22.4 | 8.7 / 14.7 |
| Late frames | 0 | 0 | 0 | 0 |
| **r5000** |  |  |  |  |
| fps | 102.2 | 102.6 | 101.6 | 103.8 |
| CPU % | 64.8 | 62.4 | 64.6 | 56.3 |
| Top threads CPU % | - | - | - | - |
| Memory MB | 151.0 | 135.5 | 139.5 | 192.8 |
| Draw p50 / p99 ms | 1.06 / 2.39 | 1.33 / 3.07 | 1.09 / 2.41 | 4.00 / 7.21 |
| Frame work p50 / p99 ms | 1.06 / 2.39 | 1.33 / 3.07 | 1.09 / 2.41 | 4.00 / 7.22 |
| Push to frame p50 / p99 ms | 4.7 / 11.3 | 4.4 / 10.5 | 4.5 / 11.3 | 9.2 / 14.8 |
| Push to frame (verified) p50 / p99 ms | 14.5 / 21.8 | 14.5 / 21.1 | 14.5 / 21.4 | 9.2 / 14.8 |
| Late frames | 0 | 0 | 0 | 2 |
| **r5000_scroll** |  |  |  |  |
| fps | 333.6 | 330.8 | 328.6 | 119.9 |
| CPU % | 77.6 | 75.4 | 77.4 | 60.0 |
| Top threads CPU % | - | - | - | - |
| Memory MB | 175.8 | 176.8 | 173.7 | 207.6 |
| Draw p50 / p99 ms | 0.34 / 1.91 | 0.40 / 2.58 | 0.33 / 1.99 | 3.95 / 7.24 |
| Frame work p50 / p99 ms | 0.34 / 1.91 | 0.40 / 2.58 | 0.33 / 1.99 | 3.95 / 7.27 |
| Push to frame p50 / p99 ms | 3.2 / 9.2 | 2.8 / 7.8 | 3.1 / 10.2 | 8.8 / 14.7 |
| Push to frame (verified) p50 / p99 ms | 6.1 / 14.3 | 6.1 / 13.1 | 5.7 / 13.2 | 8.8 / 14.7 |
| Late frames | 2 | 2 | 2 | 2 |
| **r20000** |  |  |  |  |
| fps | 100.8 | 100.9 | 100.7 | 103.6 |
| CPU % | 91.2 | 76.0 | 91.1 | 56.4 |
| Top threads CPU % | - | - | - | - |
| Memory MB | 209.0 | 213.8 | 216.1 | 208.0 |
| Draw p50 / p99 ms | 1.29 / 2.02 | 1.41 / 2.08 | 1.29 / 2.04 | 4.10 / 8.20 |
| Frame work p50 / p99 ms | 1.29 / 2.02 | 1.41 / 2.08 | 1.29 / 2.04 | 4.10 / 8.22 |
| Push to frame p50 / p99 ms | 6.8 / 9.7 | 5.5 / 8.2 | 6.9 / 9.9 | 8.0 / 16.1 |
| Push to frame (verified) p50 / p99 ms | 16.9 / 20.8 | 15.4 / 19.4 | 16.9 / 21.4 | 8.0 / 16.1 |
| Late frames | 0 | 0 | 0 | 8 |
| **cooldown** |  |  |  |  |
| fps | 0.8 | 0.6 | 0.6 | 2.8 |
| CPU % | 1.3 | 1.0 | 1.3 | 3.6 |
| Top threads CPU % | - | - | - | - |
| Memory MB | 202.0 | 207.1 | 209.2 | 152.8 |
| Draw p50 / p99 ms | 1.45 / 2.56 | 1.07 / 3.85 | 1.19 / 3.81 | 7.09 / 8.74 |
| Frame work p50 / p99 ms | 1.45 / 2.56 | 1.07 / 3.85 | 1.19 / 3.81 | 7.10 / 8.75 |
| Push to frame p50 / p99 ms | no samples | no samples | no samples | no samples |
| Push to frame (verified) p50 / p99 ms | no samples | no samples | no samples | no samples |
| Late frames | 0 | 0 | 0 | 2 |
