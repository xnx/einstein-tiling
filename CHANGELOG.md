# Changelog

## 0.4.0 (15 December 2026)

### Added

- Tilings by the Spectre, the chiral aperiodic monotile of arXiv:2305.17743,
  built by the substitution of Craig S. Kaplan's spectreviz, with exact
  integer coordinates: `spectre_supertile()`, `spectre_svg()`,
  `spectre_polygons()`, `spectre_edges()` and `SPECTRE_COLOURS`, and the
  `spectre` command. The Spectres are drawn with curved edges, or with
  `--straight` (`curved=False`) as Tile(1,1), the polygon with straight
  edges.

Hat tilings are unchanged.

## 0.3.0 (8 November 2026)

### Added

- Documentation at https://einstein-tiling.readthedocs.io: a user guide, an
  explanation of how the tilings are made, and an API reference. Its examples
  are tested with the rest of the code.
- Links to the documentation and this changelog on the PyPI page.

The code is unchanged, apart from fuller docstrings.

## 0.2.0 (3 November 2026)

### Added

- Colours for every part of a tiling: `tiling_svg()` now also takes
  `reflected`, `outline`, `metatile` and `background` in `colours`, and the
  `tiling` command has `--colour NAME=COLOUR` (or `--color`). The defaults are
  in `COLOURS`. The default output is unchanged.
- `CITATION.cff`, for GitHub's "Cite this repository".

## 0.1.0 (3 November 2026)

The first release: hat tilings built by substitution, checked against the
matching rules of Figure 4.1 of the paper, and drawn as SVG, from Python or
the command line.
