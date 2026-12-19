# NSH performance benchmark results (macos-20261219-rerun-before-d3655d3)

With several runs each cell is the median of the per-run statistics; with one run it is that run's value. CPU: one core = 100%.

Latency is from the update (or trigger) to the end of the first frame drawn after it, not physical scan-out. "verified" only counts a frame once the main thread has applied the commit carrying the update (NSH hosts); late frames only cover the work of the frames that were collected.

Implementations: `nsh-*` run on the platform's native NSH backend (Linux: GTK 4, macOS: AppKit, Windows: Win32 + Direct2D); `nsh-*-gpui` on nsh-platform-gpui; `rust-gpui` is plain gpui-kit on gpui-fast 0.1.10. In the quotes scenario fps reflects how often each implementation redraws, not its throughput: compare CPU.

## Scenario: interaction (3 runs each)

| Phase / metric | nsh-hybrid | nsh-rust | nsh-tsx |
|---|---|---|---|
| Startup to first frame ms | 170 | 215 | 198 |
| Peak memory MB | 80.8 | 72.9 | 73.7 |
| **select_row** |  |  |  |
| fps | 5.0 | 4.9 | 4.9 |
| CPU % | 8.3 | 8.1 | 9.0 |
| Top threads CPU % | - | - | - |
| Memory MB | 79.1 | 53.4 | 68.8 |
| Draw p50 / p99 ms | 5.66 / 19.19 | 6.02 / 18.90 | 5.67 / 19.49 |
| Frame work p50 / p99 ms | 5.66 / 19.19 | 6.02 / 18.90 | 5.67 / 19.49 |
| Trigger to frame p50 / p99 ms | 13.8 / 19.4 | 14.2 / 34.7 | 13.4 / 15.5 |
| Trigger to frame (verified) p50 / p99 ms | 13.8 / 19.4 | 14.2 / 34.7 | 13.4 / 15.5 |
| Late frames | 1 | 1 | 1 |
| **switch_tab** |  |  |  |
| fps | 2.6 | 2.5 | 2.6 |
| CPU % | 22.1 | 21.0 | 22.3 |
| Top threads CPU % | - | - | - |
| Memory MB | 73.1 | 61.2 | 66.2 |
| Draw p50 / p99 ms | 28.29 / 33.62 | 33.10 / 42.26 | 27.86 / 33.42 |
| Frame work p50 / p99 ms | 28.29 / 33.62 | 33.10 / 42.26 | 27.86 / 33.42 |
| Trigger to frame p50 / p99 ms | 91.0 / 99.6 | 81.7 / 90.5 | 91.3 / 97.6 |
| Trigger to frame (verified) p50 / p99 ms | 91.0 / 99.6 | 81.7 / 90.5 | 91.3 / 97.6 |
| Late frames | 25 | 25 | 25 |
| **filter_50k** |  |  |  |
| fps | 7.8 | 4.0 | 7.8 |
| CPU % | 17.3 | 15.2 | 21.1 |
| Top threads CPU % | - | - | - |
| Memory MB | 77.5 | 72.1 | 70.6 |
| Draw p50 / p99 ms | 1.88 / 15.04 | 5.71 / 24.51 | 1.59 / 13.76 |
| Frame work p50 / p99 ms | 1.88 / 15.04 | 5.71 / 24.51 | 1.59 / 13.76 |
| Trigger to frame p50 / p99 ms | 40.4 / 53.6 | 33.7 / 45.8 | 48.8 / 67.9 |
| Trigger to frame (verified) p50 / p99 ms | 40.4 / 59.6 | 33.9 / 63.3 | 49.0 / 67.9 |
| Late frames | 2 | 2 | 2 |
| **select_under_load** |  |  |  |
| fps | 109.7 | 112.8 | 109.9 |
| CPU % | 52.7 | 46.7 | 52.2 |
| Top threads CPU % | - | - | - |
| Memory MB | 80.5 | 72.9 | 73.7 |
| Draw p50 / p99 ms | 1.81 / 5.66 | 1.91 / 6.03 | 1.84 / 5.58 |
| Frame work p50 / p99 ms | 1.81 / 5.66 | 1.91 / 6.03 | 1.84 / 5.58 |
| Trigger to frame p50 / p99 ms | 4.2 / 19.5 | 3.6 / 13.1 | 4.0 / 22.0 |
| Trigger to frame (verified) p50 / p99 ms | 4.2 / 19.5 | 3.7 / 13.1 | 4.1 / 22.0 |
| Late frames | 1 | 1 | 2 |
| **cooldown** |  |  |  |
| fps | 2.3 | 2.3 | 2.3 |
| CPU % | 3.7 | 2.8 | 3.5 |
| Top threads CPU % | - | - | - |
| Memory MB | 79.8 | 72.0 | 72.7 |
| Draw p50 / p99 ms | 0.82 / 21.58 | 0.64 / 26.83 | 0.75 / 20.17 |
| Frame work p50 / p99 ms | 0.82 / 21.58 | 0.64 / 26.83 | 0.75 / 20.17 |
| Trigger to frame p50 / p99 ms | no samples | no samples | no samples |
| Trigger to frame (verified) p50 / p99 ms | no samples | no samples | no samples |
| Late frames | 1 | 1 | 1 |

## Scenario: quotes (3 runs each)

