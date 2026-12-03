#!/usr/bin/env bash
set -e

REPO_DIR="$(cd "$(dirname "$0")/.." && pwd)"
BUILD_DIR="/tmp/nebula-live-build"
sudo rm -rf "$BUILD_DIR"
mkdir -p "$BUILD_DIR"
cd "$BUILD_DIR"

echo "=== Schritt 1: Live-build konfigurieren (mit --apt-indices false) ==="
lb config \
  --mode debian \
  --distribution bookworm \
  --architecture amd64 \
  --binary-images iso-hybrid \
  --bootloader syslinux \
  --debian-installer false \
  --memtest none \
  --archive-areas "main contrib non-free non-free-firmware" \
  --security false \
  --firmware-binary true \
  --firmware-chroot true \
  --apt-recommends false \
  --apt-indices false \
  --compression gzip

if [ -f config/bootstrap ]; then
    sed -i 's|http://archive.ubuntu.com/ubuntu|http://deb.debian.org/debian|g' config/bootstrap
fi

echo "=== Schritt 2: Paketlisten, Branding und Hooks kopieren ==="
mkdir -p config/package-lists config/hooks/normal config/hooks/binary config/includes.chroot

cat << 'EOF' > config/package-lists/nebula.list.chroot
debian-archive-keyring
linux-image-amd64
live-boot
live-config
live-config-systemd
systemd-sysv
network-manager
network-manager-gnome
alsa-utils
pulseaudio
pavucontrol
xfce4
xfce4-goodies
xfce4-terminal
lightdm
lightdm-gtk-greeter
firmware-linux
firmware-realtek
firmware-atheros
firmware-intel
pciutils
usbutils
zram-tools
sudo
curl
wget
htop
nano
EOF

mkdir -p config/includes.chroot/usr/share/nebula/branding
cp -r "$REPO_DIR/nebula-os/branding/"* config/includes.chroot/usr/share/nebula/branding/

cp "$REPO_DIR/live-build/config/hooks/normal/"* config/hooks/normal/ 2>/dev/null || true
cp "$REPO_DIR/live-build/config/hooks/binary/"* config/hooks/binary/ 2>/dev/null || true

echo "=== Schritt 3: ISO bauen mit live-build (Protokoll in /tmp/build.log) ==="
if sudo lb build > /tmp/build.log 2>&1; then
    echo "Build erfolgreich!"
    tail -n 20 /tmp/build.log
else
    echo "Build fehlgeschlagen. Letzte 20 Zeilen von /tmp/build.log:"
    tail -n 20 /tmp/build.log
    exit 1
fi

echo "=== Schritt 4: ISO ins Workspace kopieren ==="
cp *.iso "$REPO_DIR/" || true
ls -lh "$REPO_DIR/"*.iso || true
