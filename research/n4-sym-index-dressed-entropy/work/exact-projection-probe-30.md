# Exact projected coefficient probe

Date: 2026-10-23. This is an exploratory exact computation and a new finite-rank rationality deduction. It supplies a practical diagnostic with distinct ordinary-core and dressed gravitational targets; it neither proves nor refutes the prescribed large-rank local-envelope equality. The principal gain is an exact extension to arbitrarily large scalar charge after a finite seed calculation.

## Result

For the balanced projection

\[
J_N(z,t)=\mathcal I_N(z^2,t,t,zt)
=\sum_{L,K\ge0}d_N(L,K)z^Lt^K,
\]

the exact signed coefficients obey

\[
d_N(L,K)=\sum_{\substack{2a_1+a_4=L\\a_2+a_3+a_4=K}}c_N(a).
\tag{1}
\]

For every \(N\ge2\) and integer \(K\ge0\),

\[
\boxed{[t^K]J_N(z,t)=\frac{P_{N,K}(z)}{D_N(z)},\qquad
D_N(z)=\prod_{d=2}^N(1-z^{2d}),}
\tag{2}
\]

where \(P_{N,K}\in\mathbb Z[z]\), and the degree and highest coefficient are exactly

\[
\boxed{\deg P_{N,K}=(2N+1)K,\qquad
[z^{(2N+1)K}]P_{N,K}=K+1.}
\tag{3}
\]

The balanced character calculation through \(L=52,K=6\), simultaneously for \(1\le N\le6\), took 98.05 seconds on one local CPU and peaked at 709,345,280 bytes of reported resident memory. It determines 30 complete rational rows under (3). Extending those rows through \(L=600\) took about 0.014 seconds. This includes a fixed ray well inside the scalar-dressed plateau:

\[
\ell=2a=4,\qquad k=2B=1/9,
\qquad a=2,\ B=1/18.
\]

Its exact geometric dressed target is approximately \(0.170099845287\), while the maximum over **every** ordinary core in the projected fiber is approximately \(0.139912935564\). The strict gap is geometric, rather than a comparison with only one symmetric ordinary saddle. The optimization proof is in [projected-dressed-cap-30.md](projected-dressed-cap-30.md).

## Rationality proof

The projected single-letter function is

\[
f(z,t)=1-\frac{(1-z^2)(1-t)^2}{(1-zt)^2}=z^2+g(z,t),
\]

\[
g(z,t)=\frac{(1-z^2)(1-z)t[2-(1+z)t]}{(1-zt)^2}.
\tag{4}
\]

Thus \([t^k]g\) is a polynomial in \(z\) of degree at most \(k+2\), for every \(k\ge1\). The exact gauge integrand factors into the scalar symmetric algebra and a finite insertion at fixed transverse degree:

\[
\operatorname{PE}[f\chi_{\rm adj}]
=\operatorname{PE}[z^2\chi_{\rm adj}]
\operatorname{PE}[g\chi_{\rm adj}].
\tag{5}
\]

Consider one term contributing to the coefficient of \(t^K\) in the second factor. If its Adams operations have total order \(R\), then \(R\le K\). Its scalar polynomial degree is at most \(K+2R\). Its virtual representation is a linear combination of representations of highest weight \(\lambda\le R\theta\), where \(\theta\) is the highest root of \(\mathfrak{sl}_N\). Indeed an order-\(m\) Adams operation of the adjoint has weights bounded above by \(m\theta\), and tensor products add this bound. This argument applies termwise to the rational character expansion, so no positivity of the virtual representation is required.

