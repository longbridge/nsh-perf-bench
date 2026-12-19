# NSH performance benchmark results (macos-20261219-rerun-nsh-0.10.1)

With several runs each cell is the median of the per-run statistics; with one run it is that run's value. CPU: one core = 100%.

Latency is from the update (or trigger) to the end of the first frame drawn after it, not physical scan-out. "verified" only counts a frame once the main thread has applied the commit carrying the update (NSH hosts); late frames only cover the work of the frames that were collected.

Implementations: `nsh-*` run on the platform's native NSH backend (Linux: GTK 4, macOS: AppKit, Windows: Win32 + Direct2D); `nsh-*-gpui` on nsh-platform-gpui; `rust-gpui` is plain gpui-kit on gpui-fast 0.1.10. In the quotes scenario fps reflects how often each implementation redraws, not its throughput: compare CPU.

## Scenario: interaction (3 runs each)

| Phase / metric | nsh-hybrid | nsh-rust | nsh-tsx | rust-gpui |
|---|---|---|---|---|
| Startup to first frame ms | 173 | 183 | 174 | 241 |
| Peak memory MB | 114.4 | 100.3 | 106.9 | 195.6 |
| **select_row** |  |  |  |  |
| fps | 5.0 | 5.1 | 5.0 | 4.9 |
| CPU % | 6.5 | 7.3 | 6.6 | 6.1 |
| Top threads CPU % | - | - | - | - |
| Memory MB | 97.2 | 73.1 | 87.6 | 169.4 |
| Draw p50 / p99 ms | 2.88 / 4.31 | 2.94 / 7.71 | 2.91 / 5.16 | 7.45 / 18.96 |
| Frame work p50 / p99 ms | 2.88 / 4.31 | 2.94 / 7.71 | 2.91 / 5.16 | 7.47 / 18.98 |
| Trigger to frame p50 / p99 ms | 9.7 / 13.2 | 11.1 / 13.8 | 9.4 / 13.1 | 12.4 / 25.4 |
| Trigger to frame (verified) p50 / p99 ms | 9.7 / 13.2 | 11.1 / 13.8 | 9.4 / 13.1 | 12.4 / 25.4 |
| Late frames | 0 | 0 | 0 | 2 |
| **switch_tab** |  |  |  |  |
| fps | 5.2 | 28.9 | 5.3 | 2.4 |
| CPU % | 19.5 | 20.2 | 19.3 | 4.7 |
| Top threads CPU % | - | - | - | - |
| Memory MB | 107.0 | 71.9 | 91.0 | 172.2 |
| Draw p50 / p99 ms | 1.17 / 21.53 | 1.12 / 28.19 | 1.09 / 24.53 | 16.31 / 25.13 |
| Frame work p50 / p99 ms | 1.17 / 21.53 | 1.12 / 28.19 | 1.09 / 24.53 | 16.33 / 25.15 |
| Trigger to frame p50 / p99 ms | 27.1 / 75.5 | 57.0 / 65.5 | 54.8 / 75.6 | 19.3 / 28.6 |
| Trigger to frame (verified) p50 / p99 ms | 27.1 / 75.5 | 57.0 / 65.5 | 54.8 / 75.6 | 19.3 / 28.6 |
| Late frames | 25 | 25 | 25 | 13 |
| **filter_50k** |  |  |  |  |
| fps | 19.9 | 13.0 | 19.4 | 3.9 |
| CPU % | 20.5 | 17.7 | 22.9 | 6.5 |
| Top threads CPU % | - | - | - | - |
| Memory MB | 102.1 | 79.6 | 96.0 | 173.4 |
| Draw p50 / p99 ms | 0.44 / 5.72 | 0.62 / 7.72 | 0.41 / 5.19 | 4.74 / 17.79 |
| Frame work p50 / p99 ms | 0.44 / 5.72 | 0.62 / 7.72 | 0.41 / 5.19 | 4.76 / 17.81 |
| Trigger to frame p50 / p99 ms | 41.9 / 45.6 | 36.5 / 44.0 | 49.2 / 54.5 | 15.7 / 30.7 |
| Trigger to frame (verified) p50 / p99 ms | 41.9 / 45.6 | 36.5 / 44.0 | 49.2 / 54.5 | 15.7 / 30.7 |
| Late frames | 1 | 1 | 1 | 6 |
| **select_under_load** |  |  |  |  |
| fps | 113.8 | 116.0 | 117.6 | 103.1 |
| CPU % | 48.5 | 41.4 | 48.4 | 58.2 |
| Top threads CPU % | - | - | - | - |
| Memory MB | 114.4 | 100.3 | 106.9 | 195.6 |
| Draw p50 / p99 ms | 0.98 / 7.10 | 0.97 / 7.19 | 0.95 / 6.93 | 4.74 / 6.16 |
| Frame work p50 / p99 ms | 0.98 / 7.10 | 0.97 / 7.19 | 0.95 / 6.93 | 4.75 / 6.17 |
| Trigger to frame p50 / p99 ms | 3.6 / 14.3 | 2.8 / 13.1 | 3.4 / 12.8 | 8.8 / 13.9 |
| Trigger to frame (verified) p50 / p99 ms | 3.6 / 14.4 | 2.8 / 13.5 | 3.5 / 13.2 | 8.8 / 13.9 |
| Late frames | 7 | 9 | 7 | 1 |
| **cooldown** |  |  |  |  |
| fps | 3.0 | 3.0 | 3.0 | 5.0 |
| CPU % | 3.0 | 2.5 | 3.4 | 5.1 |
| Top threads CPU % | - | - | - | - |
| Memory MB | 108.8 | 95.1 | 101.5 | 140.5 |
| Draw p50 / p99 ms | 1.27 / 9.41 | 1.22 / 11.40 | 1.42 / 10.56 | 6.73 / 12.45 |
| Frame work p50 / p99 ms | 1.27 / 9.41 | 1.22 / 11.40 | 1.42 / 10.56 | 6.74 / 12.46 |
| Trigger to frame p50 / p99 ms | no samples | no samples | no samples | no samples |
| Trigger to frame (verified) p50 / p99 ms | no samples | no samples | no samples | no samples |
| Late frames | 1 | 1 | 1 | 1 |

