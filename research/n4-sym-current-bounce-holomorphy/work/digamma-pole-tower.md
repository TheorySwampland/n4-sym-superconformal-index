# Digamma pole tower and the radial derivative expansion

An exactly summed infinite pole tower can retain the sharp Gevrey-2 remainder of its lightest member. The example below uses the digamma channel function appearing in the first forward-transfer derivative of the type-II four-point dressing. Its positive Euclidean realization on the static black-brane radial operator has coefficients multiplied by \(\zeta(N+2)\), a fixed-sign remainder, and the same leading optimal error as the first pole. Thus an additional Hagedorn degeneracy must not be multiplied into an amplitude whose residues have already summed the intermediate states.

The operator realization is a specified calibration, not a derivation of the thermal IIB response. The crossed channel, the spacetime tensor structure, and arbitrary background multiplicity remain separate. In particular, the existence of this positive channel function does not give positivity of a complete thermal string exchange.

## Channel function

Write the type-II dressing in the dimensionless variables of [the amplitude analysis](string-amplitude-limit.md),

\[
\mathcal V(x,y,-x-y)
=\frac{\Gamma(1-x)\Gamma(1-y)\Gamma(1+x+y)}
{\Gamma(1+x)\Gamma(1+y)\Gamma(1-x-y)}.
\]

Its exact first transfer derivative is

\[
D(x):=\left.\partial_y\log\mathcal V\right|_{y=0}
=\psi(1+x)+\psi(1-x)-2\psi(1).
\tag{1}
\]

Define a one-channel function

\[
A(z)=\frac{\psi(1+z)-\psi(1)}{z},
\qquad A(0)=\zeta(2).
\]

