#!/bin/bash
set -e
export DEBIAN_FRONTEND=noninteractive

echo "=== Updating package lists inside Debian container ==="
apt-get update

echo "=== Installing build dependencies ==="
apt-get install -y \
    live-build \
    debootstrap \
    syslinux \
    syslinux-utils \
    isolinux \
    xorriso \
    squashfs-tools \
    mtools \
    dosfstools \
    grub-efi-amd64-bin \
    grub-common \
    ca-certificates \
    debian-archive-keyring

echo "=== Executing nebula-os/build.sh ==="
cd nebula-os
./build.sh
