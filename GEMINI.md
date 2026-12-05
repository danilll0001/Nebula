GESAMTPLAN NEBULA OS
Ziel: schnelles, sauberes, schönes Desktop-System, das sich wie ein echtes Betriebssystem anfühlt. Basis: Debian 13 "trixie", amd64, live-build (Container auf debian:trixie umstellen; scheitert das dreimal, vorübergehend bookworm und notieren). Zielgerät: Acer Aspire 5253G (AMD E-450, 4 GB RAM, altes BIOS). Mindestens 2 GB RAM, empfohlen 4 GB. Autor: Danilll. Name überall "Nebula OS". Ziele: ISO unter ca. 3 GB, RAM im Leerlauf unter ca. 600 MB.
- Boot: iso-hybrid mit BIOS (syslinux) und UEFI (grub-efi). Bricht UEFI den Bau zweimal, nur BIOS und notieren. squashfs mit zstd statt xz, falls live-build das kann (schnellerer Start).
- Hardware: non-free-firmware (firmware-linux, firmware-amd-graphics, firmware-realtek, firmware-atheros, firmware-brcm80211, firmware-iwlwifi, firmware-misc-nonfree, bluez-firmware), amd64-microcode, PipeWire, Bluetooth (blueman), Touchpad, Energie (TLP), Helligkeits- und Lautstärketasten.
- Tempo: zram (zstd, 50 % RAM), earlyoom, noatime, unnötige Dienste aus (cups-browsed, avahi-daemon, ModemManager u. ä.), kein Snap, Doku und Fremdsprachen außer Deutsch und Englisch entfernen.
- Sicherheit: ufw an (eingehend gesperrt), unattended-upgrades für Sicherheitsupdates, Benutzer mit sudo, kein Root-Login.
- Browser: Chromium (Debian-Paket, mit chromium-l10n) statt Firefox. Supermium gibt es nur für Windows. Datensparsame Voreinstellungen per Policy-Datei in /etc/chromium/policies/managed/.
- Programme: Thunar, xfce4-terminal, Mousepad, Ristretto, VLC, xarchiver, Screenshot-Tool, atril (PDF), Systemmonitor, Synaptic, LibreOffice Writer/Calc/Impress (gtk3, deutsch, ohne Hilfe), Drucken (cups), Flatpak mit Flathub-Quelle. Keine Spiele. Wird die ISO größer als ca. 3 GB, streiche zuerst LibreOffice.
- Look (macOS-Stil, dunkel, lila/blau): oben eine schlanke Leiste (links Nebula-Menü mit Logo und Suche, Fenstertitel der aktiven App falls ein Plugin verfügbar ist, rechts Netzwerk, Lautstärke, Akku, Bluetooth, Uhr). Unten ein zentriertes Dock mit Plank (Dateien, Chromium, Terminal, Einstellungen, Papierkorb; Symbole vergrößern sich nur dezent). Fensterknöpfe links wie bei macOS, abgerundete Ecken. WhiteSur-Theme (dunkel) und passende Icons per git clone beim Bau, mit Rückfall auf Arc-Dark und Papirus-Dark. Schrift Inter. Super+Leertaste öffnet die Suche (xfce4-appfinder). Compositing nur dezent, dazu ein Starter "Nebula Performance-Modus", der Effekte abschaltet.
- Einstellungen: Starter "Nebula Einstellungen" im Dock (öffnet die XFCE-Einstellungen im Nebula-Look: Darstellung, WLAN, Anzeige, Ton, Tastatur, Energie, Benutzer, Updates). Fenster "Über Nebula OS" (yad): Logo, Version, Hardware, RAM-Nutzung und "Made by Danilll".
- Branding: Logo (Sternennebel-Wirbel lila/blau plus Schriftzug, SVG und PNG, liegt falls vorhanden in nebula-os/branding/), Wallpaper, Bootmenü mit Logo und deutschen Einträgen (starten, abgesicherter Modus, wenig RAM, installieren), Plymouth-Bootanimation, LightDM mit dunklem Login und Logo, /etc/os-release, Hostname "nebula".
- Setup: Calamares-Installer mit Nebula-Branding. Ablauf: Willkommen, Sprache, Ort, Tastatur, Festplatte, Benutzer, Zusammenfassung, Installation (zeigt klar an, was gerade passiert, plus Slideshow mit 4 deutschen Folien), Fertig-Seite mit "Made by Danilll". Beim ersten Start des installierten Systems ein Willkommensfenster (yad): Begrüßung, WLAN, Dunkel/Hell, Updates; startet nur einmal. Live-Modus: automatische Anmeldung und Starter "Nebula installieren".
- Sprache: Deutsch, deutsche Tastatur, Zeitzone Europe/Berlin.

