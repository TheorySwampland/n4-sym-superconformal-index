# Cylindric fermion criterion

Date: 2026-10-28. Status: a new exact obstruction with an analytic uniform constant; no full signed pressure or canonical remainder is evaluated. This note belongs to the fresh cylindric-process route and does not independently audit an earlier proof.

## Result

The complete physical power-sum transfer, compressed to any rank \(N\ge2\), cannot be one ordinary charge-preserving fermionic Gaussian transfer, including a product with ordinary finite-row walls. The obstruction already occurs in degree two and remains bounded away from zero throughout
\[
x=ir,\qquad u=v=it,\qquad
p=te^{-i\pi/4},\qquad q=rte^{-i\pi/4},\qquad
\frac12\le r\le1,\quad \frac29\le t\le\frac14.
\]
In particular it persists for every integer \(N\ge2\) on \(r=r_N=e^{-1/\log(N+e)}\). It also persists at the limiting quarter-root value. This statement concerns the actual complete source operator; it does not exclude an identity only between scalar traces, a representation with a non-Gaussian auxiliary average, or a coefficient extraction from a family of Gaussian transfers.

The quantitative Plücker defect, in the normalization where the vacuum eigenvalue is one, is
\[
\left|\frac{f_1^4-f_2^2}{4}\right|>\frac{77}{5000}.
\tag{1}
\]
Thus approaching the root does not make this source a small deformation of an ordinary Gaussian transfer in this elementary algebraic sense. A fixed-degree obstruction alone gives no lower bound on an \(N^2\)-scale trace error.

## Exact trace interface

Use the Hall inner product on symmetric functions, with Schur functions orthonormal and
\[
\langle p_\mu,p_\nu\rangle=z_\mu\delta_{\mu\nu}.
\]
Define the complete transfer and the finite-row projection by
\[
T_f p_\mu=f_\mu p_\mu,\qquad
f_\mu=\prod_jf_{\mu_j},\qquad
P_Ns_\lambda=\mathbf1_{\ell(\lambda)\le N}s_\lambda.
\]
The exact physical mode is
\[
f_m=1-\frac{(1-x^m)(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)}
=x^m+(1-x^m)h_m,
\quad
h_m=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)},
\tag{2}
\]
with \(pq=xuv\). The original center-invariant integral obeys
\[
\mathcal I_N
=S_f\operatorname{Tr}_{P_N\Lambda}(P_NT_fP_N),
\qquad S_f=\exp\left[-\sum_{m\ge1}\frac{f_m}{m}\right].
\tag{3}
\]
This is a Hall-Schur section, not a replacement for the finite Macdonald section used by the Baxter route.

To prove (3), expand the exponential in power sums and then use the ordinary character expansion
\[
p_\mu=\sum_{\lambda\vdash|\mu|}\chi^\lambda(\mu)s_\lambda.
\]
Haar orthogonality on \(U(N)\) gives
\[
\int_{U(N)}|p_\mu\(U\)|^2\,dU
=\sum_{\ell(\lambda)\le N}\chi^\lambda(\mu)^2,
\]
which is precisely the Schur diagonal trace of \(T_f\). The integrand is invariant under multiplication of \(U\) by a scalar phase, so the \(SU(N)\) and \(U(N)\) integrals coincide before the displayed scalar subtraction. At every strict physical point, the expanded sum is absolutely convergent, since its absolute majorant is at most
\[
\exp\left[N^2\sum_{m\ge1}\frac{|f_m|}{m}\right]<\infty.
\]
Equation (3) therefore retains all modes, the original compact gauge contour, the finite-row condition, and the \(SU(N)\) scalar factor. It is not a stable unrestricted trace formula.

## Degree-two criterion

