import numpy as np
import pytest
from crystal_engineering import *

def test_prototype():
    a=cubic_perovskite()
    assert len(a)==5
    assert a.get_chemical_formula()=="CsI3Pb"
    assert a.get_volume()==pytest.approx(6.3**3)
    assert symmetry(a)["number"]==221

@pytest.mark.parametrize("b,x",[("Pb","Br"),("Sn","I")])
def test_variants(b,x):
    a=cubic_perovskite(b=b,x=x)
    assert len(sites(a,x))==3
    assert len(sites(a,b))==1

def test_supercell():
    a=cubic_perovskite()
    s=supercell(a,(2,3,2))
    assert len(s)==60
    assert s.get_volume()==pytest.approx(12*a.get_volume())
    with pytest.raises(ValueError): supercell(a,(2,0,2))

def test_defects():
    a=supercell(cubic_perovskite())
    i=sites(a,"I")[0]
    v=vacancy(a,i)
    assert len(v)==39 and len(sites(v,"I"))==23
    s=substitution(a,i,"Br")
    assert len(s)==40 and len(sites(s,"Br"))==1
    assert len(sites(a,"I"))==24
    t=interstitial(a,"I",[.125,.125,.125])
    assert len(t)==41
    with pytest.raises(ValueError): interstitial(a,"I",[0,0,0])
    with pytest.raises(IndexError): vacancy(a,-1)

def test_roundtrip(tmp_path):
    a=cubic_perovskite()
    b=to_ase(to_pymatgen(a))
    np.testing.assert_allclose(a.cell.array,b.cell.array)
    np.testing.assert_allclose(a.get_scaled_positions(),b.get_scaled_positions())
    c=read_cif(export_cif(a,tmp_path/"a.cif"))
    assert c.get_chemical_formula()==a.get_chemical_formula()
    assert c.get_volume()==pytest.approx(a.get_volume(),rel=1e-5)
