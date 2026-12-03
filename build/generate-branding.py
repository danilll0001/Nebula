#!/usr/bin/env python3
import os
import subprocess

repo_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
branding_dir = os.path.join(repo_dir, "nebula-os", "branding")
os.makedirs(branding_dir, exist_ok=True)

# 1. Logo SVG (Sternennebel-Wirbel mit Lila/Blau und Schriftzug "Nebula OS")
svg_logo_content = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512">
  <defs>
    <radialGradient id="nebula-bg" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#2a0845" />
      <stop offset="70%" stop-color="#120320" />
      <stop offset="100%" stop-color="#05010a" />
    </radialGradient>
    <linearGradient id="purple-blue" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#a855f7" />
      <stop offset="50%" stop-color="#6366f1" />
      <stop offset="100%" stop-color="#3b82f6" />
    </linearGradient>
    <filter id="glow">
      <feGaussianBlur stdDeviation="8" result="coloredBlur"/>
      <feMerge>
        <feMergeNode in="coloredBlur"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
  </defs>
  
  <!-- Hintergrund Kreis -->
  <circle cx="256" cy="256" r="240" fill="url(#nebula-bg)" stroke="#8b5cf6" stroke-width="4" />
  
  <!-- Sternennebel-Wirbel (Spiral-Arme) -->
  <g filter="url(#glow)" transform="translate(256, 230)">
    <path d="M 0,-120 C 60,-120 120,-60 120,0 C 120,60 60,120 0,120 C -60,120 -120,60 -120,0 C -120,-60 -60,-120 0,-120 Z" 
          fill="none" stroke="url(#purple-blue)" stroke-width="24" stroke-linecap="round" opacity="0.8"/>
    <path d="M -80,-80 C -20,-120 60,-80 90,-20 C 120,40 80,100 20,110 C -40,120 -100,70 -90,10 C -80,-50 -100,-10 -80,-80 Z" 
          fill="url(#purple-blue)" opacity="0.4"/>
    <circle cx="0" cy="0" r="30" fill="#e0e7ff" filter="url(#glow)"/>
    <!-- Sterne -->
    <circle cx="-70" cy="-60" r="3" fill="#ffffff" />
    <circle cx="80" cy="-70" r="2" fill="#e0e7ff" />
    <circle cx="-90" cy="50" r="2.5" fill="#c7d2fe" />
    <circle cx="70" cy="80" r="3" fill="#ffffff" />
  </g>
  
  <!-- Schriftzug Nebula OS -->
  <text x="256" y="440" font-family="sans-serif" font-weight="bold" font-size="42" fill="#f3e8ff" text-anchor="middle" letter-spacing="4" filter="url(#glow)">NEBULA OS</text>
</svg>
'''

svg_path = os.path.join(branding_dir, "logo.svg")
with open(svg_path, "w") as f:
    f.write(svg_logo_content)

# Wide Logo SVG (für Bootmenü / Header)
svg_wide_content = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 120" width="600" height="120">
  <defs>
    <linearGradient id="wide-grad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#a855f7" />
      <stop offset="100%" stop-color="#3b82f6" />
    </linearGradient>
  </defs>
  <!-- Mini Wirbel -->
  <g transform="translate(70, 60) scale(0.35)">
    <circle cx="0" cy="0" r="100" fill="#120320" stroke="#8b5cf6" stroke-width="6"/>
    <path d="M 0,-80 C 40,-80 80,-40 80,0 C 80,40 40,80 0,80 C -40,80 -80,40 -80,0 C -80,-40 -40,-80 0,-80 Z" 
          fill="none" stroke="url(#wide-grad)" stroke-width="20" stroke-linecap="round"/>
    <circle cx="0" cy="0" r="20" fill="#e0e7ff"/>
  </g>
  <!-- Text -->
  <text x="160" y="75" font-family="sans-serif" font-weight="bold" font-size="48" fill="#f3e8ff" letter-spacing="6">NEBULA OS</text>
  <text x="163" y="102" font-family="sans-serif" font-size="16" fill="#a78bfa" letter-spacing="2">Das schlanke Betriebssystem für alte PCs</text>
</svg>
'''
wide_svg_path = os.path.join(branding_dir, "logo-wide.svg")
with open(wide_svg_path, "w") as f:
    f.write(svg_wide_content)

print("SVGs erstellt.")

# Generiere PNGs in verschiedenen Größen mittels rsvg-convert oder imagemagick
sizes = [16, 32, 48, 64, 128, 256, 512]
for size in sizes:
    png_path = os.path.join(branding_dir, f"logo-{size}.png")
    subprocess.run(["rsvg-convert", "-w", str(size), "-h", str(size), svg_path, "-o", png_path], check=True)

# Wide PNG
subprocess.run(["rsvg-convert", "-w", "600", "-h", "120", wide_svg_path, "-o", os.path.join(branding_dir, "logo-wide.png")], check=True)

print("PNG Icons generiert.")

# Wallpapers erstellen (1920x1080 und 1366x768)
# Wir nutzen ImageMagick convert um ein schönes dunkles Wallpaper mit Gradient und Nebula-Effekt zu generieren
for w, h in [(1920, 1080), (1366, 768)]:
    wp_path = os.path.join(branding_dir, f"wallpaper-{w}x{h}.png")
    # Erstelle radialen Gradient Hintergrund
    cmd = [
        "convert", "-size", f"{w}x{h}",
        "radial-gradient:#2e1065-#05010a",
        "-fill", "#3b82f6", "-draw", f"circle {w//2},{h//2} {w//2},{h//2 + 300}",
        "-fill", "#8b5cf6", "-draw", f"circle {w//2 - 200},{h//2 - 100} {w//2 - 200},{h//2 + 100}",
        # Füge zentriertes Logo oder Text ein über composite oder draw
        wp_path
    ]
    subprocess.run(cmd, check=True)

print("Wallpapers generiert.")
