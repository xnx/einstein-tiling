# einstein-tiling

[![PyPI](https://img.shields.io/pypi/v/einstein-tiling)](https://pypi.org/project/einstein-tiling/)
[![Python versions](https://img.shields.io/pypi/pyversions/einstein-tiling)](https://pypi.org/project/einstein-tiling/)
[![Tests](https://github.com/xnx/einstein-tiling/actions/workflows/tests.yml/badge.svg)](https://github.com/xnx/einstein-tiling/actions/workflows/tests.yml)
[![Documentation](https://app.readthedocs.org/projects/einstein-tiling/badge/?version=stable)](https://einstein-tiling.readthedocs.io/en/stable/)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24052879.svg)](https://doi.org/10.5281/zenodo.24052879)

Generate aperiodic tilings by the hat and the Spectre, the monotiles of Smith,
Myers, Kaplan and Goodman-Strauss, as SVG images. Hat tilings are built from
the clusters and matching rules of
[An aperiodic monotile](https://doi.org/10.5070/C64163843), and Spectre
tilings by the substitution of
[A chiral aperiodic monotile](https://doi.org/10.5070/C64264241).

It has no dependencies, and uses exact integer coordinates throughout. The
documentation is at https://einstein-tiling.readthedocs.io.

## Command line

```console
$ einstein-tiling tiling --level 4 -o tiling.svg
$ einstein-tiling tiling --level 3 --metatiles --no-crop -o patch.svg
$ einstein-tiling clusters -o clusters.svg
$ einstein-tiling check --level 5
$ einstein-tiling tiling --colour 'H=#d0e4f5' --colour reflected=navy -o tiling.svg
$ einstein-tiling spectre --level 4 -o spectre.svg
$ einstein-tiling spectre --level 3 --straight --colour odd=navy -o tile11.svg
```

For hat tilings, the colour names are `H`, `T`, `P` and `F` for the hats in
each kind of cluster, `reflected` for the reflected hats, `outline`,
`metatile` and `background`. For Spectre tilings, they are the names of the
nine tiles, `Gamma` to `Psi`, `odd` for the second Spectre of each Mystic,
`outline` and `background`. Any SVG colour works, including `none`.

## Python

```python
import einstein_tiling as et

tiles = et.supertile("H", level=4)
assert not et.label_violations(tiles)

with open("tiling.svg", "w") as f:
    f.write(et.tiling_svg(tiles, width=1200, colours={"reflected": "navy"}))

for cluster, reflected, vertices in et.hat_polygons(tiles):
    ...  # Each hat's (x, y) vertices, for use with any plotting library.

spectres = et.spectre_supertile("Delta", level=4)
with open("spectre.svg", "w") as f:
    f.write(et.spectre_svg(spectres, width=1200))
```

## Citing

If you use this software, please cite it, and the papers it implements. The
software's DOI, [10.5281/zenodo.24052879](https://doi.org/10.5281/zenodo.24052879),
always points to the latest version; each version also has its own DOI, listed
on Zenodo. GitHub's "Cite this repository" button gives the details from
`CITATION.cff`.

- David Smith, Joseph Samuel Myers, Craig S. Kaplan and Chaim Goodman-Strauss,
  "An aperiodic monotile", *Combinatorial Theory* 4(1) (2024),
  [doi:10.5070/C64163843](https://doi.org/10.5070/C64163843).
- David Smith, Joseph Samuel Myers, Craig S. Kaplan and Chaim Goodman-Strauss,
  "A chiral aperiodic monotile", *Combinatorial Theory* 4(2) (2024),
  [doi:10.5070/C64264241](https://doi.org/10.5070/C64264241).

## Licence

BSD-3-Clause. The substitution rules are adapted from two programs by
Craig S. Kaplan, under the same licence:
[hatviz](https://github.com/isohedral/hatviz) for the hat (see
`LICENSES/hatviz-BSD-3-Clause.txt`), and
[spectreviz](https://cs.uwaterloo.ca/~csk/spectre/) for the Spectre, with its
corners and curved edges (see `LICENSES/spectreviz-BSD-3-Clause.txt`).
