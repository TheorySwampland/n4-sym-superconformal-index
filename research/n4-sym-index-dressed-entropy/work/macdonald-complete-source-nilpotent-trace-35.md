# Complete source trace and its resonant nilpotent part

Date: 2026-10-23. Batch 35. The full physical source has an exact power-sum diagonal trace representation. The universal insertion theorem makes its highest antipodal coefficient a trace against a well-defined operator on every finite homogeneous degree. At even rank, that operator is nilpotent outside the finite degree band seen by the one-flavor trace; it need not vanish there. An exact rank-two calculation exhibits the nonzero nilpotent part, shows that the physical source couples to it, and resums the complete source into four-factor products.

The rank-two answer has a genuine transverse pole at \(q=p^2\). Thus even its complete source cannot be treated as entire in the transverse variables. No rank-independent source neighborhood or large-rank pressure bound is proved here. In particular, the finite partition set in the known Macdonald-face highest coefficient does not truncate the operator needed away from that face.

The [entry](../ENTRY.md) was fully reread. Inputs are the authoritative batch-34 [aggregate factorization](macdonald-antipodal-aggregate-factorization-34.md), [universal insertion denominator](macdonald-universal-insertion-denominator-34.md), [analytic insertion theorem](macdonald-analytic-insertion-continuation-34.md), and [joint physical germ](double-scalar-joint-germ-pole-clearing-34.md). The occupation trace itself already appears in [the Macdonald Ward identity](macdonald-ward.md#exact-occupation-trace). The operator degeneration and the complete rank-two formulas below are the new deductions. They have not undergone independent review.

## Exact physical trace

Use scalar coordinates \(t,u,z\), angular nome \(p\), and

\[
q=\frac{tuz}{p},\qquad
f=1-\frac{(1-t)(1-u)(1-z)}{(1-p)(1-q)}.
\tag{1}
\]

Relative to the Macdonald axis \(f_{\rm ax}=(t-p)/(1-p)\), the exact source is

\[
f-f_{\rm ax}
=\frac{1-t}{1-p}B,\qquad
B=\frac{u+z-uz-q}{1-q}
=1-\frac{(1-u)(1-z)}{1-q}.
\tag{2}
\]

Here \(B\) denotes a virtual alphabet. Thus

\[
p_n[B]=B_n
=\frac{u^n+z^n-(uz)^n-q^n}{1-q^n},
\tag{3}
\]

with the Adams operation acting on every physical fugacity.

Let \(\Lambda_d\) be the degree-\(d\) symmetric-function space, with the stable Macdonald bilinear form

\[
\langle p_\lambda,p_\mu\rangle_{p,t}
=\delta_{\lambda\mu}z_\lambda\chi_\lambda,\qquad
\chi_n=\frac{1-p^n}{1-t^n}.
\tag{4}
\]

Define \(\mathsf P_N\) in the Macdonald basis by

\[
\mathsf P_NP_\lambda=
\begin{cases}
R_{N,\lambda}P_\lambda,&\ell(\lambda)\le N,\\
0,&\ell(\lambda)>N,
\end{cases}
\qquad
R_{N,\lambda}
=\prod_{i=1}^N
\frac{(t^{N-i+1};p)_{\lambda_i}}
{(pt^{N-i};p)_{\lambda_i}}.
\tag{5}
\]

It includes the finite-variable norm and the row cutoff. The source operator is

\[
\Gamma_Bp_\lambda
=p_\lambda[B]p_\lambda
=\left(\prod_iB_{\lambda_i}\right)p_\lambda.
\tag{6}
\]

The exact unfiltered physical \(U(N)\) index is

\[
\boxed{
I_N^U=H_N\operatorname{Tr}_\Lambda(\Gamma_B\mathsf P_N),
\qquad
H_N=\frac{(p;p)_\infty}
{(t;t)_N(pt^N;p)_\infty}.
}
\tag{7}
\]

Equation (7) follows either by Macdonald Cauchy expansion and the finite-variable norm, or by the occupation-number normal ordering in the Ward note. It is coefficientwise well-defined in \(u,z\): every \(B_n\) has total scalar degree at least \(n\), so a fixed scalar coefficient involves only finitely many \(\Lambda_d\).

The source alone has the exact Fock trace

\[
\operatorname{Tr}_\Lambda\Gamma_B
=\prod_{n\ge1}(1-B_n)^{-1}
=\prod_{n\ge1}
\frac{1-q^n}{(1-u^n)(1-z^n)}.
\tag{8}
\]

This source cancellation is genuine, but the finite-rank operator in (7) cannot be removed from the trace.

## Finite-degree top operator

Fix \(a\ge1\), \(0<p<1\), and

\[
t_0=-p^{-a},\qquad
h=1-p^{2a}t^2,\qquad m=\lfloor N/2\rfloor.
\tag{9}
\]

For any \(f,g\in\Lambda_d\), finite-variable orthogonality gives

\[
H_N\langle f,\mathsf P_Ng\rangle_{p,t}
=\mathcal M_N^U[f(Z)g(Z^{-1})](t;p),
\tag{10}
\]

where \(\mathcal M_N^U\) is the original axis moment. The insertion on the right is a finite common-rotation-invariant Laurent polynomial. The universal insertion theorem therefore makes its product with \(h^m\) holomorphic at the wall.

The stable Gram matrix in (4) is holomorphic and invertible there: \(1-t_0^n\ne0\) for every \(n\ge1\). Applying (10) to a fixed power-sum basis proves the coefficientwise operator limit

\[
\boxed{
\mathsf K_N[d]
=\lim_{h\to0}h^mH_N(t;p)\,
\mathsf P_N\big|_{\Lambda_d}.
}
\tag{11}
\]

This argument controls the complete matrix, including cancellations caused by the singular Macdonald basis. It does not take a limit of individual Pieri coefficients.

Consequently the actual highest aggregate has the exact formal expression

\[
\mathcal T_N^U(u,z;p)
=\sum_{d\ge0}
\operatorname{Tr}_{\Lambda_d}
\left(\Gamma_{B|_{t=t_0}}\mathsf K_N[d]\right).
\tag{12}
\]

The joint-germ theorem supplies an analytic interpretation at each fixed rank on a sufficiently small source neighborhood.

For \(N=2m\), the eigenvalues of the holomorphic matrix in (11) are the limits of
\(h^mH_NR_{N,\lambda}\), together with the zeros from \(\ell(\lambda)>N\). By the batch-34 paired-row calculation, a nonzero limit is possible only when

\[
\frac a2N^2-aN\le d\le\frac a2N^2+aN.
\tag{13}
\]

Indeed the characteristic polynomial is continuous in the matrix entries, so its limiting roots are these limits even when the eigenbasis degenerates. Outside (13),

\[
\boxed{\mathsf K_N[d]\text{ is nilpotent}.}
\tag{14}
\]

There is no implication that \(\mathsf K_N[d]=0\). At \(z=0\), \(\Gamma_B=\Gamma_u=u^d\operatorname{Id}_{\Lambda_d}\), and the trace of a nilpotent block vanishes. This is why the exact one-flavor aggregate can have finite degree support while the complete top operator does not.

## Rank-two residue functional

Take \(N=2,a=1\), write \(r=Z_1/Z_2\), and put

\[
c=\frac{p^4}{(1-p^2)^2}.
\tag{15}
\]

For every symmetric Laurent polynomial \(F(r)=F(r^{-1})\), the exact physical highest functional is

\[
\boxed{
\operatorname{Top}_2^U[F]
:=
\lim_{h\to0}h\,\mathcal M_2^U[F]
=\frac c4\left\{
F(-p)+2F(-1)+F(-p^{-1})
\right\}.
}
\tag{16}
\]

Here is the direct residue calculation. The original rank-two axis integral has pair kernel

\[
\frac12
\left(\frac{(p;p)_\infty}{(t;p)_\infty}\right)^2
\frac{(r;p)_\infty(r^{-1};p)_\infty}
{(tr;p)_\infty(t/r;p)_\infty}\,\frac{dr}{2\pi i r}.
\tag{17}
\]

At \(t_0=-p^{-1}\), the colliding inside sheets are \(r=tp^\ell\), \(\ell=0,1,2\). Set

\[
D_k=\prod_{s=1}^{k}(1-p^{-s}),\qquad D_0=1.
\]

At the sheet \(r=tp^\ell\), the residue of the factor \((t/r;p)_\infty^{-1}dr/r\) leaves \([D_\ell(p;p)_\infty]^{-1}\). The other denominator has the resonant factor \(1-t^2p^2=h\), and after removing it leaves \(D_{2-\ell}(p;p)_\infty\). Hence the cleared sheet weight, before the Weyl factor \(1/2\), is

\[
A_j=
\frac{(-p^j;p)_\infty(-p^{-j};p)_\infty}
{(-p^{-1};p)_\infty^2D_{1+j}D_{1-j}},
\qquad j=\ell-1.
\tag{18}
\]

Finite Pochhammer cancellation gives

\[
A_0=c,\qquad A_{-1}=A_1=\frac c2.
\tag{19}
\]

The three transported pinch residues exhaust the pole at this wall; multiplying their sum by the Weyl factor gives (16). In particular \(\operatorname{Top}_2^U[1]=c\), agreeing with the exact axis normalization.

For \(F=p_d(Z)p_d(Z^{-1})=2+r^d+r^{-d}\), equation (16) yields

\[
\boxed{
\operatorname{Top}_2^U[p_dp_{-d}]
=c\left[
2+(-1)^d+\frac{(-1)^d}{2}(p^d+p^{-d})
\right].
}
\tag{20}
\]

This is nonzero for every \(d\ge1\): it is negative for odd \(d\) and positive for even \(d\). Dividing (20) by \(d\chi_d(t_0)\) gives the \(p_d\) diagonal entry of \(\mathsf K_2[d]\). Thus every \(d>4\) gives a concrete nonzero nilpotent block in (14).

## Complete rank-two product

At this wall \(q=-uz/p^2\). Define

\[
\Phi(x)=
\frac{(ux;q)_\infty(zx;q)_\infty}
{(uzx;q)_\infty(qx;q)_\infty},
\tag{21}
\]

and the two four-letter alphabets

\[
C_0=\{p^{-1},p^{-1},-p^{-1},-p^{-1}\},
\qquad
C_1=\{p^{-2},p^{-1},-p^{-1},-1\}.
\tag{22}
\]

For the complete physical source insertion \(E(r)\), the relevant power-sum coefficients simplify exactly:

\[
\begin{aligned}
\frac{1-t_0^n}{1-p^n}
\left(2+(-1)^n+(-1)^n\right)
&=-2p^{-n}\bigl(1+(-1)^n\bigr)
=-p_n[C_0],\\
\frac{1-t_0^n}{1-p^n}
\left(2+(-p)^n+(-p)^{-n}\right)
&=-p^{-2n}(1+p^n)(1+(-p)^n)
=-p_n[C_1].
\end{aligned}
\tag{23}
\]

Therefore \(E(-1)=\prod_{x\in C_0}\Phi(x)\), while \(E(-p)=E(-p^{-1})=\prod_{x\in C_1}\Phi(x)\). Substitution in the physical residue functional gives

\[
\boxed{
\mathcal T_2^U(u,z;p)
=\frac c2\left[
\Phi(p^{-2})\Phi(p^{-1})\Phi(-p^{-1})\Phi(-1)
+\Phi(p^{-1})^2\Phi(-p^{-1})^2
\right],
\qquad q=-\frac{uz}{p^2}.
}
\tag{24}
\]

Every product is holomorphic on \(|u|,|z|<\epsilon<p^2\). Indeed \(|q|<p^2<1\), all denominator arguments \(uzx\) and \(qx\) have modulus less than one for \(x\in C_0\cup C_1\), and the products converge normally on compact subsets. Equality first follows in a sufficiently small domain where the physical insertion theorem applies, and then extends across this bidisc by the identity theorem.

At \(z=0\), equation (24) reduces to

\[
\frac c2\left[
(1+u/p)(1+u)(1-u/p^2)(1-u/p)
+(1-u^2/p^2)^2
\right],
\tag{25}
\]

which is exactly the known polynomial \(R_1(u;p)\).

The first physical transverse coefficient is also explicit:

\[
\boxed{
[z]\mathcal T_2^U
=-\frac{p^2}{2(1-p^2)}
(1-u^2)(1-u^2/p^2)(1-u^2/p^4).
}
\tag{26}
\]

To obtain it, \(B_1=u+z(1-u)(1+u/p^2)+O(z^2)\), while the other \(B_n\) have no linear \(z\)-term. The \(C_0\) source has \(p_1[C_0]=0\). Multiplying the \(C_1\) value in (25) by \((1-p^{-2})(1-u)(1+u/p^2)\) gives (26).

The \(SU(2)\) highest coefficient is (24) divided exactly once by the complete physical abelian index \(I_1(t_0,u,z;p)\), on its nonvanishing regular domain. Division only by the axis abelian factor would omit part of the physical source.

## Schur support and physical coupling

Write \(\Omega[A]=\exp(\sum_{n\ge1}p_n[A]/n)\). The rank-two result can also be written, for a general virtual source alphabet \(B\), as

\[
\mathcal T_2^U[B]
=\frac c2\{\Omega[-C_0B]+\Omega[-C_1B]\}.
\tag{27}
\]

Here the minus sign denotes virtual subtraction. The dual Cauchy identity gives

\[
\Omega[-CB]
=\sum_\lambda(-1)^{|\lambda|}
s_\lambda[C]s_{\lambda'}[B].
\tag{28}
\]

Because each \(C_j\) has four letters, the Schur support in \(B\) has width at most four. Its height is unbounded. A one-letter source sees only row diagrams and therefore only degrees up to four; the physical virtual source activates the taller diagrams.

This coupling is visible before summing different operator degrees. In degree five, the lowest total scalar degree uses \(B_n=u^n+z^n+\text{higher degree}\). Equations (25) and (27) therefore give

\[
\boxed{
[u^4z]\operatorname{Tr}_{\Lambda_5}
\bigl(\Gamma_B\mathsf K_2[5]\bigr)
=-\frac{1}{2p^2(1-p^2)}\ne0.
}
\tag{29}
\]

For example, the \(C_1\) one-letter polynomial has \(u^4\) coefficient \(p^{-4}\) and \(z\) coefficient \(1-p^{-2}\), while the \(C_0\) polynomial has zero linear coefficient. Their product, multiplied by \(c/2\), is (29). Thus the exact physical alphabet does not annihilate the nilpotent part degree by degree. Cancellation or estimates after summing those degrees remain possible.

## Actual transverse divisor

The complete expression (24) generically has a simple pole at

\[
q=p^2,\qquad\text{equivalently}\qquad uz=-p^4.
\tag{30}
\]

In its first summand, \(\Phi(p^{-2})\) has the denominator factor \(1-q/p^2\). The remaining denominator factors and its numerator are generically nonzero there. The second summand is regular there, so it cannot cancel this pole.

One explicit regular point of the divisor is \(u=z=ip^2\), where \(q=p^2\): all numerator arguments in (24) are imaginary and hence avoid their zero sets, and every other denominator factor is nonzero. The physical abelian index is also finite and nonzero at this generic type of point, so the same transverse pole persists in \(SU(2)\).

Consequently a bidisc centered at \(u=z=0\) with radius larger than \(p^2\) cannot be a holomorphy domain even at rank two. This does not disprove the existence of a smaller domain common to all ranks. Establishing such a domain requires control of the actual higher-rank transverse divisors and the completed nilpotent trace, rather than the eigenvalues or the finite one-flavor partition band alone.