| Phase / metric | nsh-hybrid | nsh-rust | nsh-tsx |
|---|---|---|---|
| Startup to first frame ms | 167 | 168 | 193 |
| Peak memory MB | 118.0 | 90.2 | 109.0 |
| **idle** |  |  |  |
| fps | 0.1 | 0.1 | 0.1 |
| CPU % | 0.8 | 0.8 | 0.9 |
| Top threads CPU % | - | - | - |
| Memory MB | 75.2 | 47.0 | 64.9 |
| Draw p50 / p99 ms | 3.49 / 3.49 | 3.82 / 3.82 | 3.97 / 3.97 |
| Frame work p50 / p99 ms | 3.49 / 3.49 | 3.82 / 3.82 | 3.97 / 3.97 |
| Push to frame p50 / p99 ms | no samples | no samples | no samples |
| Push to frame (verified) p50 / p99 ms | no samples | no samples | no samples |
| Late frames | 0 | 0 | 0 |
| **r200** |  |  |  |
| fps | 106.3 | 108.6 | 106.5 |
| CPU % | 49.8 | 49.3 | 49.7 |
| Top threads CPU % | - | - | - |
| Memory MB | 88.0 | 65.1 | 79.0 |
| Draw p50 / p99 ms | 1.75 / 5.42 | 1.97 / 6.54 | 1.73 / 5.50 |
| Frame work p50 / p99 ms | 1.75 / 5.42 | 1.97 / 6.54 | 1.73 / 5.50 |
| Push to frame p50 / p99 ms | 5.0 / 14.3 | 5.0 / 14.0 | 4.9 / 14.1 |
| Push to frame (verified) p50 / p99 ms | 5.0 / 14.3 | 5.0 / 14.0 | 4.9 / 14.1 |
| Late frames | 1 | 1 | 1 |
| **r1000** |  |  |  |
| fps | 107.7 | 108.2 | 107.8 |
| CPU % | 51.1 | 50.0 | 51.1 |
| Top threads CPU % | - | - | - |
| Memory MB | 89.1 | 66.7 | 80.5 |
| Draw p50 / p99 ms | 1.75 / 4.61 | 1.79 / 5.82 | 1.71 / 4.79 |
| Frame work p50 / p99 ms | 1.75 / 4.61 | 1.79 / 5.82 | 1.71 / 4.79 |
| Push to frame p50 / p99 ms | 5.1 / 13.7 | 5.1 / 14.2 | 5.0 / 13.9 |
| Push to frame (verified) p50 / p99 ms | 5.1 / 13.7 | 5.1 / 14.2 | 5.0 / 13.9 |
| Late frames | 0 | 0 | 0 |
| **r5000** |  |  |  |
| fps | 101.4 | 102.0 | 101.4 |
| CPU % | 53.6 | 53.0 | 53.2 |
| Top threads CPU % | - | - | - |
| Memory MB | 89.7 | 64.7 | 79.8 |
| Draw p50 / p99 ms | 1.63 / 3.64 | 2.00 / 4.43 | 1.62 / 3.67 |
| Frame work p50 / p99 ms | 1.63 / 3.64 | 2.00 / 4.43 | 1.62 / 3.67 |
| Push to frame p50 / p99 ms | 5.1 / 10.9 | 5.2 / 10.6 | 5.0 / 11.1 |
| Push to frame (verified) p50 / p99 ms | 5.1 / 10.9 | 5.2 / 10.6 | 5.0 / 11.1 |
| Late frames | 0 | 0 | 0 |
| **r5000_scroll** |  |  |  |
| fps | 331.0 | 329.6 | 333.2 |
| CPU % | 68.4 | 67.7 | 68.8 |
| Top threads CPU % | - | - | - |
| Memory MB | 118.0 | 90.2 | 109.0 |
| Draw p50 / p99 ms | 0.30 / 3.18 | 0.38 / 3.50 | 0.31 / 3.14 |
| Frame work p50 / p99 ms | 0.30 / 3.18 | 0.38 / 3.50 | 0.31 / 3.14 |
| Push to frame p50 / p99 ms | 3.6 / 7.4 | 2.5 / 7.0 | 3.3 / 8.6 |
| Push to frame (verified) p50 / p99 ms | 4.2 / 9.7 | 4.0 / 9.2 | 4.1 / 10.0 |
| Late frames | 0 | 0 | 0 |
| **r20000** |  |  |  |
| fps | 112.2 | 112.3 | 112.2 |
| CPU % | 92.8 | 67.3 | 92.5 |
| Top threads CPU % | - | - | - |
| Memory MB | 115.0 | 86.5 | 105.7 |
| Draw p50 / p99 ms | 2.03 / 3.60 | 1.92 / 3.46 | 1.92 / 3.70 |
| Frame work p50 / p99 ms | 2.03 / 3.60 | 1.92 / 3.46 | 1.92 / 3.70 |
| Push to frame p50 / p99 ms | 8.8 / 12.8 | 6.4 / 9.6 | 8.7 / 13.1 |
| Push to frame (verified) p50 / p99 ms | 9.0 / 12.8 | 6.5 / 9.9 | 8.9 / 13.2 |
| Late frames | 0 | 0 | 0 |
| **cooldown** |  |  |  |
| fps | 0.8 | 0.8 | 0.6 |
| CPU % | 1.6 | 1.1 | 2.1 |
| Top threads CPU % | - | - | - |
| Memory MB | 106.9 | 78.2 | 97.8 |
| Draw p50 / p99 ms | 0.84 / 2.78 | 0.83 / 2.35 | 0.81 / 2.62 |
| Frame work p50 / p99 ms | 0.84 / 2.78 | 0.83 / 2.35 | 0.81 / 2.62 |
| Push to frame p50 / p99 ms | no samples | no samples | no samples |
| Push to frame (verified) p50 / p99 ms | no samples | no samples | no samples |
| Late frames | 0 | 0 | 0 |
