"""Full Freund--Rubin diagonal NSNS84 four-point kernel and round integral.

Uses the established six-fermion correlator, with a new full-source
intersection count. It does not import or rerun mixed Clifford checks.
K_full=K_plus+K_minus=-sqrt(2)*m*Gamma1234. A unit Gamma0A source
has half this quadratic kernel. Entries are exact Fraction values.
"""
from fractions import Fraction as F
from math import comb
import json


def full_kernel_data():
    counts = [comb(9, 3)*comb(3, t)*comb(6, 3-t) for t in range(4)]
    # Full reflected trace32m²; two six-fermion factors1/8 and state1/84.
    coefficients = [F(32*n, 84*64) for n in counts]
    vectors = [(1, -2, 1, 0), (-1, 0, 1, 0),
               (1, 2, 1, 0), (-1, 4, 1, -8)]
    matrix = [[sum(c*v[i]*v[j] for c,v in zip(coefficients,vectors))
               for j in range(4)] for i in range(4)]
    residues = {'zero': matrix[1][1],
                'one': matrix[3][3],
                'infinity': matrix[1][1]+matrix[3][3]+2*matrix[1][3]}
    power = 2*(matrix[2][2]+matrix[0][0])
    logarithm = 4*sum(residues.values())
    finite = 2*(-matrix[0][3]-matrix[3][0]+matrix[2][3]+matrix[3][2])
    assert counts == [1680, 3780, 1512, 84]
    assert sum(counts) == 84**2
    assert coefficients == [F(10), F(45,2), F(9), F(1,2)]
    assert matrix == [[42,-4,-4,4],[-4,84,0,-16],
                      [-4,0,42,-4],[4,-16,-4,32]]
    assert residues == {'zero':84,'one':32,'infinity':84}
    assert (power,logarithm,finite) == (168,800,-32)
    # Algebraic partial fraction for the t=3 holomorphic factor:
    # (1+z)^3/[z²(1-z)]=-1+4/z+1/z²-8/(z-1).
    a,b,c,d = vectors[3]
    assert [c,b-c,a-b-d,-a] == [1,3,3,1]
    return counts,coefficients,matrix,residues,power,logarithm,finite


if __name__ == '__main__':
    counts,coefficients,matrix,residues,power,logarithm,finite = full_kernel_data()
    print(json.dumps({'full_source':'K_plus+K_minus = -sqrt(2)*m*A',
                      'intersection_counts':counts,
                      'trace_polynomial_coefficients':[str(c) for c in coefficients],
                      'basis':['1','1/z','1/z^2','1/(z-1)'],
                      'full_matrix_divided_by_m_squared':[[str(x) for x in row] for row in matrix],
                      'log_residues_divided_by_m_squared':{key:str(value) for key,value in residues.items()},
                      'round_integral_pi_m_squared_coefficients':{
                          'epsilon^-2':str(power),'log(1/epsilon)':str(logarithm),'finite':str(finite)},
                      'finite_local_scale_change_divided_by_pi_m_squared':{
                          'log(rho0*rhoinfinity)':str(-4*residues['zero']),
                          'log(rho1)':str(-4*residues['one'])},
                      'unit_Gamma0A_kernel':'one half of every full-source quantity'},indent=2))
