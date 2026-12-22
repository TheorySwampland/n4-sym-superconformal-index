# Scalar-uniform pressure of the discarded cohomology quotient

Date: 2026-10-28. Eighth analytic batch. Status: complete ordinary-dimension bound for an actual discarded quotient, awaiting independent review. No new full-index entropy upper bound is claimed. This estimate is used to transfer a signed divisor-channel amplitude into the fixed collision/normal kernel uniformly along the inherited scalar-dressed plateau.

The scalar Cauchy cost can be removed from the small-Levi and normal-jet quotient bounds by separating the undifferentiated scalar before estimating dimensions. The remaining alphabet has strictly positive transverse degree. The bound retains all scalar harmonic degrees; no quadratic cutoff on their degree is assumed.

## Scalar separation

Write \(x=x_1\), \(u=x_2\), \(v=x_3\), \(p=y\), and \(q=xuv/p\). Use radii

\[
|x|=r<1,\qquad |u|=|v|=|p|=t<1,
\qquad |q|=rt,
\]

and transverse degree

\[
D=a_2+a_3+a_4.
\tag{1}
\]

Separate \(X=\phi^1(0)\) from every complete cochain alphabet. All remaining coefficient generators have positive \(D\). At \(x=1\), their ordinary one-color counting series is

\[
\boxed{
b_{\mathrm{tr}}(t)
=\frac{2(1+t)^2}{(1-t)^2}-2
=\frac{8t}{(1-t)^2}.}
\tag{2}
\]

The two removed terms are the absent constant ghost and the separated scalar \(X\). Every intrinsic scalar power of a remaining generator is nonnegative. Thus replacing \(r\) by one in this remaining alphabet only increases an ordinary dimension bound.

For a reductive block Levi \(\mathfrak l\), Kostant separation on its semisimple factors gives

\[
\mathbb C[\mathfrak l]
\cong\mathbb C[\mathfrak l]^L\otimes\mathcal H_{\mathfrak l}.
\tag{3}
\]

For any finite-dimensional coefficient representation \(R\), the total multiplicity satisfies

\[
\dim(\mathcal H_{\mathfrak l}\otimes R)^L
\le\dim R.
\tag{4}
\]

Indeed, on the semisimple part the harmonic multiplicity of an irreducible is its zero-weight multiplicity, and the central invariant condition only reduces the result. All harmonic scalar degrees are nonnegative. Consequently their weighted sum at \(0<r<1\) is at most the total in (4).

These are the Kostant separation and multiplicity inputs already recorded in [scalar-module.md at the input-pinned commit](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/fa83ee2114784bf15feb4deebdc192b9a7d71d37/research/n4-sym-index-dressed-entropy/work/scalar-module.md). The present application uses only the total harmonic multiplicity, not that note's degree bound. The latter can be cubic in the macroscopic regime and is not shortened here.

Every block Levi in \(\mathfrak{sl}_N\) has rank \(N-1\). Its scalar invariant Hilbert factor is therefore bounded by

\[
\operatorname{Hilb}\mathbb C[\mathfrak l]^L(r)
\le(1-r)^{-(N-1)}.
\tag{5}
\]

Apply (3)–(5) separately in each finite transverse degree and, when present, each finite normal order. This retains exact block invariants before forgetting parity or other representation structure for the upper bound.

## Small-Levi image

Define

\[
F_{\mathrm{tr}}(t)
=8\sum_{m\ge1}\frac{t^m}{m(1-t^m)^2},
\qquad
F_{\mathrm{tr}}(e^{-\beta})\le\frac{8\zeta(3)}{\beta^2}.
\tag{6}
\]

The inequality follows from
\(e^{-s}/(1-e^{-s})^2=1/[4\sinh^2(s/2)]\le s^{-2}\).

Let \(V_{N,\le M}\) be the actual common restriction image from the complete small-collision theorem. For a target Levi of dimension \(m_\lambda\), (2)–(5), followed by the ordinary Fock bound, give

\[
\sum_a\dim(H_\lambda)_a r^{a_1}t^{D(a)}
\le(1-r)^{-(N-1)}e^{m_\lambda F_{\mathrm{tr}}(t)}.
\]

Since \(m_\lambda\le NM-1\) and there are at most \(2^{N-1}\) partition types,

\[
\boxed{
\sum_a\dim(V_{N,\le M})_a r^{a_1}t^{D(a)}
\le2^{N-1}(1-r)^{-(N-1)}
e^{(NM-1)F_{\mathrm{tr}}(t)}.}
\tag{7}
\]

This is an upper bound for the ordinary dimension of a proved quotient of the original cohomology. It does not estimate an arbitrary original index coefficient by an unsigned gauge saddle.

## Complete normal-jet quotient

For a block partition \(\pi\), let \(m_\pi=\dim\mathfrak l_\pi\),
\(d_\pi=N^2-1-m_\pi\), and retain at most \(R\) off-block coefficient factors. The source quotient embeds in the \(L_\pi\)-invariant part of this complete normal-jet target, as established in [torsion-sector-bound.md](torsion-sector-bound.md).

