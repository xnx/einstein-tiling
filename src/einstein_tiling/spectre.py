"""Tilings by the Spectre (arXiv:2305.17743), built by substitution.

Adapted from buildSpectreBase() and buildSupertiles() in spectre.js from
spectreviz, https://cs.uwaterloo.ca/~csk/spectre/, Copyright (c) 2023
Craig S. Kaplan, BSD-3-Clause.

Every edge of the Spectre is one unit long and at a multiple of 30 degrees to
the x-axis, so its corners have exact coordinates in the ring Z[z], where
z = e^(i*pi/6). A point (a, b, c, d) stands for a + b*z + c*z^2 + d*z^3; since
z^4 = z^2 - 1, four integers are enough. Convert to Cartesian coordinates with
to_xy() only for output.

A placement (k, reflected, t) is a rigid motion: reflect in the x-axis if
`reflected`, rotate anticlockwise by k * 30 degrees, then translate by t.
"""

import math

ORIGIN = (0, 0, 0, 0)
IDENTITY = (0, False, ORIGIN)
HALF_ROOT_3 = math.sqrt(3) / 2


def add(p, q):
    """Return the sum of two points."""
    return p[0] + q[0], p[1] + q[1], p[2] + q[2], p[3] + q[3]


def sub(p, q):
    """Return the difference of two points."""
    return p[0] - q[0], p[1] - q[1], p[2] - q[2], p[3] - q[3]


def rotate(p, k=1):
    """Rotate p anticlockwise about the origin by k * 30 degrees."""
    a, b, c, d = p
    for _ in range(k % 12):
        a, b, c, d = -d, a, b + d, c
    return a, b, c, d


def reflect(p):
    """Reflect p in the x-axis."""
    a, b, c, d = p
    return a + c, b, -c, -b - d


def place(p, placement):
    """Apply a placement to the point p."""
    k, reflected, t = placement
    return add(rotate(reflect(p) if reflected else p, k), t)


def compose(outer, inner):
    """Return the placement that applies `inner`, then `outer`."""
    k1, reflected1, _ = outer
    k2, reflected2, t2 = inner
    k = k1 - k2 if reflected1 else k1 + k2
    return k % 12, reflected1 != reflected2, place(t2, outer)


def to_xy(p):
    """Return the Cartesian coordinates of p."""
    a, b, c, d = p
    return a + HALF_ROOT_3 * b + c / 2, b / 2 + HALF_ROOT_3 * c + d


# The 14 corners of the Spectre, anticlockwise. Corner 10 lies on the straight
# line from corner 9 to corner 11, so the outline has one edge of length 2.
SPECTRE = [(0, 0, 0, 0), (1, 0, 0, 0), (2, 0, -1, 0), (2, 1, -1, 0),
           (2, 1, -1, 1), (3, 1, -1, 1), (3, 1, 0, 1), (3, 0, 0, 2),
           (3, -1, 0, 2), (2, -1, 1, 2), (1, -1, 1, 2), (0, -1, 1, 2),
           (0, -1, 0, 2), (0, 0, 0, 1)]

# The nine tiles of the substitution, in Greek alphabetical order. Gamma is the
# Mystic: two Spectres, the second turned by 30 degrees about corner 8 of the
# first. Each of the others is a single Spectre.
NAMES = ("Gamma", "Delta", "Theta", "Lambda", "Xi", "Pi", "Sigma", "Phi",
         "Psi")
MYSTIC = [IDENTITY, (1, False, SPECTRE[8])]

# The four key points of every tile at level 0, which fix how tiles fit
# together. A supertile has four key points of its own, at the same places on
# its outline.
KEYS = [SPECTRE[3], SPECTRE[5], SPECTRE[7], SPECTRE[11]]

# The first of a supertile's eight tiles stays where it is, and seven steps
# place the others in turn, each against the one before. In each step
# (turn, previous, new), the new tile is turned a further turn * 30 degrees,
# and its key point `new` is put on key point `previous` of the tile before.
STEPS = [(2, 3, 1), (0, 2, 0), (2, 3, 1), (2, 3, 1), (0, 2, 0), (2, 3, 1),
         (-4, 3, 3)]

# The tiles in each supertile, in the order STEPS places them. The Gamma
# supertile leaves its third place empty.
SUPERTILES = {
    "Gamma": ["Pi", "Delta", None, "Theta", "Sigma", "Xi", "Phi", "Gamma"],
    "Delta": ["Xi", "Delta", "Xi", "Phi", "Sigma", "Pi", "Phi", "Gamma"],
    "Theta": ["Psi", "Delta", "Pi", "Phi", "Sigma", "Pi", "Phi", "Gamma"],
    "Lambda": ["Psi", "Delta", "Xi", "Phi", "Sigma", "Pi", "Phi", "Gamma"],
    "Xi": ["Psi", "Delta", "Pi", "Phi", "Sigma", "Psi", "Phi", "Gamma"],
    "Pi": ["Psi", "Delta", "Xi", "Phi", "Sigma", "Psi", "Phi", "Gamma"],
    "Sigma": ["Xi", "Delta", "Xi", "Phi", "Sigma", "Pi", "Lambda", "Gamma"],
    "Phi": ["Psi", "Delta", "Psi", "Phi", "Sigma", "Pi", "Phi", "Gamma"],
    "Psi": ["Psi", "Delta", "Psi", "Phi", "Sigma", "Psi", "Phi", "Gamma"],
}

