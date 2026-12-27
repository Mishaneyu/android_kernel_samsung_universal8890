# Snow ROM kernel for Exynos 8890

Linux 4.4.302 for One UI 9.5 (Android 17) on:

| Phone | Device | Settings file |
|---|---|---|
| Galaxy S7 (SM-G930F/FD) | herolte | `snowrom_herolte_defconfig` |
| Galaxy S7 edge (SM-G935F/FD), experimental | hero2lte | `snowrom_hero2lte_defconfig` |
| Galaxy Note7 / Note FE (SM-N930F, SM-N935F), experimental | gracelte | `snowrom_gracelte_defconfig` |

It is based on the `lineage-24.0` branch of
[8890q/android_kernel_samsung_universal8890](https://github.com/8890q/android_kernel_samsung_universal8890), commit `57af758d`.
Every change is a commit of its own on top of that.

## Which source belongs to which kernel

The branch [`beta1`](https://github.com/Mishaneyu/android_kernel_samsung_universal8890/tree/beta1) is the source of the kernels in **Snow ROM 8890 Beta 1** (flat v4 zip):

| Device | Built | SHA-256 of the kernel (Image) |
|---|---|---|
| herolte | #9, 11 Dec 2026 | `57426df0ad659464c21afa32365fec5e5a8353adc02f4fb7d8aa0de5499446bd` |
| hero2lte | #2, 27 Dec 2026 | `6122154a8ea5ba56e63f05b31af59d71db0fe4d8cdf7d6d117e30e5a75e79e57` |
| gracelte | #2, 27 Dec 2026 | `34ffd3948a55c28f027aa09b48a1d1db3c2c0c8c01183ed5213dd189535f1552` |

The zips before v4 had kernel #1 (15 Dec 2026) for hero2lte and gracelte, SHA-256 `de284b4c39011909e13138881a14831e217b4fd9191bcfe4b8b7a5466482e813`
and `e402e1709a8ec3f5d69caf7e76326598651ee7862d6a73651d379c68d9592ae0`: the same source without `CONFIG_GPS_BCMxxxxx`.
The herolte kernel is the same in all of them.

The branch `snowrom-4.4` goes on from there; its later commits are for the next release.

## Building

Ubuntu 24.04, 64-bit. The compiler is the one from Ubuntu, GCC 13.3.0.

```
sudo apt install git make bc bison flex libssl-dev cpio python3 gcc-aarch64-linux-gnu gcc-arm-linux-gnueabi
git clone -b beta1 --depth 100 https://github.com/Mishaneyu/android_kernel_samsung_universal8890 kernel
cd kernel
./build_snowrom.sh herolte    # or hero2lte, gracelte
```

For the newest state, use `-b snowrom-4.4`.

The kernel (`Image`) and the device trees (`dtb.img`) are then in `../out_herolte/arch/arm64/boot`.

To put them into a boot image, use a copy of the phone's own BOOT partition (TWRP: Backup > Boot):

```
python3 scripts/snowrom_mkboot.py boot_backup.img ../out_herolte/arch/arm64/boot/Image ../out_herolte/arch/arm64/boot/dtb.img boot_new.img
```

To get the same bytes as the released file, the build number and time have to be the same too, for example
`KBUILD_BUILD_USER=root KBUILD_BUILD_HOST=vm KBUILD_BUILD_VERSION=9 KBUILD_BUILD_TIMESTAMP="Fri Dec 11 09:48:05 EET 2026"`.
What then still differs is the time stamp in the Wi-Fi driver and the packed initramfs, the package revision of the compiler,
and the build IDs. The settings list inside the S7 kernel also has one line more (the Note7 board option, off);
the code is the same.

## Changes

See `git log 57af758d..`. In short:

- EROFS backported from mainline Linux, loop and ext4 fixes: needed by Android 17's APEX packages and vold
- sound: no more crash from a released DMA channel; the whole kernel is built with `-mstrict-align`
- Note7 / Note FE board files, S Pen, touch and battery
- option that keeps SELinux permissive; it is on
- no KernelSU

## Credits

- [8890q](https://github.com/8890q) (ivanmeler and the LineageOS universal8890 team): the 4.4 kernel for these phones, and
  the Note7 board files in their `lineage-21.0` branch
- Samsung: the original kernel source releases
- Gao Xiang and the EROFS developers
- everyone else named in the files and in the history

## License

GNU General Public License, version 2, see `COPYING`.
