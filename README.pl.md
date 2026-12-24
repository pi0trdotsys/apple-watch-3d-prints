<div align="center">

# AW44

**Obudowy do druku 3D dla Apple Watch 44 mm: brelok z ładowaniem i obudowa w stylu iPoda.**

[🇬🇧 English](README.md) · 🇵🇱 Polski

[![CI](https://github.com/pi0trdotsys/apple-watch-3d-prints/actions/workflows/ci.yml/badge.svg)](https://github.com/pi0trdotsys/apple-watch-3d-prints/actions/workflows/ci.yml)
![Apple Watch 44 mm](https://img.shields.io/badge/Apple%20Watch-44%20mm-555555)
![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
[![Licencja](https://img.shields.io/github/license/pi0trdotsys/apple-watch-3d-prints)](LICENSE)

[**Podgląd 3D**](https://pi0trdotsys.github.io/apple-watch-3d-prints/) · [Brelok](brelok/) · [Obudowa w stylu iPoda](ipod/) · [Zgłoś problem](https://github.com/pi0trdotsys/apple-watch-3d-prints/issues)

</div>

Dwa modele, które dają staremu Apple Watchowi nowe zadanie: może wisieć przy kluczach albo zostać ekranem małego odtwarzacza muzyki. W obu tył zegarka zostaje odsłonięty, więc ładowarka przyczepia się bez wyjmowania go z obudowy. Pasują do Series 4, 5, 6 i SE w rozmiarze 44 mm. Pliki STL są gotowe do druku, a skrypty w Pythonie, które je tworzą, pozwalają zmienić każdy wymiar.

## Zrzuty ekranu

[![Ramka-brelok i obudowa w stylu iPoda obok siebie, z wymiarami](img/hero.png)](https://pi0trdotsys.github.io/apple-watch-3d-prints/)

| Ładowanie od tyłu | Obudowa rozłożona na części |
|:---:|:---:|
| <img src="brelok/img/02_tyl_ladowanie.png" width="410" alt="Tył ramki-breloka z okrągłą ładowarką przyczepioną do zegarka"> | <img src="ipod/img/03_rozlozony.png" width="410" alt="Obudowa w stylu iPoda rozłożona na części: korpus, kółko, przedłużka koronki, pokrętło, przycisk i klapka"> |
| Ładowarka trzyma się zegarka w ramce | Części obudowy w stylu iPoda w kolejności montażu |

To wizualizacje modeli, a nie zdjęcia.

## Funkcje

- **Brelok:** jednoczęściowa ramka z oczkiem na kółko od kluczy. Jej rant wystaje 0,6 mm ponad szkło, więc klucze nie rysują ekranu.
- **Obudowa w stylu iPoda:** zegarek jest ekranem, a pokrętło z boku obraca i wciska jego koronkę. Klapka z tyłu ma okno na ładowarkę.
- **Wszystko pod ręką:** oba modele zostawiają dostęp do koronki, przycisku bocznego, mikrofonu i głośnika.
- **Gotowe do druku:** pliki STL dla domowych drukarek (FDM), ułożone do druku. Brelok jest w wersji TPU i PETG, a przedłużka koronki w pięciu rozmiarach.
- **Łatwe do zmiany:** wymiary zegarka i luzy są na początku każdego skryptu w Pythonie.
- **Kontrola kolizji:** skrypty sprawdzają części z modelem zegarka i ładowarki, a wynik zapisują w `raport.json`.
- **Podgląd 3D w przeglądarce:** obracaj model, pokaż zegarek, ładowarkę i wymiary, przetnij go na pół albo rozłóż na części.

## Jak zacząć

### Wybór modelu

| | [Brelok](brelok/) | [Obudowa w stylu iPoda](ipod/) |
|---|---|---|
| Wymiary | 41,9 × 58,4 × 10,6 mm | 61,8 × 103,5 × 11 mm |
| Materiał | TPU 95A (albo PETG, do testu) | PLA lub PETG oraz TPU na przedłużkę koronki |
| Części | 1 | 5 i przedłużka koronki |
| Masa | około 4 g | około 40–45 g |
| Potrzebne też | kółko do kluczy | cztery wkręty M2×6 z łbem stożkowym |
| Pliki | [`brelok/stl/`](brelok/stl/) | [`ipod/stl/`](ipod/stl/) |

### Druk

Przy obudowie w stylu iPoda zacznij od `ipod_test_rog.stl`. To narożnik, który drukuje się około 30 minut i pokazuje, czy otwory pasują do koronki i przycisku bocznego Twojego zegarka. Potem wydrukuj pięć przedłużek koronki i zostaw tę, która trzyma ciasno, ale da się ją nasunąć palcami.

| Część | Ustawienia druku |
|---|---|
| Brelok | tyłem do stołu, tak jak w pliku, bez podpór; warstwa 0,2 mm, 4 obrysy; TPU 20–25 mm/s z chłodzeniem |
| Korpus obudowy | przodem do stołu, bez podpór; warstwa 0,2 mm, 3–4 obrysy, 15–20% wypełnienia |
| Klapka | zewnętrzną stroną do stołu |
| Kółko | przodem do stołu, wtedy ikony wychodzą na gładkiej stronie |
| Przedłużka koronki | TPU 95A, gniazdem w dół |

Kolejne kroki montażu i więcej szczegółów są w folderze każdego modelu.

### Podgląd w 3D

<a href="https://pi0trdotsys.github.io/apple-watch-3d-prints/"><img src="img/podglad_interaktywny.png" width="640" alt="Strona podglądu 3D z obudową w stylu iPoda, panelem z jej danymi i przyciskami zmiany widoku"></a>

| Gdzie | Jak |
|---|---|
| W przeglądarce | otwórz [podgląd 3D](https://pi0trdotsys.github.io/apple-watch-3d-prints/) |
| Na komputerze | kliknij dwukrotnie `docs/index.html`; biblioteka three.js wczytuje się z internetu |
| Na GitHubie | kliknij dowolny plik `.stl`, a GitHub pokaże go w 3D |

Adres podglądu zapamiętuje widok, więc możesz go wysłać jako link, na przykład [obudowa rozłożona na części, z ładowarką](https://pi0trdotsys.github.io/apple-watch-3d-prints/#model=ipod&rozloz=1&ladowarka=1).

### Własna wersja

```bash
git clone https://github.com/pi0trdotsys/apple-watch-3d-prints.git
cd apple-watch-3d-prints
pip install -r requirements.txt
python brelok/generuj_brelok.py
python ipod/generuj_ipod.py
```

Zmień wartości na początku skryptu i uruchom go ponownie. Jeśli brelok jest za ciasny, zwiększ `luz`, a jeśli zegarek się w nim rusza, zmniejsz go. Każdy skrypt zapisuje części w `stl/`, wymiary, masę i kontrolę kolizji w `raport.json`, a dane podglądu 3D w `docs/`.

## Dokładność

Apple podaje tylko obrys zegarka: 44 × 38 × 10,7 mm. Profil boku, promień narożników, wypukłość czujnika i położenie koronki to szacunki, które możesz poprawić na początku skryptów. Prawdziwy zegarek może się różnić o dziesiąte części milimetra, dlatego zacznij od wydruku testowego.

## Technologie

- Python z bibliotekami manifold3d, trimesh, NumPy, SciPy i Matplotlib
- pliki STL dla drukarek FDM
- three.js w podglądzie 3D, publikowanym przez GitHub Pages

## Dla deweloperów

| Ścieżka | Co zawiera |
|---|---|
| `brelok/` | brelok: skrypt, pliki STL, wizualizacje i przekroje |
| `ipod/` | obudowa w stylu iPoda: skrypt, pliki STL, wizualizacje i przekroje |
| `docs/` | strona z podglądem 3D |
| `tests/` | testy geometrii breloka; uruchomisz je poleceniem `pytest` |
| `img/` | obrazy do tego README |

Przy każdym pull requeście GitHub Actions sprawdza pliki Pythona i uruchamia testy.

## Status projektu

Aktywny. Dopasowanie jest sprawdzone tylko z modelem 3D zegarka, a obsługiwany jest tylko rozmiar 44 mm.

## Licencja

MIT, zobacz [LICENSE](LICENSE). Apple Watch i iPod są znakami towarowymi Apple Inc. To niezależny projekt, bez logo i oznaczeń Apple.