The representation-theoretic input is classical: the scalar polynomial algebra is free over its invariant polynomial algebra, and the harmonic multiplicity of highest weight \(\lambda\) is the zero-weight Kostka–Foulkes polynomial. These statements, together with the alternating positive-root partition formula, are presented and proved in [Stembridge’s author notes, §§2–3](https://public.websites.umich.edu/~jrs/papers/kostka.pdf). The freeness result is Kostant’s theorem; the stated partition formula is the Kato identity. The following bounds are deductions for the present index, not claims attributed to those sources.

Put \(u=z^2\). Integrating \(\operatorname{PE}[u\chi_{\rm adj}]\) against an irreducible insertion therefore gives its harmonic multiplicity polynomial divided by

\[
\prod_{d=2}^N(1-u^d).
\]

The harmonic numerator has degree at most \(\operatorname{ht}(\lambda)\). This also follows immediately from the partition formula

\[
K_{\lambda,0}(u)=\sum_{w\in W}(-1)^{\ell(w)}
\mathcal P_u\bigl(w(\lambda+\rho)-\rho\bigr):
\]

each positive-root partition has at most the height of its argument many parts, and the height is maximal at \(w=1\). Since \(\lambda\le R\theta\) and \(\operatorname{ht}(\theta)=N-1\), the harmonic scalar degree is at most \(R(N-1)\) in \(u\), or \(2R(N-1)\) in \(z\). Combining this with the insertion degree gives

\[
\deg_z P_{N,K}\le K+2R+2R(N-1)
=K+2NR\le(2N+1)K.
\tag{6}
\]

The denominator in (2) is common to every insertion. Its constant term is one, and the exact index has integral coefficients, so the resulting finite numerator lies in \(\mathbb Z[z]\).

For sharpness, equality in the last bound requires \(R=K\). Its maximal scalar part is the coefficient of \(t^K\) in

\[
\operatorname{PE}[2tz^3\chi_{\rm adj}],
\]

because the highest term of \([t]g\) is \(2z^3\). The highest weight \(K\theta\) occurs in \(\operatorname{Sym}^K(\mathfrak g\oplus\mathfrak g)\) with multiplicity \(K+1\): its highest-weight space is the degree-\(K\) symmetric power of the two-dimensional highest-root space. Every other dominant highest weight has smaller height. The highest coefficient of \(K_{K\theta,0}(u)\) is one: the identity Weyl term has a unique partition of maximal length into simple roots, and every other Weyl term has smaller height. Therefore the highest term cannot cancel and equals \((K+1)z^{(2N+1)K}\). This proves (3), including \(K=0\).

## Exact seed algorithm

The script [exact-twisted-projection-30.py](exact-twisted-projection-30.py) uses the character expansion of [coefficient.md](coefficient.md):

\[
I_N^U=\sum_\lambda\frac{f_\lambda}{z_\lambda}
\sum_{\substack{\mu\vdash|\lambda|\\\ell(\mu)\le N}}
\chi^\mu(\lambda)^2.
\tag{7}
\]

A memoized beta-set version of Murnaghan–Nakayama computes the symmetric-group characters. Their squared sums are accumulated by row count, providing all requested ranks at once. Truncated bivariate products compute \(f_\lambda\). The cutoff

\[
|\lambda|\le\lfloor L_{\max}/2\rfloor+K_{\max}
\]

is exact for the balanced projection, because every monomial of \(f\) has \(L/2+K\ge1\). Using the common denominator \(M!\), where \(M\) is this cutoff, makes the accumulation entirely integral. Every final coefficient is checked to be divisible by \(M!\). Dividing each U(N) series by the simultaneously calculated U(1) series removes precisely the singlet and produces the specified SU(N) index.

The saved main run is [exact-balanced-projection-30.json](exact-balanced-projection-30.json). Its cutoff was \(M=32\). The character cache was capped at 750,000 entries; the measured peak was below 710 MB. The partition count still grows exponentially in \(\sqrt M\), so this is a practical finite seed method, not a polynomial-time solution of the intensive-charge large-rank problem.

Reproduce the main seed with

```shell
uv run python research/n4-sym-index-dressed-entropy/work/exact-twisted-projection-30.py --balanced --max-l 52 --max-k 6 --max-n 6 --output research/n4-sym-index-dressed-entropy/work/exact-balanced-projection-30.json
```

The independent finite-rank benchmark

\[
[t]J_N(z,t)=
\frac{2(1-z)(1-z^2)(z^2+z^4+\cdots+z^{2N-2})}
{D_N(z)}
\tag{8}
\]

agreed with every computed coefficient for every rank. A direct derivation using Pieri and one adjoint covariant is in the companion geometric note. The code also checks the half-BPS row and stable-range character orthogonality. These checks test the SU(N) subtraction and nontrivial finite-rank dependence; they do not turn the later entropy comparison into an asymptotic theorem.

A supplementary signed projection \(\mathcal I_N(z,t,t,-t)\) and its untwisted counterpart were computed through \(L=16,K=6\) in 1.34 seconds, saved in [exact-twisted-projection-30.json](exact-twisted-projection-30.json). Their Adams phases are \((-1)^m\), as required by the original variables. The untwisted projection collapses to the facet Schur index and has zero intensive coefficient rate; this illustrates why an arbitrary fugacity specialization need not preserve black-hole entropy.

## Scalar extension

Write \(D_N(z)=\sum_jD_{N,j}z^j\). Once all coefficients through \(M=(2N+1)K\) are known, compute

\[
P_{N,K,L}=\sum_{j\le L}D_{N,j}d_N(L-j,K)
\quad(0\le L\le M).
\]

Set \(P_{N,K,L}=0\) for \(L>M\). Then every subsequent scalar coefficient is determined exactly by

\[
d_N(L,K)=P_{N,K,L}-\sum_{0<j\le L}D_{N,j}d_N(L-j,K).
\tag{9}
\]

This is a theorem-based recurrence, not a guessed recurrence inferred from matching data. The extension script [exact-scalar-extension-30.py](exact-scalar-extension-30.py) checks both the sharp leading coefficient and all available seed terms beyond the degree bound. The 25 nonzero-transverse complete rows all have exactly the predicted degree and leading coefficient. Including the five scalar rows gives 30 complete rows. Their complete numerator polynomials and the diagnostic table are saved in [exact-scalar-extension-30.json](exact-scalar-extension-30.json).

```shell
uv run python research/n4-sym-index-dressed-entropy/work/exact-scalar-extension-30.py
```

## Dressed diagnostic

Let \(a=2\) and choose

\[
L_N=4N^2,\qquad K_N=\operatorname{round}(N^2/9),\qquad
B_N=K_N/(2N^2).
\]

The table reports a five-point scalar block

\[
M_N=\max_{|j|\le2}|d_N(L_N+j,K_N)|.
\]

This block is a finite-rank diagnostic. Its fixed lattice width is **not** the fixed-intensive-width window in the question, and its logarithm is not claimed to converge to either target. The gravitational columns use each actual \(B_N\), rather than replacing the rounded charge by its limiting value. Rank two has \(K_2=0\), so it is omitted from this interior comparison.

| \(N\) | \((L_N,K_N)\) | Central signed coefficient | \(M_N\) | \(N^{-2}\log(1+M_N)\) | Dressed cap at \(B_N\) | Ordinary cap at \((2,B_N)\) |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 3 | (36, 1) | 0 | 2 | 0.122068 | 0.170100 | 0.139913 |
| 4 | (64, 2) | -18 | 60 | 0.256930 | 0.190796 | 0.157439 |
| 5 | (100, 3) | 150 | 150 | 0.200691 | 0.183359 | 0.151128 |
| 6 | (144, 4) | -419 | 5950 | 0.241425 | 0.170100 | 0.139913 |

The ordinary and dressed caps are rigorously distinct, with explicit algebraic formulas in the companion note. The table does not yet resolve them: finite-rank signs, rank dependence and scalar polynomial factors remain large.

The deepest sampled point was \(N=6,L=576,K=4\), corresponding to \(a=8\) and the same actual \(B=1/18\). Its five-point maximum is 147,209, with normalized logarithm 0.330545. The dressed cap stays 0.170100, while the ordinary cap decreases to 0.082339. Among the sampled scalar labels \(a=0.7,1,2,4,8\), this has the largest geometric separation: the ordinary cap is about 48.4% of the dressed cap. It is also the most affected by the finite-rank scalar tail, so it is a useful stress test for an extrapolation scheme, not evidence of a violation.

At fixed \(N=6,K=4\), the exact numerator certificate is

\[
\operatorname{ord}_{z=1}P_{6,4}=2,
\quad [P_{6,4}/(z-1)^2]_{z=1}=140,
\]

\[
\operatorname{ord}_{z=-1}P_{6,4}=1,
\quad [P_{6,4}/(z+1)]_{z=-1}=-160.
\]

Since \(\prod_{d=2}^6 2d=23040\), the singular part of the row at \(z=-1\) starts with

\[
-\frac1{144(1+z)^4}.
\]

Every other pole has order at most three. Consequently the exact fixed-rank asymptotic is

\[
\boxed{d_6(L,4)=-\frac{(-1)^L L^3}{864}+O(L^2).}
\tag{10}
\]

This explicitly explains why moving farther along a finite-rank scalar row can raise its normalized logarithm above a constant gravitational plateau. It is not the limit \(K\asymp N^2\), \(L\asymp N^2\) with \(N\to\infty\). In that limit the numerator degree in (3) is \(O(N^3)\), so a fixed intensive scalar charge need not be in the eventual rational tail.

## Consequence and remaining obstacle

Equation (1) preserves the signed index, but introduces cancellation between distinct original index-charge sectors. Its support fiber is compact after scaling and contains only polynomially many lattice points. Therefore a lower bound on a projected coefficient yields a lower bound on the absolute sum of full coefficients over that fiber. By compactness it can identify at least one accumulation charge with a corresponding upper local rate. It does not identify that charge, and does not give a lower local rate through every rank.

A projected coefficient smaller than the dressed cap is therefore not a counterexample to the original claim. Conversely, a genuinely asymptotic projected rate above the global geometric fiber cap, together with control of the support-boundary contribution, would be a strong negative diagnostic. If geometric upper bounds were established uniformly away from the unique maximizing charge, a matching projected lower rate could also localize the dominant full coefficient to the scalar-dressed point. Those asymptotic controls are not supplied by this calculation.

The full dressed comparison is essential here: the exact geometric fiber cap is constant after scalar onset, whereas the maximum over all undressed cores strictly decreases below it. The rational row method makes both alternatives computationally accessible at deeply dressed scalar charges without expanding a character sum to those charges. The remaining barrier is increasing \(K\) and rank together, while controlling the extra cancellations introduced by projection.
