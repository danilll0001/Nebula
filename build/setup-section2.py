#!/usr/bin/env python3
import os
import shutil

repo_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os_path = os.path.join(repo_dir, "live-build")

config_hooks_normal = os.path.join(os_path, "config/hooks/normal")
config_hooks_binary = os.path.join(os_path, "config/hooks/binary")
config_includes_chroot = os.path.join(os_path, "config/includes.chroot")

os.makedirs(config_hooks_normal, exist_ok=True)
os.makedirs(config_hooks_binary, exist_ok=True)
os.makedirs(config_includes_chroot, exist_ok=True)

# 1. Copiere Branding in das Chroot /usr/share/nebula-branding oder ähnlich
branding_target = os.path.join(config_includes_chroot, "usr/share/nebula/branding")
os.makedirs(branding_target, exist_ok=True)
src_branding = os.path.join(repo_dir, "nebula-os", "branding")
for f in os.listdir(src_branding):
    shutil.copy(os.path.join(src_branding, f), os.path.join(branding_target, f))

print("Branding in include-Verzeichnis kopiert.")

# 2. Chroot Hook für Identität (/etc/os-release, /etc/issue, Hostname)
identity_hook = os.path.join(config_hooks_normal, "02-identity.hook.chroot")
identity_script = '''#!/bin/sh
set -e

echo "nebula" > /etc/hostname
echo "127.0.0.1 localhost" > /etc/hosts
echo "127.0.1.1 nebula" >> /etc/hosts

cat << 'EOF' > /etc/issue
Nebula OS \\n \\l
EOF

cat << 'EOF' > /etc/issue.net
Nebula OS
EOF

cat << 'EOF' > /etc/os-release
NAME="Nebula OS"
ID=nebula
VERSION="1.0 (Stellar)"
VERSION_ID="1.0"
PRETTY_NAME="Nebula OS 1.0 (Stellar)"
HOME_URL="https://nebula-os.org"
SUPPORT_URL="https://nebula-os.org/support"
BUG_REPORT_URL="https://nebula-os.org/issues"
EOF

# Lightdm Branding / Konfiguration anpassen falls vorhanden
mkdir -p /etc/lightdm
cat << 'EOF' > /etc/lightdm/lightdm.conf
[Seat:*]
greeter-session=lightdm-gtk-greeter
user-session=xfce
EOF

mkdir -p /etc/lightdm/lightdm-gtk-greeter.conf.d
cat << 'EOF' > /etc/lightdm/lightdm-gtk-greeter.conf.d/01-nebula.conf
[greeter]
background=/usr/share/nebula/branding/wallpaper-1920x1080.png
theme-name=Adwaita-dark
icon-theme-name=Adwaita
font-name=Sans 10
show-user-image=false
EOF
'''

with open(identity_hook, "w") as f:
    f.write(identity_script)
os.chmod(identity_hook, 0o755)

# 3. Chroot Hook für Plymouth Theme "nebula"
plymouth_hook = os.path.join(config_hooks_normal, "01-plymouth.hook.chroot")
plymouth_script = '''#!/bin/sh
set -e

apt-get update
apt-get install -y plymouth plymouth-themes

THEME_DIR="/usr/share/plymouth/themes/nebula"
mkdir -p "$THEME_DIR"

cp /usr/share/nebula/branding/logo-256.png "$THEME_DIR/logo.png"

cat << 'EOF' > "$THEME_DIR/nebula.plymouth"
[Plymouth Theme]
Name=Nebula OS
Description=Schlankes Nebula OS Boot-Theme
ModuleName=script

[script]
ImageDir=/usr/share/plymouth/themes/nebula
ScriptFile=/usr/share/plymouth/themes/nebula/nebula.script
EOF

cat << 'EOF' > "$THEME_DIR/nebula.script"
Window.SetBackgroundWindowColor(0.05, 0.02, 0.1);

logo.image = Image("logo.png");
logo.sprite = Sprite(logo.image);
logo.sprite.SetX(Window.GetWidth() / 2 - logo.image.GetWidth() / 2);
logo.sprite.SetY(Window.GetHeight() / 2 - logo.image.GetHeight() / 2 - 30);

fun refresh_callback () {
    # Einfache Animation / Pulsieren
}

Plymouth.SetRefreshFunction (refresh_callback);
EOF

update-alternatives --install /usr/share/plymouth/themes/default.plymouth default.plymouth "$THEME_DIR/nebula.plymouth" 100
update-alternatives --set default.plymouth "$THEME_DIR/nebula.plymouth"
plymouth-set-default-theme nebula || true
'''

with open(plymouth_hook, "w") as f:
    f.write(plymouth_script)
os.chmod(plymouth_hook, 0o755)

# 4. Binary Hook für Syslinux Bootmenü (Deutsche Texte, Kernel-Parameter)
syslinux_hook = os.path.join(config_hooks_binary, "01-syslinux-menu.binary")
syslinux_binary_script = '''#!/bin/sh
set -e

# Finde isolinux/syslinux Konfigurationsverzeichnis im Binär-Baum
for cfg in binary/isolinux/isolinux.cfg binary/boot/syslinux/syslinux.cfg binary/isolinux/menu.cfg; do
    if [ -f "$cfg" ]; then
        echo "Passe Bootmenü an: $cfg"
        cat << 'CFG' > "$cfg"
UI vesamenu.c32
MENU TITLE Nebula OS - Bootmenü
TIMEOUT 50
DEFAULT live

MENU COLOR border      30/44      #40ffff00 #0f000000 std
MENU COLOR title       1;36/44    #ffffffff #0f000000 std
MENU COLOR sel         7/37       #ffffffff #408b5cf6 std
MENU COLOR unsel       37/44      #9ca3af00 #0f000000 std
MENU COLOR help        37/44      #c7d2fe00 #0f000000 std
MENU COLOR timeout_msg 37/44      #c7d2fe00 #0f000000 std
MENU COLOR timeout     1;37/44    #ffffffff #0f000000 std

LABEL live
  MENU LABEL Nebula OS starten
  KERNEL /live/vmlinuz
  APPEND initrd=/live/initrd.img boot=live quiet splash zram=1

LABEL safe
  MENU LABEL Nebula OS (abgesicherter Modus)
  KERNEL /live/vmlinuz
  APPEND initrd=/live/initrd.img boot=live nomodeset xdriver=vesa noapic noacpi nosmp irqpoll

LABEL lowram
  MENU LABEL Nebula OS (wenig RAM)
  KERNEL /live/vmlinuz
  APPEND initrd=/live/initrd.img boot=live quiet splash mem=512M zram=1
CFG
    fi
done
'''

with open(syslinux_hook, "w") as f:
    f.write(syslinux_binary_script)
os.chmod(syslinux_hook, 0o755)

print("Section 2 Hooks und Skripte erfolgreich erstellt.")
