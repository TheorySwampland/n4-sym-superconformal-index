# A compact complex-gap winding diagnostic

Date: 2026-10-20. The analytic-pole method in [the preceding continuation record](complex-gap-pole-continuation.md) distinguishes a fifth-collision sample from the small endpoint function near the third collision. A separate compact-contour calculation gives stable zero winding for both the Fredholm denominator and the soft-endpoint numerator on

$$
\mathcal R=\{a:0.2\le\operatorname{Re}a\le1.2,\quad
3.2\le\operatorname{Im}a\le5.8\}.
\tag{1}
$$

This is numerical evidence against a regular soft root or a Fredholm pole inside this particular rectangle. It is not a certified zero-count theorem for either the infinite operator or its finite sections: the contour is sampled, and no rigorous inter-sample or operator-tail enclosure is supplied. No new regular soft root is accepted.

## Numerator and denominator

The mass-normalized even-mode system retains the original full kernel. Write its finite high-mode matrix and source as

$$
A=A_{\mathrm{high,high}},\qquad b=A_{\mathrm{high},0},
\qquad v=(3,5,7,\ldots)^{\mathsf T}.
$$

The normalization fixes \(d_0=1\), so

$$
d_{\rm high}=-A^{-1}b,
\qquad \mathcal S=1-v^{\mathsf T}A^{-1}b.
$$

Consequently the bordered analytic determinant

$$
D_{\mathcal S}(a)=
\det\begin{pmatrix}1&v^{\mathsf T}\\b&A\end{pmatrix}
$$

satisfies

$$
\boxed{D_{\mathcal S}(a)=D_F(a)\mathcal S(a),
\qquad D_F(a)=\det A(a).}
\tag{2}
$$

For \(\operatorname{Re}a>0\), the exact matrix integrals have no matter pole on the integration square. Thus both finite-section determinants are holomorphic there, although the normalized solution and \(\mathcal S\) can have Fredholm poles. On a boundary avoiding such poles, their determinant phases can be computed from (2). Taking the numerator and denominator windings separately matters: a zero winding of \(\mathcal S\) alone could hide a zero–pole pair.

The numerical calculation uses stable logarithmic determinants, keeps the denominator phase, and obtains the numerator phase from (2). Each contour is traversed counterclockwise. It adaptively bisects a segment if any displayed endpoint phase increment exceeds one radian, or if the endpoint magnitudes of \(\mathcal S\) differ by more than a factor of four. This refinement rule is a sampling heuristic, not an analytic variation bound.

## Compact refinement

The [192-mode record](complex_gap_pole_contour_192.json) uses 32 boundary points. The [384-mode record](complex_gap_pole_contour_384.json) doubles both the number of modes and the number of boundary points. All three sampled winding numbers stay at zero to floating-point precision.

| Quantity | 192 modes, 32 points | 384 modes, 64 points |
| --- | ---: | ---: |
| Numerator winding | \(0\) | \(0\) |
| Denominator winding | \(0\) | \(0\) |
| Endpoint-function winding | \(0\) | \(0\) |
| Largest phase step among the three functions | \(0.769\) | \(0.479\) |
| Minimum sampled \(|\mathcal S|\) | \(0.08483191318\) | \(0.08483191323\) |
| Maximum weighted last-ten coefficient sum divided by \(|\mathcal S|\) | \(3.06\times10^{-3}\) | \(5.08\times10^{-6}\) |
| Minimum sampled singular value of \(A\) | \(0.00677034923\) | \(0.00677034912\) |

At common sample points, the maximum relative change in \(\mathcal S\) is \(1.73\times10^{-4}\). The largest refined matrix asymmetry is \(2.02\times10^{-15}\). The worst tail and largest condition number occur at \(a=0.2+5.8i\), where the condition number is about \(3074\). That comparatively sensitive point remains on the boundary and has a large, nonzero endpoint function; it is not accepted as a root or pole.

