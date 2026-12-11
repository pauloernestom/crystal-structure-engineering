"""Unrelaxed geometric point defects; no electronic charge assignment."""
from numbers import Integral
import numpy as np
from ase import Atom
from ase.data import atomic_numbers
from ase.geometry import find_mic

def sites(atoms, element):
    return [i for i,s in enumerate(atoms.get_chemical_symbols()) if s==element]

def _index(atoms,index):
    if not isinstance(index,Integral) or isinstance(index,bool) or not 0<=index<len(atoms):
        raise IndexError("Invalid zero-based site index")
    return int(index)

def _element(symbol):
    if symbol not in atomic_numbers or symbol=="X":
        raise ValueError("Invalid element")

def vacancy(atoms,index):
    i=_index(atoms,index)
    out=atoms.copy()
    del out[i]
    return out

def substitution(atoms,index,element):
    i=_index(atoms,index)
    _element(element)
    out=atoms.copy()
    out[i].symbol=element
    return out

def interstitial(atoms,element,fractional,min_distance=1.0):
    _element(element)
    f=np.asarray(fractional,dtype=float)
    if f.shape!=(3,) or not np.isfinite(f).all() or not np.isfinite(min_distance) or min_distance<=0:
        raise ValueError("Invalid position or minimum distance")
    p=(f%1)@atoms.cell.array
    if len(atoms):
        _,dist=find_mic(atoms.positions-p,atoms.cell,pbc=atoms.pbc)
        if np.min(dist)<min_distance:
            raise ValueError("Interstitial too close to an existing atom")
    out=atoms.copy()
    out.append(Atom(element,position=p))
    return out
