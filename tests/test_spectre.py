import math
from xml.dom.minidom import parseString

import pytest

import einstein_tiling as et
from einstein_tiling.spectre import NAMES, SPECTRE, spectre_outlines, to_xy
from einstein_tiling.svg import _curves

# The number of Spectres in a supertile, for levels 0 to 4. Both sequences
# follow a(n + 1) = 8 a(n) - a(n - 1).
SPECTRES = [1, 9, 71, 559, 4401]
SPECTRES_IN_GAMMA = [2, 8, 62, 488, 3842]

# The corners of the Spectre in spectre.js, from spectreviz.
SPECTREVIZ = [
    (0, 0), (1.0, 0.0), (1.5, -0.8660254037844386),
    (2.366025403784439, -0.36602540378443865),
    (2.366025403784439, 0.6339745962155614),
    (3.366025403784439, 0.6339745962155614), (3.866025403784439, 1.5),
    (3.0, 2.0), (2.133974596215561, 1.5),
    (1.6339745962155614, 2.3660254037844393),
    (0.6339745962155614, 2.3660254037844393),
    (-0.3660254037844386, 2.3660254037844393), (-0.866025403784439, 1.5),
    (0.0, 1.0)]


def spectre_count(tiles):
    return sum(1 for _ in et.spectre_polygons(tiles))


def signed_area(points):
    return sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2)
               in zip(points, points[1:] + points[:1])) / 2


def test_corners_match_spectreviz():
    for corner, (x, y) in zip(SPECTRE, SPECTREVIZ, strict=True):
        assert math.dist(to_xy(corner), (x, y)) < 1e-12


@pytest.mark.parametrize("level", range(5))
@pytest.mark.parametrize("name", NAMES)
def test_spectre_counts(name, level):
    counts = SPECTRES_IN_GAMMA if name == "Gamma" else SPECTRES
    assert spectre_count(et.spectre_supertile(name, level)) == counts[level]


@pytest.mark.parametrize("level", range(4))
@pytest.mark.parametrize("name", NAMES)
def test_spectres_fit_without_gaps_or_overlaps(name, level):
    edges = et.spectre_edges(et.spectre_supertile(name, level))
    # The Spectres meet edge to edge, so the unpartnered edges are the rim,
    # and a supertile has no holes: its rim is a single closed loop.
    outer = et.rim(edges)
    following = dict(outer)
    assert len(following) == len(outer)     # No corner of the rim is shared.
    start = point = outer[0][0]
    for steps in range(1, len(outer) + 1):
        point = following[point]
        if point == start:
            break
    assert point == start and steps == len(outer)


def test_large_patch_has_no_overlaps():
    et.spectre_edges(et.spectre_supertile("Delta", 4))


@pytest.mark.parametrize("level", range(4))
def test_spectres_all_have_the_same_handedness(level):
    # A reflected Spectre would have its corners in clockwise order.
    for _, _, vertices in et.spectre_polygons(
            et.spectre_supertile("Sigma", level)):
        assert signed_area(vertices) == pytest.approx(3 + 3 * math.sqrt(3))


def test_only_odd_spectres_are_turned_by_odd_multiples_of_30_degrees():
    for _, odd, vertices in et.spectre_polygons(
            et.spectre_supertile("Delta", 3)):
        (x0, y0), (x1, y1) = vertices[:2]
        turns = round(math.degrees(math.atan2(y1 - y0, x1 - x0)) / 30)
        assert odd == (turns % 2 == 1)


def test_curved_edges_fit_together():
    tiles = et.spectre_supertile("Delta", 3)
    curves = {}
    for (_, _, corners), (_, _, vertices) in zip(
            spectre_outlines(tiles), et.spectre_polygons(tiles)):
        edges = zip(corners, corners[1:] + corners[:1])
        curves.update(zip(edges, _curves(vertices)))
    shared = 0
    for (p, q), (a1, a2, _) in curves.items():
        if (q, p) in curves:
            b1, b2, _ = curves[q, p]
            assert math.dist(a1, b2) < 1e-9 and math.dist(a2, b1) < 1e-9
            shared += 1
    assert shared > 0


def test_coordinates_are_integers():
    for _, k, t in et.spectre_supertile("Pi", 3):
        assert type(k) is int and 0 <= k < 12
        assert all(type(c) is int for c in t)


def test_duplicate_tile_is_rejected():
    tiles = et.spectre_supertile("Delta", 2)
    with pytest.raises(ValueError):
        et.spectre_edges(tiles + tiles[:1])


def test_removing_a_tile_lengthens_the_rim():
    tiles = et.spectre_supertile("Delta", 3)
    assert (len(et.rim(et.spectre_edges(tiles[:100] + tiles[101:])))
            > len(et.rim(et.spectre_edges(tiles))))


@pytest.mark.parametrize("name, level", [("H", 1), ("delta", 1),
                                         ("Delta", -1)])
def test_bad_arguments_are_rejected(name, level):
    with pytest.raises(ValueError):
        et.spectre_supertile(name, level)


def test_svg_documents_are_well_formed():
    tiles = et.spectre_supertile("Delta", 3)
    parseString(et.spectre_svg(tiles))
    parseString(et.spectre_svg(tiles, curved=False))
    parseString(et.spectre_svg(tiles, crop=False))


@pytest.mark.parametrize("curved, element", [(True, "<path"),
                                             (False, "<polygon")])
def test_whole_patch_draws_every_spectre(curved, element):
    tiles = et.spectre_supertile("Gamma", 2)
    svg = et.spectre_svg(tiles, crop=False, curved=curved)
    assert svg.count(element) == spectre_count(tiles)


def test_level_0_cannot_be_cropped():
    with pytest.raises(ValueError, match="no gap-free rectangle"):
        et.spectre_svg(et.spectre_supertile("Delta", 0))


def test_every_colour_can_be_set():
    colours = {name: f"#{i:06x}"
               for i, name in enumerate(et.SPECTRE_COLOURS, 1)}
    svg = et.spectre_svg(et.spectre_supertile("Sigma", 3), crop=False,
                         colours=colours)
    for value in colours.values():
        assert value in svg


def test_hat_colour_names_are_rejected():
    with pytest.raises(ValueError, match="unknown colour name H"):
        et.spectre_svg(et.spectre_supertile("Delta", 2), colours={"H": "red"})


def test_colour_values_cannot_break_the_svg():
    svg = et.spectre_svg(et.spectre_supertile("Delta", 2),
                         colours={"odd": 'red"/><script>alert(1)</script>'})
    assert "<script>" not in svg
    parseString(svg)
