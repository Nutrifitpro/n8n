# NUTRIFITPRO – Print-Kit

Werbematerial für NUTRIFITPRO (Personal Training / Yoga / Group Fitness, Konstanz),
Hansefit-Partner. Alle Dateien im türkisen Marken-Look (#51E9DC) auf Anthrazit.

## Kundenstopper A1 (doppelseitig)

Datenformat **614 × 861 mm** (Endformat 594 × 841 mm + 10 mm Beschnitt rundum),
wichtige Inhalte innerhalb der klemmsicheren Zone (60 mm oben / 800 mm unten).

| Seite | Datei | Inhalt |
|-------|-------|--------|
| VORNE | `print/NUTRIFITPRO_Stopper_VORNE_Hero_CMYK.pdf` | Hero-Motiv: Foto Fabio, Hansefit-Partner, Kursthemen, QR |
| HINTEN | `print/NUTRIFITPRO_Stopper_HINTEN_Kursplan_CMYK.pdf` | Wochenplan Di/Do, Preis-Störer „ab 12,50 €/Kurs", 1:1 PT, QR |

Beide PDFs sind **DeviceCMYK / prepress** – direkt druckfertig.

## Flyer A6 (doppelseitig)

Datenformat **111 × 154 mm** (Endformat A6 105 × 148 mm + 3 mm Beschnitt rundum).

| Seite | Datei | Inhalt |
|-------|-------|--------|
| VORNE | `print/NUTRIFITPRO_Flyer_A6_VORNE_Hero_CMYK.pdf` | Hero-Motiv Fabio, Hansefit-Partner, Headline, QR |
| HINTEN | `print/NUTRIFITPRO_Flyer_A6_HINTEN_Kursplan_CMYK.pdf` | Kursplan Di/Do, Preis-Störer, 1:1 PT, kostenfrei |

Build: `scripts/build_flyer.py` (vorne) + `scripts/build_flyer_back.py` (hinten).

## Türaufkleber – Hinterglasaufkleber (50 × 30 cm)

Datenformat **504 × 304 mm** (Endformat 500 × 300 mm + 2 mm Beschnitt), **eckige
Kanten**. „WIR SIND PARTNER VON [Hansefit-Logo]", Navy/Weiß.

- `print/…_Leserichtung_CMYK.pdf` – Motiv in Leserichtung (Standard-Upload)
- `print/…_GESPIEGELT_CMYK.pdf` – gespiegelt (nur falls das Datenblatt
  spiegelverkehrte Daten für Hinterglas-Applikation verlangt)

Build: `scripts/door_sticker.py` (erzeugt beide Varianten).

## Vorschauen

- `stopper_frontback.png` – beide Seiten nebeneinander
- `stopper_hero_preview.png` – Vorderseite
- `kurs_A_anthrazit.png` – Rückseite

## Neu bauen

```bash
cd scripts
# Assets (Logos, Fotos, QR) müssen im selben Verzeichnis liegen wie das Script:
cp ../assets/* .
python3 build_stopper_hero.py      # -> stopper_hero_preview.png + stopper_hero_RGB.pdf
python3 build_kurs_variants.py     # -> kurs_A_anthrazit.png / kurs_D_hell.png + *_RGB.pdf

# RGB -> CMYK (Ghostscript):
gs -dNOPAUSE -dBATCH -dQUIET -sDEVICE=pdfwrite \
   -dColorConversionStrategy=/CMYK -dProcessColorModel=/DeviceCMYK \
   -dPDFSETTINGS=/prepress -dAutoRotatePages=/None \
   -o Stopper_VORNE_CMYK.pdf stopper_hero_RGB.pdf
```

Voraussetzungen: `python3`, `pillow`, `cairosvg`, `ghostscript`.
Schrift: Liberation Sans (Helvetica-Klasse).

## Assets

- `assets/fabio_hi.png` – freigestelltes Hero-Foto (2099 × 2503 px)
- `assets/fabio_m_hi.png` – gespiegelt (für die rechte Bildseite)
- `assets/nf_logo.png`, `assets/hf_logo.png` – Logos NUTRIFITPRO / Hansefit
- `assets/qr.png` – QR-Code → nutrifitpro.de/hansefit

## Marken-Regeln

- Marke immer **NUTRIFITPRO** (komplett groß) oder **nutrifitpro** (komplett klein), ein Wort.
- Marken-Türkis: `#51E9DC`, Anthrazit-BG: `#1C2128`.
- Hansefit-Mitglieder trainieren dauerhaft kostenfrei.
