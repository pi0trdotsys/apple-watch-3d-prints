<div align="center">

# AW44

**3D-printable cases for the Apple Watch 44 mm: a charging keychain and an iPod-style case.**

🇬🇧 English · [🇵🇱 Polski](README.pl.md)

[![CI](https://github.com/pi0trdotsys/apple-watch-3d-prints/actions/workflows/ci.yml/badge.svg)](https://github.com/pi0trdotsys/apple-watch-3d-prints/actions/workflows/ci.yml)
![Apple Watch 44 mm](https://img.shields.io/badge/Apple%20Watch-44%20mm-555555)
![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
[![License](https://img.shields.io/github/license/pi0trdotsys/apple-watch-3d-prints)](LICENSE)

[**3D preview**](https://pi0trdotsys.github.io/apple-watch-3d-prints/) · [Keychain](brelok/) · [iPod-style case](ipod/) · [Report a problem](https://github.com/pi0trdotsys/apple-watch-3d-prints/issues)

</div>

Two models that give an old Apple Watch a new job: it can hang on your keys or become the screen of a small music player. In both, the back of the watch stays open, so the charger attaches without taking the watch out. They fit the 44 mm Series 4, 5, 6 and SE. The STL files are ready to print, and the Python scripts that make them let you change every dimension.

## Screenshots

[![Keychain frame and iPod-style case next to each other, with their dimensions](img/en/hero.png)](https://pi0trdotsys.github.io/apple-watch-3d-prints/)

| Charging from the back | Case taken apart |
|:---:|:---:|
| <img src="img/en/charging-from-the-back.png" width="410" alt="Back of the keychain frame with the round charger attached to the watch"> | <img src="img/en/taken-apart.png" width="410" alt="Exploded view of the iPod-style case: body, wheel, crown extender, knob, button and back cover"> |
| The charger sticks to the watch inside the frame | The parts of the iPod-style case in order of assembly |

These are renders of the models, not photos.

## Features

- **Keychain:** a one-piece frame with a loop for a key ring. Its edge stands 0.6 mm above the glass, so keys do not scratch the screen.
- **iPod-style case:** the watch is the screen, and a knob on the side turns and presses its crown. The back cover has a window for the charger.
- **Everything within reach:** both models leave access to the crown, side button, microphone and speaker.
- **Ready to print:** STL files for home (FDM) printers, laid out for printing. The keychain comes in a TPU and a PETG version, and the crown extender in five sizes.
- **Easy to change:** the watch dimensions and clearances are at the top of each Python script.
- **Collision check:** the scripts check the parts against models of the watch and charger, and save the result in `raport.json`.
- **3D preview in the browser:** rotate the model, show the watch, charger and dimensions, cut it in half or take it apart.

## Getting started

### Choose a model

| | [Keychain](brelok/) | [iPod-style case](ipod/) |
|---|---|---|
| Size | 41.9 × 58.4 × 10.6 mm | 61.8 × 103.5 × 11 mm |
| Material | TPU 95A (or PETG, to test) | PLA or PETG, plus TPU for the crown extender |
| Parts | 1 | 5 and the crown extender |
| Weight | about 4 g | about 40–45 g |
| You also need | a key ring | four M2×6 countersunk screws |
| Files | [`brelok/stl/`](brelok/stl/) | [`ipod/stl/`](ipod/stl/) |

### Print it

For the iPod-style case, start with `ipod_test_rog.stl`. It is a corner that prints in about 30 minutes and shows whether the holes match the crown and side button of your watch. Then print the five crown extenders and keep the one that holds the crown tightly but still slides on by hand.

| Part | Print settings |
|---|---|
| Keychain | back on the bed, as in the file, no supports; 0.2 mm layers, 4 walls; TPU at 20–25 mm/s with cooling |
| Case body | front on the bed, no supports; 0.2 mm layers, 3–4 walls, 15–20% infill |
| Back cover | outer side on the bed |
| Wheel | front on the bed, so the icons come out on the smooth side |
| Crown extender | TPU 95A, socket down |

The assembly steps and more details are in the folder of each model (in Polish).

### See it in 3D

<a href="https://pi0trdotsys.github.io/apple-watch-3d-prints/"><img src="img/en/3d-preview.png" width="640" alt="The 3D preview page with the iPod-style case, a panel with its data and buttons that change the view"></a>

| Where | How |
|---|---|
| In the browser | open [the 3D preview](https://pi0trdotsys.github.io/apple-watch-3d-prints/); it is in Polish or English, like the browser, and a button at the top switches it |
| On your computer | double-click `docs/index.html`; the three.js library loads from the internet |
| On GitHub | click any `.stl` file and GitHub shows it in 3D |

The address of the preview remembers the view, so you can share it as a link, for example [the case taken apart, with the charger](https://pi0trdotsys.github.io/apple-watch-3d-prints/#model=ipod&rozloz=1&ladowarka=1).

### Make your own version

```bash
git clone https://github.com/pi0trdotsys/apple-watch-3d-prints.git
cd apple-watch-3d-prints
pip install -r requirements.txt
python brelok/generuj_brelok.py
python ipod/generuj_ipod.py
```

Change the values at the top of a script and run it again. If the keychain is too tight, raise `luz` (clearance); if the watch moves in it, lower `luz`. Each script writes the parts to `stl/`, the dimensions, weight and collision check to `raport.json`, and the data for the 3D preview to `docs/`.

## Accuracy

Apple publishes only the outline of the watch: 44 × 38 × 10.7 mm. The side profile, corner radius, sensor bulge and crown position are estimates, and you can correct them at the top of the scripts. A real watch can differ by tenths of a millimeter, so start with a test print.

## Tech stack

- Python with manifold3d, trimesh, NumPy, SciPy and Matplotlib
- STL files for FDM printers
- three.js for the 3D preview, published with GitHub Pages

## Development

| Path | What is inside |
|---|---|
| `brelok/` | keychain: script, STL files, renders and cross-sections |
| `ipod/` | iPod-style case: script, STL files, renders and cross-sections |
| `docs/` | the 3D preview page |
| `tests/` | tests of the keychain geometry; run them with `pytest` |
| `img/` | pictures for this README |

On every pull request, GitHub Actions checks the Python files and runs the tests.

## Project status

Active. The fit is checked only against a 3D model of the watch, and only the 44 mm size is supported.

## License

MIT, see [LICENSE](LICENSE). Apple Watch and iPod are trademarks of Apple Inc. This is an independent project, without Apple logos or marks.
