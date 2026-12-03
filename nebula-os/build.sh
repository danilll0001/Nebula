#!/bin/bash
set -e
cd "$(dirname "$0")"

# Temporarily mock /etc/os-release if running on Ubuntu so live-build uses Debian keyring logic
if [ -f /etc/os-release ] && grep -q "ID=ubuntu" /etc/os-release; then
    echo "=== Mocking host os-release as Debian ==="
    sudo cp /etc/os-release /etc/os-release.bak
    sudo tee /etc/os-release > /dev/null << 'EOF'
NAME="Debian GNU/Linux"
VERSION="12 (bookworm)"
ID=debian
VERSION_ID="12"
VERSION_CODENAME=bookworm
PLATFORM_ID="platform:de12"
PRETTY_NAME="Debian GNU/Linux 12 (bookworm)"
ANSI_COLOR="1~33"
HOME_URL="https://www.debian.org/"
SUPPORT_URL="https://www.debian.org/support"
BUG_REPORT_URL="https://bugs.debian.org/"
EOF
fi

cleanup() {
    if [ -f /etc/os-release.bak ]; then
        echo "=== Restoring original os-release ==="
        sudo mv /etc/os-release.bak /etc/os-release
    fi
}
trap cleanup EXIT

echo "=== Cleaning previous build ==="
sudo lb clean --purge

echo "=== Configuring live-build ==="
sudo lb config \
    --distribution bookworm \
    --architectures amd64 \
    --binary-images iso-hybrid \
    --bootloader syslinux \
    --security false \
    --archive-areas "main contrib non-free non-free-firmware" \
    --iso-volume "Nebula OS" \
    --iso-publisher "Nebula OS" \
    --iso-application "Nebula OS" \
    --parent-mirror-bootstrap "http://deb.debian.org/debian/" \
    --parent-mirror-chroot "http://deb.debian.org/debian/" \
    --mirror-bootstrap "http://deb.debian.org/debian/" \
    --mirror-chroot "http://deb.debian.org/debian/" \
    --mirror-binary "http://deb.debian.org/debian/"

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
