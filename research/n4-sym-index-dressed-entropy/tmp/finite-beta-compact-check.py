"""Preserved finite-beta probe; run with uv run --no-project --with mpmath python.

The main probe and appended spot check below preserve the two executed heredoc
bodies from 2026-10-18. Saving this file did not rerun either computation.
"""

import mpmath as mp
import time

Ns = [4, 8, 12, 16, 24, 32]
Ds = ['0.09', '0.1']
results = {}
for prec in [100, 180]:
    mp.mp.dps = prec
    s = -mp.mpf(1)/10 + 1j/(2*mp.sqrt(15))
    c = -mp.pi*1j/s**2
    rootc = mp.sqrt(c)
    for Dstr in Ds:
        D = mp.mpf(Dstr)
        for N in Ns:
            started = time.monotonic()
            vals = {}
            for r in range(-(N-1), N):
                t = mp.mpf(r)/N
                zp = mp.sqrt(N)*rootc*(D+s*t)
                zm = mp.sqrt(N)*rootc*(D-s*t)
                full = mp.exp(-1j*mp.pi/4-1j*mp.pi*N*t*t)/mp.sqrt(N)
                vals[r] = full*(mp.erf(zp)+mp.erf(zm))/2
            A = mp.matrix([[vals[j+k-(N-1)] for k in range(N)] for j in range(N)])
            determinant = mp.det(A)
            value = mp.log(abs(determinant))/(N*N)
            results[(prec,Dstr,N)] = value
            print(f'dps={prec} D={Dstr} N={N} value={mp.nstr(value,55)} seconds={time.monotonic()-started:.3f}', flush=True)
mp.mp.dps = 180
print('PRECISION_COMPARISON', flush=True)
for Dstr in Ds:
    for N in Ns:
        low = results[(100,Dstr,N)]
        high = results[(180,Dstr,N)]
        diff = abs(low-high)
        print(f'D={Dstr} N={N} abs_diff={mp.nstr(diff,8)} matching_decimal_digits={mp.nstr(-mp.log10(diff),8)}', flush=True)

# Original independently executed quadrature and complete-determinant spot check.
import mpmath as mp
mp.mp.dps=100
s=-mp.mpf(1)/10+1j/(2*mp.sqrt(15))
c=-mp.pi*1j/s**2
for Dstr in ['0.09','0.1']:
    D=mp.mpf(Dstr)
    for r in [0,3]:
        N=4
        t=mp.mpf(r)/N
        closed=mp.exp(-1j*mp.pi/4-1j*mp.pi*N*t*t)/mp.sqrt(N)*(mp.erf(mp.sqrt(N*c)*(D+s*t))+mp.erf(mp.sqrt(N*c)*(D-s*t)))/2
        integral=mp.quad(lambda u: (1j/s)*mp.exp(-mp.pi*1j*N*(1j*u/s)**2+2*mp.pi*r*(1j*u/s)),[-D,0,D])
        print('quadrature',Dstr,r,'relative_error',mp.nstr(abs(closed-integral)/abs(closed),8))
for N in [4,32]:
    full=mp.matrix([[mp.exp(-1j*mp.pi/4-1j*mp.pi*mp.mpf(j+k-(N-1))**2/N)/mp.sqrt(N) for k in range(N)] for j in range(N)])
    print('full_matrix',N,'log_abs_det',mp.nstr(mp.log(abs(mp.det(full))),8))
