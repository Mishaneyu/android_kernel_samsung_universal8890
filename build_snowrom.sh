#!/bin/bash
# Builds the Snow ROM kernel for the Exynos 8890 phones.
#   ./build_snowrom.sh herolte|hero2lte|gracelte [output folder]
# herolte = Galaxy S7, hero2lte = Galaxy S7 edge, gracelte = Galaxy Note7 and Note FE
# Result: Image (kernel) and dtb.img (device trees) in <output folder>/arch/arm64/boot
set -e
D=$1; case "$D" in herolte|hero2lte|gracelte) ;; *) echo "usage: $0 herolte|hero2lte|gracelte [output folder]"; exit 1;; esac
SRC=$(cd "$(dirname "$0")" && pwd); OUT=${2:-$SRC/../out_$D}; mkdir -p "$OUT"; OUT=$(cd "$OUT" && pwd)
A=${CROSS_COMPILE:-aarch64-linux-gnu-}; B=${CROSS_COMPILE_ARM32:-arm-linux-gnueabi-}
for t in ${A}gcc ${B}gcc bc bison flex python3; do command -v "$t" >/dev/null || { echo "missing: $t (see README_SNOWROM.md)"; exit 1; }; done
export LOCALVERSION=     # the version stays plain "4.4.302"
M="make -C $SRC O=$OUT ARCH=arm64 CROSS_COMPILE=$A CROSS_COMPILE_ARM32=$B"
$M snowrom_${D}_defconfig
$M -j"$(nproc)" Image dtb.img
ls -l "$OUT/arch/arm64/boot/Image" "$OUT/arch/arm64/boot/dtb.img"
