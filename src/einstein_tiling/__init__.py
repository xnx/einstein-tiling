"""Generate aperiodic tilings by the hat and the Spectre.

The hat tilings are built from the clusters of arXiv:2303.10798, and the
Spectre tilings by the substitution of arXiv:2305.17743.

    import einstein_tiling as et

    tiles = et.supertile("H", level=4)
    assert not et.label_violations(tiles)
    svg = et.tiling_svg(tiles, width=1200)

    svg = et.spectre_svg(et.spectre_supertile("Delta", level=4))
"""

from importlib.metadata import version

from .hat_data import CLUSTERS
from .spectre import spectre_edges, spectre_polygons, spectre_supertile
from .substitute import supertile
from .svg import (COLOURS, SPECTRE_COLOURS, clusters_svg, hat_polygons,
                  metatile_polygons, spectre_svg, tiling_svg)
from .validate import hat_edges, label_violations, rim

__all__ = [
    "CLUSTERS",
    "COLOURS",
    "SPECTRE_COLOURS",
    "clusters_svg",
    "hat_edges",
    "hat_polygons",
    "label_violations",
    "metatile_polygons",
    "rim",
    "spectre_edges",
    "spectre_polygons",
    "spectre_supertile",
    "spectre_svg",
    "supertile",
    "tiling_svg",
]
__version__ = version("einstein-tiling")
