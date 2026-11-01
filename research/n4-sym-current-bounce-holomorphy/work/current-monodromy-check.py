"""Evaluate the first-order spectral formula and its limiting checks."""

import mpmath as mp


mp.mp.dps = 90

for value in ("0.01", "0.05", "5", "10", "20", "40"):
    w = mp.mpf(value)
    alpha = (1 - mp.j) * w / 2
    beta = -(1 + mp.j) * w / 2
    c = 1 - mp.j * w
    normalization = mp.gamma(1 + alpha) * mp.gamma(1 + beta) / mp.gamma(c)
    f0 = mp.hyp2f1(alpha, beta, c, -1)
    f1 = mp.hyp2f1(alpha + 1, beta + 1, c + 1, -1)
    a = normalization * mp.exp(mp.pi * w / 2) * f0
    b = normalization * mp.exp(mp.pi * w / 2) * (
        mp.j * w * f0 - w**2 * f1 / c
    )
    ch = mp.cosh(mp.pi * w)
    sh = mp.sinh(mp.pi * w)
    co = mp.cos(mp.pi * w)
    i0 = mp.pi * w**2 * sh / (ch - co)
    k11 = -mp.mpf(195) * w**4 / 4
    k12 = mp.mpf(1000) * w**2 / 3
    k21 = -125 * w**2
    p = k21 * a**2 - 2 * k11 * a * b - k12 * b**2
    q = k12 * abs(b)**2 - k21 * abs(a)**2 + 2 * k11 * mp.re(a * mp.conj(b))
    i1 = mp.pi * mp.exp(-mp.pi * w) / sh * (
        (ch * co - 1) * q / (ch - co) - mp.re(p)
    )
    leading = -65 * mp.pi**2 * mp.sqrt(3) * w**6 * mp.exp(-mp.pi * w) * co
    flux = mp.exp(-mp.pi * w) * mp.im(mp.conj(a) * b)
    print(
        f"w={value:>5}  "
        f"I1={mp.nstr(i1, 16):>23}  "
        f"I1/leading={mp.nstr(i1 / leading, 14):>17}  "
        f"I1/(125w)={mp.nstr(i1 / (125 * w), 14):>18}  "
        f"flux relative error={mp.nstr(abs(flux / i0 - 1), 3)}"
    )
