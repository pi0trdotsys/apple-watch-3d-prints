"""Podgląd 3D (docs/index.html) mówi po polsku i po angielsku: test pada, gdy tekst nie ma jednego z języków."""

import re
from pathlib import Path

HTML = (Path(__file__).parent.parent / "docs" / "index.html").read_text(encoding="utf-8")
CIALO, SKRYPT = HTML.split("<body>")[1].split("<script>", 1)
NAPIS = r"'((?:[^'\\]|\\.)*)'"
PARY = re.findall(r"\btr\(\s*" + NAPIS + r"\s*,\s*" + NAPIS + r"\s*\)", SKRYPT)
POLSKIE = re.compile(r"[ąćęłńóśźż]", re.I)
# to samo słowo w obu językach albo tekst dla drugiego języka (przycisk zmiany języka)
PRZELACZNIK = {("EN", "PL"), ("en", "pl"), ("Switch to English", "Przełącz na polski")}


def bez_komentarzy(kod):
    return re.sub(r"/\*.*?\*/", "", re.sub(r"(?m)(^|\s)//.*$", "", kod), flags=re.S)


def test_kazde_tr_ma_oba_jezyki():
    assert len(PARY) == len(re.findall(r"\btr\(", bez_komentarzy(SKRYPT)))
    for pl, en in PARY:
        assert pl.strip() and en.strip(), (pl, en)
        if (pl, en) not in PRZELACZNIK:
            assert pl != en, f"nieprzetłumaczone: {pl}"
            assert not POLSKIE.search(en), f"polski tekst w angielskim: {en}"


def test_nie_ma_polskich_tekstow_poza_tr():
    reszta = re.sub(r"\btr\(\s*" + NAPIS + r"\s*,\s*" + NAPIS + r"\s*\)", "", bez_komentarzy(SKRYPT))
    assert not [w for w in reszta.splitlines() if POLSKIE.search(w)]


def test_teksty_w_html_maja_angielski():
    for znacznik, tekst in re.findall(r"<([^<>]+)>([^<>]+)<", CIALO):
        if POLSKIE.search(tekst) or tekst.strip() in {"brelok", "widok", "druk 3D"}:
            en = re.search(r'data-en="([^"]+)"', znacznik)
            assert en and not POLSKIE.search(en.group(1)), tekst