Separate the internal undifferentiated scalar \(X\), and mark every off-block factor by \(z\in(0,1)\). The off-block part includes \(d_\pi\) additional undifferentiated scalar entries of transverse degree zero. They must be retained. After (3)–(5), their contribution is \((1-z)^{-d_\pi}\). The remaining marked alphabet is (2). Thus

\[
\begin{aligned}
\log Z_{\pi}(r,t,z)
\le{}&(N-1)\log\frac1{1-r}
+m_\pi F_{\mathrm{tr}}(t)\\
&+d_\pi\sum_{m\ge1}\frac{z^m b_{\mathrm{tr}}(t^m)}m
-d_\pi\log(1-z).
\end{aligned}
\tag{8}
\]

The part with positive \(D\) is bounded by \(z d_\pi F_{\mathrm{tr}}(t)\), since \(z^m\le z\). The normal cutoff costs \(z^{-R}\). If

\[
\delta_N=\max_{\pi\in\mathcal P_N}\frac{m_\pi}{N^2},
\qquad \rho_N=R/N^2,
\]

then the actual common quotient \(Q_N=C_N/F_N\) obeys

\[
\boxed{
\sum_a\dim(Q_N)_a r^{a_1}t^{D(a)}
\le2^{N-1}(1-r)^{-(N-1)}
\exp\left\{N^2\left[
(\delta_N+z)F_{\mathrm{tr}}(t)
-\log(1-z)+\rho_N\log(1/z)\right]\right\}.}
\tag{9}
\]

All derivative modes and every allowed normal order remain in (9). In particular the zero-transverse off-block scalars have not been dropped.

## Original coefficient and Gaussian cap

Take \(r_N\to1\) with

\[
\log\frac1{1-r_N}=o(N).
\tag{10}
\]

Both \(r_N=e^{-1/\log(N+e)}\) and the earlier \(e^{-\tau/N^2}\) satisfy (10). The prefactors in (7) and (9) then have subquadratic logarithm. With \(t=e^{-\beta}\), the complete discarded cohomology quotient of the fixed collision/normal kernel has local rate cap

\[
\boxed{
E(\alpha)\le\beta D(\alpha)
+\max\left\{
\gamma F_{\mathrm{tr}}(e^{-\beta}),
(\delta+z)F_{\mathrm{tr}}(e^{-\beta})
-\log(1-z)+\rho\log(1/z)
\right\},}
\tag{11}
\]

where \(M_N/N\le\gamma+o(1)\), \(\delta_N\le\delta+o(1)\), and \(\rho_N\le\rho+o(1)\). This cap is independent of \(\alpha_1\). The exact intersection estimate for the two discarded quotients is the one already proved in [macroscopic-collision-geometry.md](macroscopic-collision-geometry.md).

The complete Gaussian cap adds only
\(3\beta^2/(4\kappa)\). Indeed the Cauchy-weight vector is
\((-\log r_N,\beta,\beta,\beta)\), whose limiting squared norm is \(3\beta^2\). Equations (7) and (9) control the full weighted charge tail before completing the square.

## Uniform gap along the inherited dressed plateau

For the explicit sufficiently-large fixed \(s\) family, put

\[
B=\frac{s^3-s}{2},\qquad a_0=\frac{s^3}{2},\qquad
S_s=\frac\pi2(s-1)\sqrt{(s+1)(3s-1)},
\qquad \alpha_a=(a_0+a,B,B,0),\quad a\ge0.
\tag{12}
\]

Use the same fixed kernel as in the seventh batch:

\[
\gamma=1/14,\qquad\delta=1/24,
\qquad\rho=1/10,\qquad z=1/400,
\qquad\beta=1/s.
\tag{13}
\]

Since \(D(\alpha_a)=s^3-s\), \(\zeta(3)<5/4\),
\(\log400<6\), and \(-\log(1-1/400)<1/399\), (11) gives

\[
\begin{aligned}
E_{\rm coll}(\alpha_a)&<\frac{12}{7}s^2-1,\\
E_{\rm norm}(\alpha_a)&<\frac{173}{120}s^2-1
+\frac1{399}+\frac35.
\end{aligned}
\tag{14}
\]

On the other hand,

\[
\frac{S_s}{s^2}\longrightarrow\frac{\pi\sqrt3}{2}>\frac52.
\tag{15}
\]

Therefore, for every sufficiently large fixed \(s\), these are strict subentropy caps uniformly in every fixed scalar displacement \(a\ge0\). No scalar-radius contour asymptotic was added: the bound uses positive original scalar powers, harmonic multiplicity, and the legal Cauchy radius (10).

This extends the transfer of the inherited full signed amplitude to the fixed collision/normal quotient along the whole known scalar-dressed plateau. It does not extend the region where that original amplitude has been proved. Its purpose is to keep the quotient error smaller than \(S_s\) while evaluating the actual derived-divisor channels in [scalar-divisor-spectral-bound.md](scalar-divisor-spectral-bound.md).