An ordinary charge-preserving fermionic Gaussian is the second quantization of a one-particle linear map, or a well-defined limit of such maps. It maps each decomposable wedge to a decomposable wedge. This is the elementary linear-algebra content behind the group-like and Wick identities reviewed by [Alexandrov and Zabrodin](https://arxiv.org/abs/1212.6049).

In the \(N\)-particle wedge realization of the finite-row sector,
\[
s_\lambda\longleftrightarrow
e_{\lambda_1+N-1}\wedge e_{\lambda_2+N-2}\wedge\cdots\wedge e_{\lambda_N}.
\]
For \(N\ge2\), suppressing the common tail gives
\[
s_{(2)}\longleftrightarrow e_{N+1}\wedge e_{N-2},
\qquad
s_{(1,1)}\longleftrightarrow e_N\wedge e_{N-1}.
\]
The two displayed pairs have no orbital in common. Therefore
\[
a s_{(2)}+b s_{(1,1)}
\]
is a nonzero decomposable wedge only if \(ab=0\): its residual two-form squares to a nonzero multiple of \(ab\,e_{N+1}\wedge e_N\wedge e_{N-1}\wedge e_{N-2}\).

On the other hand, the exact source acts by
\[
P_NT_fP_Ns_{(2)}
=\frac{f_1^2+f_2}{2}s_{(2)}
+\frac{f_1^2-f_2}{2}s_{(1,1)}.
\tag{4}
\]
Consequently a necessary condition for this operator to be an ordinary Gaussian is
\[
f_2=f_1^2\quad\hbox{or}\quad f_2=-f_1^2.
\tag{5}
\]
No assertion that (5) is sufficient is needed.

A finite-row wall does not repair this failure. In the semi-infinite wedge, \(P_N\) requires every orbital below the \(N\)-th vacuum orbital to remain occupied. Projecting a decomposable wedge onto occupancy of one orbital preserves decomposability: it is exterior multiplication by that orbital after contraction by its dual. Repeating the operation proves the claim for a finite cutoff; a convergent frozen-tail limit still satisfies the polynomial Plücker relations. Thus \(P_NGP_N\), and finite products of ordinary Gaussian maps and such walls, preserve decomposability whenever they are defined. Equation (4) with both coefficients nonzero excludes these realizations as well.

## Uniform physical defect

Put \(a=e^{-i\pi/4}\). At the stated physical parameters,
\[
f_1=1-\frac{(1-ir)(1-it)^2}{(1-at)(1-art)},
\qquad
f_2=1-\frac{(1+r^2)(1+t^2)^2}{(1+it^2)(1+ir^2t^2)}.
\tag{6}
\]
For the first fraction define real quantities
\[
d=1-\frac{(1+r)t}{\sqrt2},\qquad
e=\frac{(1+r)t}{\sqrt2}-rt^2,
\]
\[
A=1-t^2-2rt,\qquad
B=r(1-t^2)+2t,\qquad D=d^2+e^2.
\]
Then
\[
\Re f_1=\frac{(d-A)d+e^2+Be}{D},\qquad
\Im f_1=\frac{Ae+Bd}{D}.
\tag{7}
\]
Throughout the entire rectangle \(r\in[1/2,1]\), \(t\in[2/9,1/4]\), elementary rational bounds give
\[
d>\frac58,\qquad e>\frac15,\qquad
A\ge\frac7{16},\qquad B>\frac9{10},\qquad
d-A>0,\qquad D<\frac34.
\tag{8}
\]
For clarity, \(D=|1-at|^2|1-art|^2\); the first factor decreases on the stated \(t\)-interval and is already below \(3/4\) at \(t=2/9\), while the second factor is below one. Also
\[
e=t\left[\frac1{\sqrt2}+r\left(\frac1{\sqrt2}-t\right)\right]
\ge\frac29\left(\frac3{2\sqrt2}-\frac18\right)>\frac15,
\]
and
\[
d-A=t\left[t+2r-\frac{1+r}{\sqrt2}\right]
\ge t\left[\frac29+1-\frac3{2\sqrt2}\right]>0.
\]
Equations (7)–(8) imply
\[
\Re f_1>\frac{22}{75},\qquad \Im f_1>\frac34,
\qquad \Im(f_1^2)>\frac{11}{25}.
\tag{9}
\]
The second mode has
\[
0<\Im f_2
=\frac{t^2(1+r^2)^2(1+t^2)^2}{(1+t^4)(1+r^4t^4)}
\le\frac{289}{1024}<\frac3{10}.
\tag{10}
\]
Therefore
\[
\Im(f_1^2-f_2)>\frac7{50},\qquad
\Im(f_1^2+f_2)>\frac{11}{25}.
\tag{11}
\]
Multiplying the corresponding modulus lower bounds proves (1). These are uniform analytic inequalities, not evidence from a numerical scan. Since \(r_N>1/2\) for \(N\ge2\), they apply through all integer ranks.

## Scalar subtraction

The \(SU(N)\) factor does not remove the obstruction. Its exact separated form is
\[
S_f=(1-x)\exp\left[-\sum_{m\ge1}\frac{(1-x^m)h_m}{m}\right].
\tag{12}
\]
For the physical rectangle,
\[
|h_m|
\le\frac{4t^m+2t^{2m}}{(1-t^m)^2}
\le8t^m.
\]
Consequently the exponential in (12) and its inverse are bounded by \((4/3)^{16}\), uniformly up to \(r=1\). In particular \(S_f\ne0\), and it is of zero quadratic rank rate. Scalar multiplication preserves whether a vector is decomposable; the vacuum-normalized defect (1) is unchanged.

## Consequence for the cylindric route

The ordinary periodic Schur construction uses products of vertex operators and a free-fermion thermal transfer. Its determinantal correlations require the additional passage to a grand canonical ensemble, as explained by [Betea and Bouttier](https://arxiv.org/abs/1807.09022); the underlying periodic construction is due to [Borodin](https://arxiv.org/abs/math/0601019). Those facts do not identify the transfer (3) with that model.

The calculation here excludes a direct source-preserving identification of (3) with one such Gaussian transfer, even with ordinary walls. Any successful representation must retain an additional operation that can break decomposability, such as an interacting transfer, a non-Gaussian auxiliary average, a sum over extra boundary states, or an auxiliary canonical coefficient. The signs in that remaining operation cannot be eliminated by applying the ordinary determinantal formula first.

No full signed pressure, positive-pressure lower bound, subquadratic canonical-return estimate, or original coefficient-window theorem follows from this fixed-degree result. Its useful output is a uniform all-rank criterion that prevents a false free-fermion reduction and identifies where a new cancellation argument must enter.
