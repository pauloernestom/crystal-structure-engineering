"""Ideal cubic ABX3 prototypes and ASE/pymatgen interoperability."""
from pathlib import Path
from numbers import Integral
import numpy as np
from ase import Atoms
from ase.data import atomic_numbers
from ase.io import read, write
from pymatgen.io.ase import AseAtomsAdaptor
from pymatgen.symmetry.analyzer import SpacegroupAnalyzer

def cubic_perovskite(a="Cs", b="Pb", x="I", lattice=6.3):
    """Unrelaxed Pm-3m prototype; lattice in angstrom."""
    if any(s not in atomic_numbers or s == "X" for s in (a,b,x)):
        raise ValueError("Expected real element symbols")
    if not np.isfinite(lattice) or lattice <= 0:
        raise ValueError("Positive finite lattice required")
    return Atoms([a,b,x,x,x], scaled_positions=[
        [0,0,0],[.5,.5,.5],[.5,.5,0],[.5,0,.5],[0,.5,.5]],
        cell=np.eye(3)*lattice,pbc=True)

def supercell(atoms, repeats=(2,2,2)):
    if len(repeats)!=3 or any(not isinstance(n,Integral) or isinstance(n,bool) or n<1 for n in repeats):
        raise ValueError("Three positive integer repeats required")
    return atoms.repeat(tuple(repeats))

def to_pymatgen(atoms):
    return AseAtomsAdaptor.get_structure(atoms)

def to_ase(structure):
    if not structure.is_ordered:
        raise ValueError("Disordered occupancies cannot be converted to ASE")
    return AseAtomsAdaptor.get_atoms(structure)

def symmetry(atoms, symprec=1e-3):
    s=SpacegroupAnalyzer(to_pymatgen(atoms),symprec=symprec)
    return {"symbol":s.get_space_group_symbol(),"number":s.get_space_group_number()}

def export_cif(atoms,path):
    path=Path(path)
    path.parent.mkdir(parents=True,exist_ok=True)
    write(path,atoms,format="cif")
    return path

def read_cif(path):
    return read(path,format="cif")
