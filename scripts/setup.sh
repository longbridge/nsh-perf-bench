#!/bin/bash
# 准备基准用的 NSH：v0.10.1（与 crates.io 上的 0.10.1 同源）+ 诊断补丁，放在 vendor/nsh。
# 再构建 NSH CLI（打 TSX 包用）、两个基准程序。用法：scripts/setup.sh
set -e
cd "$(dirname "$0")/.."
NSH_REV=v0.10.1
if [ ! -d vendor/nsh/.git ]; then
  git clone https://github.com/longbridge/nsh.git vendor/nsh
fi
git -C vendor/nsh fetch -q --tags origin
git -C vendor/nsh checkout -q -f "$NSH_REV"
# 补丁新增的文件（nsh-core/src/diag.rs）不随 checkout 还原，先清掉，重跑时补丁才能再打上
git -C vendor/nsh clean -fdq
# nsh-001（Rust 组件累计约 100 万次更新后冻结）已在上游修复（end_updates 里 reset_runs），0.10.1 不再需要
# 诊断计数器、提交版本探针与帧钩子（宿主代码依赖其中的 nsh_core::diag）。0.10.1 版接了引擎提交、
# macOS 与 Linux 原生后端；Windows 后端的帧钩子（旧版 nsh-003）尚未移植
git -C vendor/nsh apply "$PWD/patches/nsh-0.10-perf-diagnostics.patch"
# NSH 仓库的 rust-toolchain.toml 会触发 rustup 升级并装移动端 target，这里固定用本机 stable
export RUSTUP_TOOLCHAIN=${RUSTUP_TOOLCHAIN:-stable}
cargo build --release --manifest-path vendor/nsh/Cargo.toml -p nsh-cli
# TSX 基准包
vendor/nsh/target/release/nsh build nsh-app/app/App.tsx -o nsh-app/out/app
# 纯 Rust（gpui-kit）基准
cargo build --release -p bench-rust
# NSH 基准（纯 TSX / TSX + Rust 模块 / NSH Rust 界面 三种模式同一个二进制）。先构建 GPUI 对照版，
# 再单独构建原生版：同一次 cargo 调用里 feature 会合并，原生版就会把 GPUI 也链进来
CARGO_TARGET_DIR=target-nsh cargo build --release --manifest-path nsh-app/Cargo.toml --features gpui --bin bench-nsh-gpui
CARGO_TARGET_DIR=target-nsh cargo build --release --manifest-path nsh-app/Cargo.toml --bin bench-nsh
echo "准备完成。冒烟：BENCH_QUICK=1 scripts/run.sh 1（约 5 分钟）；正式：scripts/run.sh 3（约 50 分钟）。跑的时候亮屏、不要操作电脑"
