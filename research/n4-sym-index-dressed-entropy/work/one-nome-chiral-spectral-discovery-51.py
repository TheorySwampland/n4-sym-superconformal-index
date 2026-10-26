"""One finite spectral diagnostic for the complete chiral-plus-q kernel.

Run: uv run --with mpmath --with numpy python <this-file>
This diagnostic is not an operator certificate. Mode one is included.
"""

import json
import os
from pathlib import Path

for variable in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS",
                 "VECLIB_MAXIMUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[variable] = "1"

import mpmath as mp
import numpy as np

mp.mp.dps = 90
J = 64
SOURCE_CUTOFF = 100
y = mp.mpf(39)/80
t = y/(mp.sqrt(1+y*y)+1)
c = mp.j*t
theta = mp.mpf(13)/10
p = mp.exp(-theta/17-5*mp.pi*mp.j/102)
q = p**50
xi = mp.j*mp.exp(-theta)
coefficient = np.zeros((SOURCE_CUTOFF,J),complex)
g = np.zeros(SOURCE_CUTOFF,complex)
for m in range(1,SOURCE_CUTOFF+1):
    previous = c**m
    current = m*(1-c*c)*previous/c
    g[m-1] = complex(3*(xi**m-xi**(2*m))/((1-p**m)*(1-q**m))-q**m/(1-q**m))
    for k in range(1,J+1):
        coefficient[m-1,k-1] = complex(mp.sqrt(k)*current)
        following = ((m*(1-c*c)-k*(1+c*c))*current-c*(k-1)*previous)/(c*(k+1))
        previous,current = current,following
matrix = np.real(coefficient.T@((g/np.arange(1,SOURCE_CUTOFF+1))[:,None]*coefficient))
matrix = (matrix+matrix.T)/2
values,vectors = np.linalg.eigh(matrix)
top_vector = vectors[:,-1]
if top_vector[0] < 0:
    top_vector = -top_vector
result = {'status':'Finite midpoint spectrum diagnostic only; no source or full-mode remainder certificate.',
          'height':str(y),'imaginary_center':str(t),'matrix_order':J,'source_cutoff':SOURCE_CUTOFF,
          'largest_eigenvalues':values[-8:].tolist(),'leading_vector':top_vector.tolist(),
          'matrix':matrix.tolist()}
Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({key:value for key,value in result.items() if key not in ('matrix','leading_vector')},indent=2),flush=True)