If exact contour windings with these values were established for the holomorphic finite determinants, the argument principle would exclude their zeros inside \(\mathcal R\). Here the agreement under simultaneous contour and mode refinement supports that interpretation numerically. It does not supply the missing rigorous inter-sample or infinite-section control. The rectangle also excludes the boundary collision \(3i\), the imaginary axis, and all regions above \(\operatorname{Im}a=5.8\).

## Fifth-collision sample

The odd collision \(a=5i\) does not show the same small endpoint values as \(3i\) on the tested approach scales:

| Gap | Modes | Endpoint function | Weighted last-ten coefficient sum |
| --- | ---: | --- | ---: |
| \(0.4+5i\) | 256 | \(-5.01272123-7.13114853i\) | \(1.79\times10^{-8}\) |
| \(0.2+5i\) | 256 | \(-1.40171824-10.10453052i\) | \(4.31\times10^{-4}\) |
| \(0.2+5i\) | 512 | \(-1.40170171-10.10451655i\) | \(1.10\times10^{-8}\) |
| \(0.1+5i\) | 512 | \(1.88428216-11.75306859i\) | \(3.16\times10^{-4}\) |

The last row is sufficient to identify a large nonzero value at this resolution, but its last displayed digits are not converged. No extrapolation to \(a=5i\) is justified from these samples. In particular, this does not prove divergence, nonvanishing on every smaller approach scale, or a theorem about all higher odd collisions.

The [256-mode sample](complex_gap_pole_fifth_256.json) also includes \(0.2+4.8i\) and \(0.2+5.2i\), both with large nonzero endpoint values. The [512-mode sample](complex_gap_pole_fifth_512.json) supplies the refinement at \(0.2+5i\) and the closer point \(0.1+5i\). At the resolved central point, the smallest singular value is about \(0.0655019\), the condition number is \(215.17\), and

$$
B(0.2+5i)\simeq-0.18766803132717-0.29849199904133i.
$$

Thus the exceptional condition \(\cosh\pi a=-1\) in [the Wronskian equation](complex-gap-wronskian-equation.md) does not by itself select the observed third-collision degeneration at each odd imaginary translate. It remains a necessary exceptional location in that algebraic argument, not a sufficient global matching condition.

## Reproduction and scope

The contour driver is [complex_gap_pole_contour.py](complex_gap_pole_contour.py). From the repository root, the refined run is

```sh
OPENBLAS_NUM_THREADS=2 OMP_NUM_THREADS=2 uv run --with numpy --with scipy research/n4-sym-index-dressed-entropy/work/complex_gap_pole_contour.py --modes 384 --horizontal 8 --vertical 24 --output research/n4-sym-index-dressed-entropy/work/complex_gap_pole_contour_384.json
```

Its default rectangle is (1). The initial run uses `--modes 192 --horizontal 4 --vertical 12`. The fifth-collision refinement is

```sh
OPENBLAS_NUM_THREADS=2 OMP_NUM_THREADS=2 uv run --with numpy --with scipy research/n4-sym-index-dressed-entropy/work/complex_gap_pole_quadrature.py --modes 512 --gap 0.2+5j,0.1+5j --output research/n4-sym-index-dressed-entropy/work/complex_gap_pole_fifth_512.json
```

For possible comparison with the global soft connection, each contour point also records the constant moment invariant and coupling. They are obtained without another contour integration from

$$
\mu_2=\frac{Ma^2}{4}(1+d_2),\qquad
\mathcal C=256\pi^2B^2-M\mu_2+4M^2,
\qquad g^2=\frac{M^2}{\pi^2\mathcal C},
\quad M=-\frac{16}{\pi}.
$$

These generic regular points do not satisfy the soft-endpoint constraint; their coupling values are diagnostic data, not solutions of the soft monodromy problem. All conclusions concern the full reduced straight-gap equation with its right-half-plane prescription. No original finite-fugacity contour participation or signed-coefficient conclusion follows.