START VOM STICK WIE BEI EINEM WINDOWS-INSTALLER
A) Bootmenü des Sticks (Nachtrag zu Stufe 2, wird am Anfang von Stufe 2b erledigt, falls Stufe 2 schon grün ist): Einträge "Nebula OS ausprobieren (Live)", "Nebula OS installieren", "Nebula OS (abgesicherter Modus)", "Nebula OS (wenig RAM)", "Speichertest (memtest86+)", "Von der Festplatte starten (Windows oder installiertes Nebula)". Gilt für BIOS (syslinux) und, falls vorhanden, UEFI (grub-efi). Der Eintrag "installieren" startet das Live-System und öffnet direkt den Installer. Standardauswahl "ausprobieren", 10 Sekunden Wartezeit, Menü auf Deutsch mit Logo.
B) Auswahlfenster im Live-System (Stufe 4): Beim Start im Live-Modus erscheint ein schlichtes Fenster (yad) mit Logo und zwei großen Knöpfen: "Nebula OS ausprobieren" (schließt das Fenster) und "Nebula OS installieren" (startet Calamares). Es erscheint nur im Live-Modus.
C) Installer (Stufe 4): Calamares bietet diese Wege: "Neben dem vorhandenen System installieren" (Dual-Boot), "Festplatte löschen und Nebula installieren", "Manuelle Partitionierung". os-prober ist aktiv, damit Windows im Startmenü erscheint (5 Sekunden Wartezeit, Nebula vorausgewählt). Vor dem Schreiben zeigt Calamares eine klare Zusammenfassung, und bei "Festplatte löschen" ist ein deutlicher Warnhinweis Pflicht. Fertig-Seite: "Neu starten", "Weiter ausprobieren", "Made by Danilll".
D) Alles muss für BIOS (MBR) und UEFI (GPT) funktionieren. Notiere in ANLEITUNG.md: Daten vorher sichern, Windows-Schnellstart abschalten, BitLocker-Hinweis.

NEBULA EINSTELLUNGEN (Alltagstauglichkeit)
Prinzip: Denk wie jemand, der das System jeden Tag nutzt. Fast jede Funktion ist ein Schalter (an/aus) oder eine Auswahl, nichts ist fest verdrahtet, und jede Seite hat "Auf Standard zurücksetzen". Standardwerte: sicher, gewohnt, schnell. Die App läuft nur auf Anfrage, nie im Hintergrund.
Technik: App "Nebula Einstellungen" in Python 3 mit GTK3 (python3-gi), Seitenleiste mit Seiten und Suchfeld. Benutzer-Einstellungen über xfconf-query, gsettings oder Dateien in ~/.config. System-Schalter (Firewall, Updates, Dienste, TLP, zram) nur über das Hilfsskript /usr/lib/nebula/nebula-helper mit fester Liste erlaubter Aktionen, per pkexec und polkit (Passwort nötig). Keine freien Befehle, kein NOPASSWD.
Zusätze:
1. Schnelleinstellungen: Knopf in der oberen Leiste öffnet ein kleines Fenster mit WLAN, Bluetooth, Flugzeugmodus, Dunkel/Hell, Nachtlicht, Nicht stören, Lautstärke, Helligkeit und Leistungsprofil.
2. Profile mit einem Klick: "Schnell" (Effekte aus), "Ausgewogen" (Standard), "Schön" (alle Effekte), "Akku sparen".
3. Layout wählbar: "Nebula" (oben Leiste, unten Dock) oder "Klassisch" (Leiste unten mit Startmenü wie bei Windows), per xfce4-panel-profiles. Auch Nebula-Teile einzeln abschaltbar (Dock, Willkommensfenster, Animationen).