The [digamma partial fraction formula, DLMF 5.7.6](https://dlmf.nist.gov/5.7#E6), gives

\[
\boxed{
A(z)=\sum_{\ell=1}^{\infty}\frac1{\ell(\ell+z)},
\qquad
D(x)=x[A(x)-A(-x)].
}
\tag{2}
\]

The sum converges normally away from its poles at negative integers. It already contains the complete scalar residue of this channel function at each level; there is no additional state-counting factor in (2). It is not an assertion about the magnitude of each individual polarized massive-state coupling.

For \(|z|<1\),

\[
A(z)=\sum_{k=0}^{\infty}(-1)^k\zeta(k+2)z^k,
\quad
D(x)=-2\sum_{k=1}^{\infty}\zeta(2k+1)x^{2k}.
\tag{3}
\]

The convergent Taylor series of the flat amplitude is compatible with a divergent radial derivative expansion after evaluating an unbounded differential operator. These are different expansions.

### The gravity-subtracted forward kernel

The complete forward derivative also gives a pole sum whose mass weight matches the first type-II higher-derivative interaction. Remove the supergravity part before taking the forward limit, and divide out the common four-point kinematic tensor. In dimensionless Mandelstam variables,

\[
\begin{aligned}
\mathcal F(x)
&=\lim_{y\to0}
\frac{\mathcal V(x,y,-x-y)-1}{xy(-x-y)}\\
&=-\frac{D(x)}{x^2}
=2\sum_{\ell\geq1}\frac1{\ell(\ell^2-x^2)}\\
&=\sum_{\ell\geq1}\ell^{-2}
\left[\frac1{\ell-x}+\frac1{\ell+x}\right].
\end{aligned}
\tag{3a}
\]

This is an exact meromorphic identity for the scalar dressing, with normally convergent pole sums off their poles. In particular,

\[
\mathcal F(x)=2\sum_{k\geq0}\zeta(2k+3)x^{2k},
\qquad |x|<1.
\tag{3b}
\]

Restoring \(x=hs\), \(h=\alpha'/4\), the gravity-subtracted amplitude divided by its fixed gravitational normalization and kinematic tensor has the forward coefficient

\[
\boxed{
h^3\mathcal F(hs)
=h^2\sum_{\ell\geq1}\ell^{-2}
\left[\frac1{\ell/h-s}+\frac1{\ell/h+s}\right].}
\tag{3c}
\]

The two crossed channels give \(2\zeta(3)h^3\) at low energy. Crossing removes the intervening odd powers of \(s\). This uses the known full type-II dressing; it does not append a Hagedorn factor to residues that have already summed the intermediate states.

One Euclidean channel admits the positive operator realization

\[
\mathcal U_h
=h^2\sum_{\ell\geq1}\ell^{-2}(\ell/h+P)^{-1}
=h^3\sum_{\ell\geq1}\ell^{-3}(1+hP/\ell)^{-1}.
\tag{3d}
\]

It is a Schur kernel with \(D_\ell^2=\ell\) and the explicitly chosen source \((V_hJ)_\ell=hJ/\ell\). Hence

\[
\|D^{-1}V_hJ\|^2=h^2\zeta(3)\|J\|^2,
\qquad
\mathcal U_h=h^3\zeta(3)1+\text{controlled derivative remainder}.
\tag{3e}
\]

This realizes the scaling and weighted norm of [the massive Schur criterion](massive-schur-interface.md) for a particular scalar pole kernel directly motivated by the exact amplitude. Its full derivative coefficients are \((-1)^k\zeta(k+3)h^{k+3}P^k\), with the same finite-resolvent remainder argument as below.

The interpretation has an essential boundary: factoring out the on-shell kinematic tensor and choosing (3d) does not determine an off-shell current vertex or its contact completion. The physical forward residue includes that tensor evaluated on each pole. Its complete background-field and gauge-constrained factorization cannot be inferred from the stripped positive scalar weights alone. Equation (3c) is exact amplitude data; equation (3d) is an explicit compatible one-channel realization, not an identification of the thermal IIB Schur operator.

## Positive radial realization

Use the Friedrichs operator and Hilbert space of [the massive resolvent calculation](massive-resolvent-scale.md),

\[
P=-x^2\partial_x[(1-x)\partial_x],
\qquad H=L^2((0,1),dx/x^2),
\qquad P\geq0.
\]

Let \(h>0\) be a dimensionless inverse mass-squared parameter, and define

\[
\boxed{
\mathcal T_h=hA(hP)
=\sum_{\ell=1}^{\infty}\frac1\ell
\left(\frac\ell h+P\right)^{-1}
=h\sum_{\ell=1}^{\infty}\ell^{-2}
\left(1+\frac h\ell P\right)^{-1}.
}
\tag{4}
\]

This is an exact bounded positive operator with

\[
0\leq\mathcal T_h\leq h\zeta(2)\,1.
\tag{5}
\]

The tower masses are \(m_\ell^2=\ell/h\). The individual coupling product is \(1/\ell\), and the resolvent supplies one further inverse power of \(\ell\) in the norm bound. Operator-norm convergence of (4) follows directly. This realizes the weighted summability condition in [the analytic-source theorem](analytic-curvature-source.md) without first discarding the mass suppression.

For \(J\in D(P^N)\), the finite resolvent identity gives

\[
\mathcal T_hJ
=\sum_{k=0}^{N-1}(-1)^k\zeta(k+2)h^{k+1}P^kJ
\mathcal R_N(h)J,
\]

\[
\boxed{
\mathcal R_N(h)J
=(-1)^Nh^{N+1}
\sum_{\ell=1}^{\infty}\ell^{-N-2}
\left(1+\frac h\ell P\right)^{-1}P^NJ.
}
\tag{6}
\]

Every interchange here is controlled by the corresponding summable operator norm. In particular,

\[
\|\mathcal R_N(h)J\|
\leq h^{N+1}\zeta(N+2)\|P^NJ\|.
\tag{7}
\]

For the mixed current insertion \(g_n\) on \(\operatorname{Re}n=\sigma\in(1/2,1)\), the previously proved estimate \(\|g_n\|\leq C_\sigma(1+|n|)^{14}\) implies

\[
\left|\int g_n\mathcal R_N(h)J\,\frac{dx}{x^2}\right|
\leq C_\sigma(1+|n|)^{14}h^{N+1}
\zeta(N+2)\mathcal A_\tau(J)\tau^{-2N}(2N)!,
\tag{8}
\]

provided \(\mathcal A_\tau(J)=\|e^{\tau\sqrt P}J\|<\infty\). This gives a whole-line polynomial bound and hence the logarithmic-frequency estimate needed by the existing physical-strip transfer theorem. The actual string tower need not have the weights or common source in (4).

## Sharp diagonal remainder

Take \(f(x)=x^2\) and put

\[
\mathcal Q(h)=\langle f,\mathcal T_hf\rangle,
\qquad a_N=\langle f,P^Nf\rangle.
\]

The exact positive spectral measure \(d\mu(s)\), with \(t=s^2+1/4\), was computed in the massive resolvent note. It gives

\[
a_N\sim\frac{8\pi^2\Gamma(2N+6)}{(2\pi)^{2N+6}}.
\]

Consequently

\[
\mathcal Q(h)\sim
\sum_{k\geq0}(-1)^k\zeta(k+2)a_kh^{k+1}
\tag{9}
\]

is genuinely Gevrey-2. The zeta factor tends to one and does not change the large-order rate.

There is a stronger statement about the exact truncation error. Denote the positive magnitude of the \(\ell\)-th remainder in (6) by

\[
r_{N,\ell}
=h^{N+1}\ell^{-N-2}
\int_0^\infty\frac{t^N}{1+ht/\ell}\,d\mu(s).
\]

All levels have the same sign \((-1)^N\). Since

\[
\frac{1+ht}{1+ht/\ell}\leq\ell,
\]

one obtains the exact comparison

\[
\boxed{
1\leq\frac{\sum_{\ell\geq1}r_{N,\ell}}{r_{N,1}}
\leq\zeta(N+1),\qquad N\geq1.
}
\tag{10}
\]

In particular, the higher-level relative error is \(O(2^{-N})\). The first level is precisely \(Q(m)=\langle f,(m^2+P)^{-1}f\rangle\) with \(m=h^{-1/2}\). Its known optimal-truncation formula therefore implies, for any integer sequence \(N=\pi h^{-1/2}+O(1)\),

\[
\boxed{
\mathcal Q(h)-\sum_{k=0}^{N-1}(-1)^k\zeta(k+2)a_kh^{k+1}
=(-1)^N4\pi^2h^{-7/4}
e^{-2\pi/\sqrt h}[1+o(1)].
}
\tag{11}
\]

The entire infinite tower thus has the same leading fixed-sign optimal remainder as its lightest pole. This is not merely a bound obtained by summing the separate optimal errors, which would use a different truncation order at each level. Equation (10) controls the common truncation of the summed function directly.

### Mixed current extension

The [subsequent current asymptotic](massive-current-asymptotic.md) makes the same conclusion available for an actual Maxwell insertion in this model. At the first Matsubara frequency its mixed spectral weight is

\[
w_1(s)=8\pi c_1s^2e^{-2\pi s}[1+O(s^{-1})],
\qquad c_1=0.118513900580079012\ldots>0.
\]

For \(\mathcal Q_1(h)=\langle g_1,\mathcal T_hf\rangle\), the coefficients are \(\zeta(k+2)\beta_{k,1}\). The weight is positive beyond some fixed \(s_0\), so (10) applies to that tail. The possible signed compact part of the tower remainder is bounded by

\[
h^{N+1}\zeta(N+2)t_0^N
\int_0^{s_0}|w_1(s)|\,ds,
\qquad t_0=s_0^2+1/4,
\]

which is negligible at \(N=\pi/\sqrt h+O(1)\) compared with the saddle contribution. Therefore the summed mixed-current remainder is

\[
\boxed{
\mathcal Q_1(h)-\sum_{k=0}^{N-1}(-1)^k
\zeta(k+2)\beta_{k,1}h^{k+1}
=(-1)^N4\pi c_1h^{-1/4}
e^{-2\pi/\sqrt h}[1+o(1)].
}
\tag{11a}
\]

Neither the current contraction nor this entire positive-weighted tower cancels the leading remainder. Its identification with a surviving IIB contribution still requires the physical completion stated below.

## Borel representation

The exact sum also has an unambiguous positive-axis reconstruction. Write \(m=h^{-1/2}\), and use the scalar Borel function

\[
B(v)=\int_0^\infty\frac{\sin(\sqrt t\,v)}{\sqrt t}\,d\mu(s),
\quad
Q(m)=\int_0^\infty e^{-mv}B(v)\,dv.
\]

Then (4) gives

\[
\mathcal Q(m^{-2})
=\sum_{\ell\geq1}\ell^{-1}Q(m\sqrt\ell)
=\int_0^\infty e^{-mv}B_{\rm tower}(v)\,dv,
\]

\[
\boxed{
B_{\rm tower}(v)=
\sum_{\ell\geq1}\ell^{-3/2}B(v/\sqrt\ell).
}
\tag{12}
\]

For real \(v\), \(B\) is bounded, so the sum and Laplace integral are absolutely controlled. On compact subsets of \(|\operatorname{Im}v|<2\pi\), the sum is normally convergent. The \(\ell\geq2\) part extends to the larger strip \(|\operatorname{Im}v|<2\pi\sqrt2\). Therefore the first-level Borel singularity at \(v=\pm2\pi i\) cannot be canceled by the rest of this tower. This gives a second explanation of the sharp scale in (11).

## Physical limitation

The exact flat-space relation (2) contains both channels. Replacing \(x\) by \(hP\) in \(A(-x)\) places poles on the positive continuous spectrum of \(P\), so the positive functional calculus used in (4) does not define that crossed term. In a genuine background-field computation the relevant differential operators, kinematic contractions, and boundary conditions must be derived before either substitution is permitted. A choice of principal value would be extra data, not a consequence of the Euclidean model.

Likewise, (2) is fixed-multiplicity vacuum data. The all-multiplicity on-shell dispersion program has useful convergent four-point pole representations, but does not by itself identify an off-shell thermal source; see [Bhat–Saha–Sinha, Section 5 and Section 6](https://arxiv.org/html/2506.03862v3). The present result shows how a complete, already weighted tower can be controlled once its operator realization is known. It does not determine that realization for IIB on the black brane or settle the bounce proposition.
