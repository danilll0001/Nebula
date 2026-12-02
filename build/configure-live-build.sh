#!/usr/bin/env bash
set -e

mkdir -p live-build
cd live-build

lb clean --all || true

lb config \
  --mode debian \
  --distribution bookworm \
  --architecture amd64 \
  --binary-images iso-hybrid \
  --bootloader syslinux \
  --debian-installer false \
  --memtest none \
  --archive-areas "main contrib non-free non-free-firmware" \
  --security true \
  --firmware-binary true \
  --firmware-chroot true \
  --apt-recommends false \
  --compression gzip

# Korrigiere Mirror-Einstellungen in config/bootstrap explizit auf Debian
if [ -f config/bootstrap ]; then
    sed -i 's|http://archive.ubuntu.com/ubuntu|http://deb.debian.org/debian|g' config/bootstrap
    sed -i 's|http://security.ubuntu.com/ubuntu|http://security.debian.org/debian-security|g' config/bootstrap
    sed -i 's|security.debian.org/debian-security/ubuntu|security.debian.org/debian-security|g' config/bootstrap || true
fi

mkdir -p config/package-lists
cat << 'EOF' > config/package-lists/nebula.list.chroot
# Basis-System & Live
debian-archive-keyring
linux-image-amd64
live-boot
live-config
live-config-systemd
systemd-sysv

# Netzwerk & Audio
network-manager
network-manager-gnome
alsa-utils
pulseaudio
pavucontrol

# Desktop (Schlankes XFCE)
xfce4
xfce4-goodies
xfce4-terminal
lightdm
lightdm-gtk-greeter

# Hardware / Firmware für alte PCs
firmware-linux
firmware-realtek
firmware-atheros
firmware-intel
pciutils
usbutils

# Performance & Tools
zram-tools
sudo
curl
wget
htop
nano
EOF

echo "Live-build Konfiguration mit korrigierten Debian-Mirrors erfolgreich erstellt."