Seiten (MUSS zuerst bauen. KANN nur, wenn die ISO unter ca. 3 GB und der Leerlauf-RAM unter ca. 600 MB bleibt. Offene Punkte in FORTSCHRITT.md notieren):
- Darstellung (MUSS): Dunkel/Hell, Akzentfarbe, Hintergrundbild, Schriftgröße, Skalierung 100/125/150 %, Fensterknöpfe links/rechts, Desktop-Symbole, Animationen/Transparenz/Schatten. KANN: Zeigergröße.
- Dock und Leiste (MUSS): Dock an/aus, Position, Größe, Zoom, automatisch ausblenden. Uhr 24h/12h, Datum, Wochentag, Akku in Prozent.
- Leistung (MUSS): Profil, Effekte aus, zram, earlyoom, Autostart-Programme an/aus, Dienste Bluetooth/Drucken/Avahi, Bootanimation an/aus.
- Energie (MUSS): Bildschirm aus nach X Minuten, Standby bei Akku/Netz, Deckel zu, automatisch dimmen, Bildschirmsperre.
- Maus und Tastatur (MUSS): Touchpad (Tippen=Klick, natürliches Scrollen, Zwei-Finger-Scrollen, Tippen beim Schreiben sperren, Geschwindigkeit), Layout DE/EN, Num-Lock beim Start, Tastenwiederholung, Tastenkürzel-Übersicht.
- Ton (MUSS): Ausgabegerät, Lautstärke, Systemtöne, Startklang.
- Netzwerk (MUSS): WLAN, Bluetooth, Flugzeugmodus, VPN-Import (OpenVPN/WireGuard), zufällige WLAN-MAC. KANN: sicherer DNS, Hotspot.
- Sicherheit und Datenschutz (MUSS): Firewall, automatische Sicherheitsupdates, Sperre nach Inaktivität, Gast-Sitzung (Standard aus), Autologin, Chromium-Datenschutz "Normal/Streng". Nebula sammelt keine Daten, das steht dort so.
- Updates und Aufräumen (MUSS): "Jetzt aktualisieren" mit Fortschritt, "Speicher aufräumen" (erst Vorschau, dann apt clean, Papierkorb, alte Logs). KANN: Systemwiederherstellung mit Timeshift.
- Anzeige (MUSS): Auflösung, mehrere Bildschirme, Nachtlicht mit Zeitplan (gammastep).
- Datum und Sprache (MUSS): Zeitzone, automatische Uhrzeit, Sprache, Region.
- Barrierefreiheit (KANN): große Schrift, hoher Kontrast, großer Zeiger, Lupe, Bildschirmtastatur.
- Über (MUSS): Logo, Version, Hardware, RAM, Speicher, "Made by Danilll".
Alltag: Super+Leertaste Suche, Druck-Taste Screenshot (Bereich/Fenster/Bildschirm), Super+L sperrt, Zwischenablage-Verlauf (xfce4-clipman) als Schalter, Nicht stören, Papierkorb im Dock, Schnellzugriff auf Downloads und Dokumente, USB-Sticks automatisch einbinden.

STUFEN:
1 fertig. 2 Branding und Boot (unverändert).
2b Bausteine ohne Oberfläche: Pakete und Standardkonfiguration für tlp, zram, earlyoom, ufw, unattended-upgrades, gammastep, xfce4-panel-profiles, xfce4-clipman, xfce4-screensaver, numlockx, python3-gi, gir1.2-gtk-3.0, polkit, timeshift (KANN), libinput-Touchpad-Konfiguration, nebula-helper mit polkit-Regel, Standardwerte. Bootmenü-Erweiterung für den Stick (A: 6 Einträge, BIOS + UEFI, 10s Timeout, Deutsch, Logo). Prüfe mit apt-cache, ob jedes Paket in trixie existiert. Fehlt eins, nimm eine Alternative oder lass es weg und notiere es.
3a macOS-Look (Leiste, Dock, Theme, Icons, Schrift, Suche, Layout-Umschalter).
3b Nebula Einstellungen (alle MUSS-Seiten, Schnelleinstellungen, Profile, Über-Fenster, Performance-Modus).
4 Setup: Calamares-Branding mit Dual-Boot (os-prober), Auswahlfenster im Live-Modus (B), Installer-Wege und Warnhinweise (C), Willkommensfenster, "Made by Danilll".
5 Feinschliff: Jede Seite testen. Jeder Schalter muss funktionieren und sich zurückstellen lassen. KANN-Punkte nachholen, soweit Größe und RAM stimmen. ANLEITUNG.md (Daten sichern, Windows-Schnellstart aus, BitLocker). Die App darf im Leerlauf nicht laufen.

ARBEITSREGELN: Baue nur über den Workflow. Prüfe den Status nie mit "gh run watch", sondern mit "sleep 120 && gh run list --limit 1". Bei Fehler: "gh run view --log-failed | tail -n 60", Ursache in einem Satz nennen, beheben, neu starten. Nie raten. Scheitert derselbe Fehler dreimal, stoppe und zeig ihn mir. Gib immer nur die letzten 30 Zeilen aus. Gib im Workflow vor dem Bau Platz auf dem Runner frei (z. B. dotnet, android, ghc entfernen) und setze retention-days auf 3. Suche nirgends nach .iso-Dateien, live-build lädt alles selbst.
