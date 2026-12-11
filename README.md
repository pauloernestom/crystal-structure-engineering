# Crystal Structure Engineering

> **Status: planned / documentation only.** No implementation or validated results are claimed yet.

## Objective

Generate reproducible atomistic models of halide perovskites, defects and interfaces.

## Planned technology stack

ASE, pymatgen, NumPy.

## Initial scientific case study

Ideal cubic CsPbI3 as a geometric reference, not a claim of room-temperature phase stability.

## Development roadmap

- [ ] **M1:** Generate and export CIF structures.
- [ ] **M2:** construct supercells.
- [ ] **M3:** introduce vacancies and substitutions with explicit stoichiometry.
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

The first implementation milestone will establish installation instructions, dependency versions, example inputs and test commands. Notebooks will support VS Code/Jupyter. Record units, random seeds where applicable, numerical settings and data provenance. Do not commit credentials, confidential research data or large generated outputs.

## Planned deliverables

A documented runnable workflow, automated tests, a reproducible case study and a versioned release with clearly stated scientific limitations.

## Maintainer

Paulo Ernesto Marchezi, PhD — [scientific computing portfolio](https://github.com/pauloernestom).

See the repository LICENSE for licensing terms.
