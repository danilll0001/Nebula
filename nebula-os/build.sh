#!/bin/bash
set -e
cd "$(dirname "$0")"

echo "=== Cleaning previous build ==="
lb clean --purge

echo "=== Configuring live-build ==="
lb config \
    --distribution trixie \
    --architectures amd64 \
    --binary-images iso-hybrid \
    --bootloader syslinux \
    --grub-efi-bootloader grub-efi \
    --archive-areas "main contrib non-free non-free-firmware" \
    --iso-volume "Nebula OS" \
    --iso-publisher "Nebula OS" \
    --iso-application "Nebula OS" \
    --hostname nebula \
    --username nebula \
    --parent-mirror-bootstrap "http://deb.debian.org/debian/" \
    --parent-mirror-chroot "http://deb.debian.org/debian/" \
    --mirror-bootstrap "http://deb.debian.org/debian/" \
    --mirror-chroot "http://deb.debian.org/debian/" \
    --mirror-binary "http://deb.debian.org/debian/" \
    --chroot-filesystem squashfs \
    --compression zstd

echo "=== Starting lb build ==="
lb build 2>&1 | tee build.log

echo "=== Copying ISO to root folder ==="
FOUND_ISO=$(find . -name "*.iso" | head -n 1)
if [ -n "$FOUND_ISO" ]; then
    cp "$FOUND_ISO" ../nebula-os.iso
    echo "ISO successfully copied to ../nebula-os.iso ($(du -h ../nebula-os.iso | cut -f1))"
else
    echo "Error: No ISO file found after build!"
    exit 1
fi
