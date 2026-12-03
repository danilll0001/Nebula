#!/bin/bash
set -e
cd "$(dirname "$0")"

echo "=== Cleaning previous build ==="
sudo lb clean --purge

echo "=== Configuring live-build ==="
sudo lb config \
    --distribution bookworm \
    --architectures amd64 \
    --binary-images iso-hybrid \
    --bootloader syslinux \
    --security true \
    --archive-areas "main contrib non-free non-free-firmware" \
    --iso-volume "Nebula OS" \
    --iso-publisher "Nebula OS" \
    --iso-application "Nebula OS" \
    --parent-mirror-bootstrap "http://deb.debian.org/debian/" \
    --parent-mirror-chroot "http://deb.debian.org/debian/" \
    --parent-mirror-security "http://security.debian.org/debian-security/" \
    --parent-mirror-chroot-security "http://security.debian.org/debian-security/" \
    --mirror-bootstrap "http://deb.debian.org/debian/" \
    --mirror-chroot "http://deb.debian.org/debian/" \
    --mirror-binary "http://deb.debian.org/debian/" \
    --mirror-security "http://security.debian.org/debian-security/" \
    --mirror-chroot-security "http://security.debian.org/debian-security/" \
    --mirror-binary-security "http://security.debian.org/debian-security/"

echo "=== Starting lb build ==="
sudo lb build 2>&1 | tee build.log

echo "=== Copying ISO to root folder ==="
FOUND_ISO=$(find . -name "*.iso" | head -n 1)
if [ -n "$FOUND_ISO" ]; then
    cp "$FOUND_ISO" ../nebula-os.iso
    echo "ISO successfully copied to ../nebula-os.iso ($(du -h ../nebula-os.iso | cut -f1))"
else
    echo "Error: No ISO file found after build!"
    exit 1
fi
