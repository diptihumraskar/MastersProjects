import numpy as np
from src.solver.utils import connected_components_count, xor

def test_connected_components_count_simple():
    mask = np.zeros((5,5), dtype=bool)
    mask[1,1] = True
    mask[3,3] = True
    assert connected_components_count(mask) == 2

def test_xor():
    a = np.array([[True, False],[False, False]])
    b = np.array([[True, True],[False, False]])
    x = xor(a,b)
    assert x[0,0] == False
    assert x[0,1] == True
