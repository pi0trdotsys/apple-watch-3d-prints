"""Testy geometrii generatora breloka (brelok/generuj_brelok.py)."""

import importlib.util
import math
from pathlib import Path

import pytest

trimesh = pytest.importorskip("trimesh")
pytest.importorskip("manifold3d")

ROOT = Path(__file__).resolve().parents[1]


def load(relative):
    path = ROOT / relative
    spec = importlib.util.spec_from_file_location(path.stem, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)  # main() jest za osłoną __main__, więc nic się nie generuje
    return module


@pytest.fixture(scope="module")
def brelok():
    return load("brelok/generuj_brelok.py")


# ── punkty obrysu ───────────────────────────────────────────────────────────
def test_rrect_pts_counts_and_height(brelok):
    pts = brelok.rrect_pts(38, 44, 10, 2.5, n=8)
    assert len(pts) == 4 * (8 + 1)
    assert {z for _, _, z in pts} == {2.5}


def test_rrect_pts_stay_inside_requested_box(brelok):
    pts = brelok.rrect_pts(38, 44, 10, 0.0)
    assert max(abs(x) for x, _, _ in pts) == pytest.approx(19, abs=1e-6)
    assert max(abs(y) for _, y, _ in pts) == pytest.approx(22, abs=1e-6)


def test_rrect_pts_clamps_oversized_radius(brelok):
    pts = brelok.rrect_pts(10, 10, 999, 0.0)
    assert all(math.isfinite(c) for p in pts for c in p)
    assert max(abs(x) for x, _, _ in pts) <= 5 + 1e-6


def test_circle_pts_lie_on_the_circle(brelok):
    pts = brelok.circle_pts(20, 1.0, n=64)
    assert len(pts) == 64
    assert all(math.hypot(x, y) == pytest.approx(10) for x, y, _ in pts)


# ── bryły ───────────────────────────────────────────────────────────────────
def test_watch_body_is_a_solid_and_clearance_grows_it(brelok):
    body = brelok.zegarek_korpus()
    assert body.volume() > 0
    assert brelok.zegarek_korpus(luz=0.25).volume() > body.volume()


def test_full_watch_is_watertight(brelok):
    mesh = brelok.to_trimesh(brelok.zegarek_pelny())
    assert mesh.is_watertight
    assert mesh.volume > 0


@pytest.mark.parametrize("variant", ["TPU", "PETG"])
def test_frame_does_not_collide_with_watch(brelok, variant):
    frame, z_bottom = brelok.ramka(brelok.WARIANTY[variant])
    assert frame.volume() > 0
    assert (frame ^ brelok.zegarek_pelny()).volume() == pytest.approx(0, abs=1e-3)


# ── nawisy ──────────────────────────────────────────────────────────────────
def test_overhang_area_is_zero_for_a_plain_box(brelok):
    box = trimesh.creation.box(extents=(10, 10, 10))
    assert brelok.overhang_area(box) == pytest.approx(0)


def test_overhang_area_detects_a_flat_ceiling(brelok):
    # prosty "stół": dolna ściana leży na stole (pomijana), a płyta wisząca wyżej tworzy nawis
    slab = trimesh.creation.box(extents=(10, 10, 1))
    slab.apply_translation((0, 0, 5))
    base = trimesh.creation.box(extents=(2, 2, 10))
    base.apply_translation((0, 0, 0))
    mesh = trimesh.util.concatenate([base, slab])
    assert brelok.overhang_area(mesh) > 50