# The substitution reflects a supertile's children in the y-axis: a reflection
# in the x-axis followed by a half turn.
MIRROR = (6, True, ORIGIN)


def inflate(keys):
    """Return the placements of a supertile's children, and its key points.

    `keys` are the key points of the tiles at one level, and the placements
    are in the frame of a supertile at the next.
    """
    placements = [IDENTITY]
    angle = 0
    for turn, previous, new in STEPS:
        angle += turn
        target = place(keys[previous], placements[-1])
        placements.append((angle % 12, False,
                           sub(target, rotate(keys[new], angle))))
    placements = [compose(MIRROR, p) for p in placements]
    keys = [place(keys[2], placements[6]), place(keys[1], placements[5]),
            place(keys[2], placements[3]), place(keys[1], placements[0])]
    return placements, keys


def spectre_supertile(name, level):
    """Return the tiles of a Spectre supertile, placed with integer coordinates.

    `name` is one of "Gamma", "Delta", "Theta", "Lambda", "Xi", "Pi",
    "Sigma", "Phi" or "Psi", and `level` is the number of substitution steps:
    level 0 is a single tile, and each level multiplies the number of tiles by
    about 7.87. Each tile is a single Spectre, apart from Gamma, the Mystic,
    which is two.

    Each placed tile is a tuple (name, k, t): the tile of that name, rotated
    anticlockwise by k * 30 degrees about its origin, then moved by t. A point
    (a, b, c, d) stands for a + b z + c z^2 + d z^3, where z = exp(i pi / 6),
    in units of the Spectre's edge. The substitution reflects the tiles at
    each level, so odd levels are reflected back: every Spectre has the same
    handedness, and the tiles are never reflected.

    Raises ValueError for an unknown name or a negative level.
    """
    if name not in SUPERTILES:
        raise ValueError(f"unknown supertile {name!r}: use "
                         f"{', '.join(NAMES)}")
    if level < 0:
        raise ValueError(f"level must not be negative: {level}")
    keys = KEYS
    levels = []
    for _ in range(level):
        placements, keys = inflate(keys)
        levels.append(placements)

    placed = []

    def expand(name, level, placement):
        if level == 0:
            k, reflected, t = placement
            assert not reflected
            placed.append((name, k, t))
            return
        for child, inner in zip(SUPERTILES[name], levels[level - 1]):
            if child:
                expand(child, level - 1, compose(placement, inner))

    expand(name, level, MIRROR if level % 2 else IDENTITY)
    return placed


def _outlines():
    """Return the corners of each tile's Spectres, in each orientation.

    The result maps (name, k) to a list of (odd, corners) pairs, where `odd`
    is True for the second Spectre of the Mystic.
    """
    outlines = {}
    for name in NAMES:
        spectres = MYSTIC if name == "Gamma" else [IDENTITY]
        for k in range(12):
            turn = (k, False, ORIGIN)
            outlines[name, k] = [
                (i == 1, [place(v, compose(turn, s)) for v in SPECTRE])
                for i, s in enumerate(spectres)]
    return outlines


def spectre_outlines(tiles):
    """Yield (name, odd, corners) for each Spectre in a patch, exactly.

    `corners` are the Spectre's 14 corners, anticlockwise, as points of the
    ring described in spectre_supertile().
    """
    outlines = _outlines()
    for name, k, (ta, tb, tc, td) in tiles:
        for odd, corners in outlines[name, k]:
            yield name, odd, [(a + ta, b + tb, c + tc, d + td)
                              for a, b, c, d in corners]


def spectre_polygons(tiles):
    """Yield (name, odd, vertices) for each Spectre in a patch.

    `name` is the tile the Spectre belongs to, and `odd` is True for the
    second Spectre of each Mystic (the Gamma tile): it is the only one turned
    by an odd multiple of 30 degrees. `vertices` lists the Spectre's 14
    corners as Cartesian (x, y) pairs, anticlockwise, in units of its edge.
    """
    for name, odd, corners in spectre_outlines(tiles):
        yield name, odd, [to_xy(v) for v in corners]


def spectre_edges(tiles):
    """Return the set of directed Spectre edges in a patch, as (p, q) pairs.

    Every Spectre is traced anticlockwise, with its edge of length 2 split in
    two, so two Spectres that meet share an edge in opposite directions.
    Raises ValueError if any directed edge is used twice: two Spectres
    overlap there.
    """
    edges = set()
    for _, _, corners in spectre_outlines(tiles):
        for edge in zip(corners, corners[1:] + corners[:1]):
            if edge in edges:
                raise ValueError(f"Spectres overlap on edge {edge}")
            edges.add(edge)
    return edges
