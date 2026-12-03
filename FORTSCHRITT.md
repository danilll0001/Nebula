# Fortschritt von Nebula OS

- [x] **Aufräumen & Minimaler Test-ISO Bau (Schritt 1-3):** Alte Ordner `build/` und `live-build/` gelöscht, minimale live-build Konfiguration in `nebula-os/` erstellt.
- [x] **Umstellung auf Debian Bookworm Docker-Container:** `container-build.sh` erstellt und GitHub Actions Workflow auf `docker run --privileged --rm -v $PWD:/work -w /work debian:bookworm bash nebula-os/container-build.sh` umgestellt. Workarounds entfernt.
- [ ] **Abschnitt 1: Fundament & Branding**
- [ ] **Abschnitt 2: Logo und Boot-Design**
- [ ] **Abschnitt 3: Login und Desktop-Design**
- [ ] **Abschnitt 4: Programme, Installer und Willkommen**
- [ ] **Abschnitt 5: Optimierung, Test und fertige ISO**
