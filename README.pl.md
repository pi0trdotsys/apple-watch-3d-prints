<div align="center">

<a href="https://pi0trdotsys.github.io/apple-watch-3d-prints/"><img src="img/hero.png" alt="AW44: brelok i obudowa iPod dla Apple Watch 44 mm" width="100%"></a>

</div>

# AW44 (apple-watch-3d-prints)

**3D-printable models for Apple Watch 44 mm - charging keychain and more · Modele 3D do druku dla Apple Watch 44 mm - brelok z ładowaniem i nie tylko**

[🇬🇧 English](README.md) · 🇵🇱 Polski

[![CI](https://github.com/pi0trdotsys/apple-watch-3d-prints/actions/workflows/ci.yml/badge.svg)](https://github.com/pi0trdotsys/apple-watch-3d-prints/actions/workflows/ci.yml)
[![License](https://img.shields.io/github/license/pi0trdotsys/apple-watch-3d-prints)](LICENSE)

**druk 3D dla Apple Watch 44 mm** · Series 4 · 5 · 6 · SE

[**▶ interaktywny podgląd 3D**](https://pi0trdotsys.github.io/apple-watch-3d-prints/) · [`01` brelok](brelok/) · [`02` ipod](ipod/)

STL · parametryczne · Python + manifold3d · FDM

Dwa parametryczne modele, które dają staremu Apple Watchowi nowe zadanie. W obu tył zostaje odsłonięty, więc krążek ładowarki przyczepia się **bez wyjmowania zegarka**.

<table>
<tr>
<td width="50%" valign="top">

<a href="brelok/"><img src="brelok/img/01_przod.png" alt="01 brelok"></a>

**`01` / brelok** &nbsp; ramka z oczkiem na klucze

| | |
|---|---|
| wymiary | 41,9 × 58,4 × 10,6 mm |
| materiał | TPU 95A |
| części | 1 |
| masa | ≈ 4 g |

</td>
<td width="50%" valign="top">

<a href="ipod/"><img src="ipod/img/01_przod.png" alt="02 ipod"></a>

**`02` / ipod** &nbsp; obudowa w proporcjach iPoda classic

| | |
|---|---|
| wymiary | 61,8 × 103,5 × 11 mm |
| materiał | PLA / PETG + TPU |
| części | 5 + przedłużka koronki |
| masa | ≈ 40–45 g |

</td>
</tr>
</table>

## Podgląd 3D

[![interaktywny podgląd 3D](img/podglad_interaktywny.png)](https://pi0trdotsys.github.io/apple-watch-3d-prints/)

| gdzie | jak |
|---|---|
| w przeglądarce | [pi0trdotsys.github.io/apple-watch-3d-prints](https://pi0trdotsys.github.io/apple-watch-3d-prints/): obrót, zegarek, ładowarka, wymiary, przekrój, rozkładanie na części |
| lokalnie | otwórz `docs/index.html` (wystarczy dwuklik; three.js ładuje się z internetu) |
| na GitHubie | kliknij dowolny plik `.stl`, a GitHub pokaże go w 3D |

Stan widoku zapisuje się w adresie, np. [`#model=ipod&rozloz=1&ladowarka=1`](https://pi0trdotsys.github.io/apple-watch-3d-prints/#model=ipod&rozloz=1&ladowarka=1).

## Funkcje

- Dwa parametryczne modele generowane w Pythonie: ramka-brelok (wersje STL TPU i PETG) oraz obudowa w stylu iPoda classic (5 części, 5 rozmiarów przedłużki, element testowy)
- Krążek ładowarki przyczepia się bez wyjmowania zegarka
- Każdy model sprawdza kolizje z modelem zegarka i ładowarki (wyniki w `raport.json`)
- Interaktywny podgląd 3D (GitHub Pages): zegarek, ładowarka, wymiary, przekrój, rozkładanie na części

## Technologie

- Python: `manifold3d`, `trimesh`, `numpy`, `scipy`, `matplotlib` (zob. `requirements.txt`)
- Wyjście STL do druku FDM; podgląd three.js w `docs/`

## Jak zacząć

```bash
pip install -r requirements.txt
python brelok/generuj_brelok.py
python ipod/generuj_ipod.py
```

Każdy generator zapisuje:
- `stl/`: części ułożone do druku,
- `raport.json`: wymiary, masę i kontrolę kolizji,
- `docs/dane_*.js`: dane podglądu 3D.

### Struktura

```
apple-watch-3d-prints/
├── brelok/              01 · ramka-brelok
│   ├── stl/             wersje TPU i PETG
│   ├── img/             wizualizacje i przekroje
│   └── generuj_brelok.py
├── ipod/                02 · obudowa iPod
│   ├── stl/             5 części, 5 rozmiarów przedłużki, element testowy
│   ├── img/
│   └── generuj_ipod.py
├── docs/                interaktywny podgląd 3D (GitHub Pages)
├── img/                 grafiki README
└── requirements.txt
```

### Dokładność

Apple podaje tylko obrys koperty: **44 × 38 × 10,7 mm**. Profil boku, promień narożników, wypukłość czujnika i położenie koronki to szacunki. Są zapisane na górze generatorów i można je poprawić.

Każdy model sprawdza kolizje z modelem zegarka i ładowarki (wyniki w `raport.json`). Prawdziwy zegarek może się jednak różnić o dziesiąte części milimetra, dlatego zacznij od wydruku testowego. Szczegóły są w README modelu.

### Uwagi

Apple Watch i iPod są znakami towarowymi Apple Inc. To niezależny projekt, bez logo i oznaczeń Apple.

## Status projektu

Aktywny

## Licencja

MIT - zob. [LICENSE](LICENSE)
