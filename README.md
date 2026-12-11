# Crystal Structure Engineering

> **Status: v0.1.0 implemented; automated runtime checks passed on Python 3.10 and 3.12.**

## Objective

Generate reproducible atomistic models of halide perovskites, defects and interfaces.

## Planned technology stack

ASE, pymatgen, NumPy.

## Initial scientific case study

Ideal cubic CsPbI3 as a geometric reference, not a claim of room-temperature phase stability.

## Development roadmap (implementation status)

- [x] **M1:** Generate and export CIF structures.
- [x] **M2:** construct supercells.
- [x] **M3:** introduce vacancies and substitutions with explicit stoichiometry.
- [ ] **M4:** generate surfaces and document termination.
- [ ] **M5:** compute structural descriptors and symmetry.

## Scientific validation and acceptance criteria

Check composition, periodicity, atom counts, minimum distances and CIF round trips; distinguish idealized structures from relaxed models.

## Proposed repository structure

```text
src/          # reusable implementation
notebooks/    # executable examples and explanations
tests/        # numerical and software regression tests
data/         # small synthetic or licensed inputs and provenance
examples/     # reproducible workflows
docs/         # methodology and validation notes
```

## Reproducibility

The first implementation provides installation instructions, minimum dependency versions, example inputs and test commands. Notebooks will support VS Code/Jupyter. Record units, random seeds where applicable, numerical settings and data provenance. Do not commit credentials, confidential research data or large generated outputs.

## Planned deliverables

A documented runnable workflow, automated tests, a reproducible case study and a versioned release with clearly stated scientific limitations.

## Maintainer

Paulo Ernesto Marchezi, PhD — [scientific computing portfolio](https://github.com/pauloernestom).

See the repository LICENSE for licensing terms.

## Version 0.1.0

ASE and pymatgen toolkit for ideal cubic inorganic ABX3 perovskites, diagonal supercells, vacancies, substitutions, interstitials, symmetry analysis and CIF export.

```bash
python -m pip install -e ".[dev]"
pytest -v
```

```python
from crystal_engineering import *
a = cubic_perovskite("Cs", "Pb", "I", 6.3)
s = supercell(a, (2,2,2))
v = vacancy(s, sites(s,"I")[0])
export_cif(v, "outputs/vacancy.cif")
print(symmetry(a))
```

Notebooks: 01_perovskite_structures and 02_supercells_and_defects. CI runs pytest and notebooks. Lattice constants are illustrative; structures are unrelaxed, not predictions of phase stability. Defects have no assigned electronic charge state. Molecular cations, formation energies and octahedral tilts are outside this release. CIFs use explicit sites; indices are zero-based. Generated files stay local.

## Runtime verification

[GitHub Actions run #6](https://github.com/pauloernestom/crystal-structure-engineering/actions/runs/48787463301) completed successfully for commit `b59b5a24db3971606652c924aa7db1428293406a` on Python 3.10 and 3.12. Dependency installation, pytest and execution of both notebooks succeeded in both environments. These are software and idealized geometric validation checks, not experimental or energetic validation.