## Scenario: quotes (3 runs each)

| Phase / metric | nsh-hybrid | nsh-rust | nsh-tsx | rust-gpui |
|---|---|---|---|---|
| Startup to first frame ms | 176 | 178 | 175 | 243 |
| Peak memory MB | 208.1 | 215.4 | 191.6 | 208.4 |
| **idle** |  |  |  |  |
| fps | 0.1 | 0.1 | 0.1 | 0.0 |
| CPU % | 1.0 | 0.8 | 1.1 | 1.2 |
| Top threads CPU % | - | - | - | - |
| Memory MB | 91.4 | 65.9 | 81.4 | 109.0 |
| Draw p50 / p99 ms | 1.60 / 1.60 | 1.67 / 1.67 | 1.52 / 1.52 | 0.00 / 0.00 |
| Frame work p50 / p99 ms | 1.60 / 1.60 | 1.67 / 1.67 | 1.52 / 1.52 | 0.00 / 0.00 |
| Push to frame p50 / p99 ms | no samples | no samples | no samples | no samples |
| Push to frame (verified) p50 / p99 ms | no samples | no samples | no samples | no samples |
| Late frames | 0 | 0 | 0 | 0 |
| **r200** |  |  |  |  |
| fps | 103.2 | 109.0 | 108.8 | 103.0 |
| CPU % | 55.1 | 55.5 | 55.1 | 56.2 |
| Top threads CPU % | - | - | - | - |
| Memory MB | 143.9 | 135.0 | 132.4 | 194.8 |
| Draw p50 / p99 ms | 1.69 / 6.55 | 1.86 / 8.34 | 1.66 / 6.73 | 4.76 / 6.94 |
| Frame work p50 / p99 ms | 1.69 / 6.55 | 1.86 / 8.34 | 1.66 / 6.73 | 4.78 / 6.96 |
| Push to frame p50 / p99 ms | 4.1 / 13.1 | 4.1 / 12.7 | 4.1 / 13.3 | 8.4 / 14.2 |
| Push to frame (verified) p50 / p99 ms | 4.1 / 13.1 | 4.1 / 12.7 | 4.1 / 13.3 | 8.4 / 14.2 |
| Late frames | 1 | 12 | 1 | 1 |
| **r1000** |  |  |  |  |
| fps | 110.0 | 109.8 | 102.2 | 102.5 |
| CPU % | 57.6 | 56.2 | 57.5 | 56.4 |
| Top threads CPU % | - | - | - | - |
| Memory MB | 153.0 | 140.3 | 145.0 | 195.1 |
| Draw p50 / p99 ms | 1.22 / 3.65 | 1.79 / 4.39 | 1.37 / 3.94 | 4.73 / 7.13 |
| Frame work p50 / p99 ms | 1.22 / 3.65 | 1.79 / 4.39 | 1.37 / 3.94 | 4.74 / 7.14 |
| Push to frame p50 / p99 ms | 4.3 / 12.2 | 4.3 / 12.0 | 4.4 / 12.7 | 8.6 / 14.5 |
| Push to frame (verified) p50 / p99 ms | 4.3 / 12.2 | 4.3 / 12.0 | 4.4 / 12.7 | 8.6 / 14.5 |
| Late frames | 0 | 1 | 0 | 1 |
| **r5000** |  |  |  |  |
| fps | 101.8 | 102.6 | 101.6 | 102.9 |
| CPU % | 65.0 | 62.3 | 65.0 | 56.3 |
| Top threads CPU % | - | - | - | - |
| Memory MB | 154.8 | 138.5 | 144.0 | 196.0 |
| Draw p50 / p99 ms | 1.08 / 2.45 | 1.33 / 3.11 | 1.09 / 2.55 | 4.19 / 7.15 |
| Frame work p50 / p99 ms | 1.08 / 2.45 | 1.33 / 3.11 | 1.09 / 2.55 | 4.19 / 7.18 |
| Push to frame p50 / p99 ms | 4.6 / 11.1 | 4.3 / 10.8 | 4.5 / 11.8 | 8.4 / 15.0 |
| Push to frame (verified) p50 / p99 ms | 4.6 / 11.1 | 4.3 / 10.8 | 4.5 / 11.8 | 8.4 / 15.0 |
| Late frames | 0 | 0 | 0 | 0 |
| **r5000_scroll** |  |  |  |  |
| fps | 333.2 | 330.9 | 332.3 | 119.9 |
| CPU % | 77.1 | 77.0 | 77.7 | 60.3 |
| Top threads CPU % | - | - | - | - |
| Memory MB | 175.4 | 180.0 | 163.5 | 207.7 |
| Draw p50 / p99 ms | 0.34 / 1.85 | 0.40 / 2.61 | 0.32 / 1.93 | 3.96 / 7.35 |
| Frame work p50 / p99 ms | 0.34 / 1.85 | 0.40 / 2.61 | 0.32 / 1.93 | 3.96 / 7.38 |
| Push to frame p50 / p99 ms | 3.3 / 8.6 | 3.1 / 8.6 | 3.3 / 8.3 | 8.3 / 14.2 |
| Push to frame (verified) p50 / p99 ms | 4.0 / 10.4 | 4.0 / 9.3 | 4.0 / 9.9 | 8.3 / 14.2 |
| Late frames | 2 | 2 | 1 | 2 |
| **r20000** |  |  |  |  |
| fps | 100.8 | 100.8 | 100.8 | 102.9 |
| CPU % | 91.6 | 75.9 | 91.4 | 56.2 |
| Top threads CPU % | - | - | - | - |
| Memory MB | 208.1 | 215.4 | 191.6 | 208.4 |
| Draw p50 / p99 ms | 1.33 / 2.00 | 1.39 / 2.17 | 1.30 / 2.12 | 4.21 / 7.64 |
| Frame work p50 / p99 ms | 1.33 / 2.00 | 1.39 / 2.17 | 1.30 / 2.12 | 4.21 / 7.67 |
| Push to frame p50 / p99 ms | 7.0 / 10.0 | 5.4 / 8.1 | 6.9 / 9.8 | 8.4 / 15.4 |
| Push to frame (verified) p50 / p99 ms | 7.0 / 12.5 | 5.4 / 10.4 | 7.0 / 11.7 | 8.4 / 15.4 |
| Late frames | 0 | 0 | 0 | 0 |
| **cooldown** |  |  |  |  |
| fps | 0.8 | 0.6 | 0.8 | 3.2 |
| CPU % | 1.3 | 1.1 | 1.3 | 3.5 |
| Top threads CPU % | - | - | - | - |
| Memory MB | 201.6 | 208.7 | 188.5 | 153.1 |
| Draw p50 / p99 ms | 2.12 / 2.54 | 1.12 / 4.26 | 1.72 / 2.66 | 6.54 / 7.46 |
| Frame work p50 / p99 ms | 2.12 / 2.54 | 1.12 / 4.26 | 1.72 / 2.66 | 6.57 / 7.47 |
| Push to frame p50 / p99 ms | no samples | no samples | no samples | no samples |
| Push to frame (verified) p50 / p99 ms | no samples | no samples | no samples | no samples |
| Late frames | 0 | 0 | 0 | 0 |
