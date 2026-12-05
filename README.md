<div align="center">

<a href="https://pi0trdotsys.github.io/apple-watch-3d-prints/"><img src="img/hero.png" alt="AW44: keychain and iPod-style case for Apple Watch 44 mm" width="100%"></a>

</div>

# AW44 (apple-watch-3d-prints)

**3D-printable models for Apple Watch 44 mm - charging keychain and more · Modele 3D do druku dla Apple Watch 44 mm - brelok z ładowaniem i nie tylko**

🇬🇧 English · [🇵🇱 Polski](README.pl.md)

[![CI](https://github.com/pi0trdotsys/apple-watch-3d-prints/actions/workflows/ci.yml/badge.svg)](https://github.com/pi0trdotsys/apple-watch-3d-prints/actions/workflows/ci.yml)
[![License](https://img.shields.io/github/license/pi0trdotsys/apple-watch-3d-prints)](LICENSE)

**3D printing for Apple Watch 44 mm** · Series 4 · 5 · 6 · SE

[**▶ Interactive 3D preview**](https://pi0trdotsys.github.io/apple-watch-3d-prints/) · [`01` keychain](brelok/) · [`02` ipod](ipod/)

STL · parametric · Python + manifold3d · FDM

Two parametric models that give an old Apple Watch a new job. In both, the back stays exposed, so the charger puck attaches **without taking the watch out**.

<table>
<tr>
<td width="50%" valign="top">

<a href="brelok/"><img src="brelok/img/01_przod.png" alt="01 keychain"></a>

**`01` / keychain** &nbsp; frame with a key ring loop

| | |
|---|---|
| dimensions | 41.9 × 58.4 × 10.6 mm |
| material | TPU 95A |
| parts | 1 |
| weight | ≈ 4 g |

</td>
<td width="50%" valign="top">

<a href="ipod/"><img src="ipod/img/01_przod.png" alt="02 ipod"></a>

**`02` / ipod** &nbsp; case in iPod classic proportions

| | |
|---|---|
| dimensions | 61.8 × 103.5 × 11 mm |
| material | PLA / PETG + TPU |
| parts | 5 + crown extender |
| weight | ≈ 40–45 g |

</td>
</tr>
</table>

## 3D preview

[![Interactive 3D preview](img/podglad_interaktywny.png)](https://pi0trdotsys.github.io/apple-watch-3d-prints/)

| where | how |
|---|---|
| in the browser | [pi0trdotsys.github.io/apple-watch-3d-prints](https://pi0trdotsys.github.io/apple-watch-3d-prints/): rotation, watch, charger, dimensions, cross-section, exploded view |
| locally | open `docs/index.html` (a double-click is enough; three.js loads from the internet) |
| on GitHub | click any `.stl` file and GitHub shows it in 3D |

The view state is stored in the address, e.g. [`#model=ipod&rozloz=1&ladowarka=1`](https://pi0trdotsys.github.io/apple-watch-3d-prints/#model=ipod&rozloz=1&ladowarka=1).

## Features

- Two parametric models generated from Python: a keychain frame (TPU and PETG STL versions) and an iPod-classic-style case (5 parts, 5 crown-extender sizes, a test piece)
- Charger puck attaches without removing the watch
- Every model checks collisions against the watch and charger models (results in `raport.json`)
- Interactive 3D preview (GitHub Pages) with watch, charger, dimensions, cross-section and exploded view

## Tech stack

- Python with `manifold3d`, `trimesh`, `numpy`, `scipy`, `matplotlib` (see `requirements.txt`)
- STL output for FDM printing; three.js preview in `docs/`

## Getting started

```bash
pip install -r requirements.txt
python brelok/generuj_brelok.py
python ipod/generuj_ipod.py
```

Each generator writes:
- `stl/`: parts laid out for printing,
- `raport.json`: dimensions, weight and collision check,
- `docs/dane_*.js`: data for the 3D preview.

### Structure

```
apple-watch-3d-prints/
├── brelok/              01 · keychain frame
│   ├── stl/             TPU and PETG versions
│   ├── img/             renders and cross-sections
│   └── generuj_brelok.py
├── ipod/                02 · iPod case
│   ├── stl/             5 parts, 5 extender sizes, test piece
│   ├── img/
│   └── generuj_ipod.py
├── docs/                interactive 3D preview (GitHub Pages)
├── img/                 README graphics
└── requirements.txt
```

### Accuracy

Apple only publishes the outline of the case: **44 × 38 × 10.7 mm**. The side profile, corner radius, sensor bulge and crown position are estimates. They are stored at the top of the generators and can be corrected.

Each model checks collisions with the watch and charger models (results in `raport.json`). A real watch may still differ by tenths of a millimetre, so start with a test print. Details are in each model's README.

### Notes

Apple Watch and iPod are trademarks of Apple Inc. This is an independent project, without Apple logos or marks.

## Project status

Active

## License

MIT - see [LICENSE](LICENSE)
