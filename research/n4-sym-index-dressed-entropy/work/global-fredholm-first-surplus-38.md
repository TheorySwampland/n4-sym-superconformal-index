# First surplus coefficient of the complete Fredholm sector

Date: 2026-10-25. Batch 38, based on commit 415391d. The exploration entry was reread in full. This note derives the exact coefficient immediately above the rectangular leading degree of every complete sector. It includes the self-multiplier and reverse-kernel contributions, and then bounds this coefficient at the required complex nome using transformed Hall–Littlewood positivity after projection. The complete macroscopic-sector sum and the universal entropy proposition remain unresolved.

## Exact formula

Let \(m,N\ge1\), \(0<|p|<1\), and put

$$
d=mN,\qquad
R=(N^m),\qquad
S=(N^{m-1},N-1),\qquad
T=(N+1,N^{m-1}),\qquad
L=(N^m,1).
\tag{1}
$$

Zero parts are omitted; in particular \(S=\varnothing\) if \(m=N=1\). The length of \(L\) is \(m+1\). Write

$$
J_p(F,G)=\langle F[3X],G[X]\rangle_p,\qquad
J_{\lambda\mu}=J_p(P_\lambda,P_\mu),\qquad J_\lambda=J_{\lambda\lambda}.
\tag{2}
$$

The Hall–Littlewood functions and bilinear form have exactly the normalization of [the batch-36 trace](global-fredholm-hl-trace-36.md); \(3X\) denotes three copies of an alphabet. Define

$$
\kappa_N=
\begin{cases}
1,&N\ge2,\\
(1-p)^{-1},&N=1,
\end{cases}
\qquad
c_{m,N}=
\begin{cases}
1,&N\ge2,\\
(1-p^{m+1})/(1-p),&N=1.
\end{cases}
\tag{3}
$$

For the complete physical covariance with \(q=x^3/p\), the first surplus coefficient is

$$
\boxed{
\begin{aligned}
E_{m,N}(p)
&:=[x^{mN+1}]G_N^{(m)}(x)\\
&=p^{m^2}\left[
6(1-p)\kappa_N^2J_S
+(p-p^{-1})J_T
-2(1-p)c_{m,N}J_{LT}
\right].
\end{aligned}
}
\tag{4}
$$

This is a finite stable symmetric-function formula at every pair of ranks. It contains the complete coefficient, rather than a selected cross-kernel contribution. No positivity is asserted for (4), even when \(p\) is real.

## Source audit

Use the exact representation from [batch 35](global-fredholm-pure-vector-subtraction-35.md), with the complete residual

$$
\delta_k(x)
=(1-p^k)\left[\frac{1-x^{3k}/p^k}{(1-x^k)^3}-1\right]
=3(1-p^k)x^k+6(1-p^k)x^{2k}+O(x^{3k}).
\tag{5}
$$

For \(k=1\), the coefficient hidden in \(O(x^3)\) does depend on \(p^{-1}\); it is not needed at surplus one. Define the leading cross kernel

$$
K_3(z;U,V^{-1})
=\exp\sum_{k\ge1}\frac{3(1-p^k)z^k}{k}
\mathsf p_k(U)\mathsf p_k(V^{-1}),
\qquad K_{3,n}=[z^n]K_3.
\tag{6}
$$

It has positive central degree \(n\) in \(U\) and negative central degree \(n\) in \(V\). The determinant insertion requires a net central degree \(d\). The only ways to spend exactly one additional physical degree are:

* Replace one leading forward mode \(3(1-p)x\) by its next term \(6(1-p)x^2\).
* Insert one of the two self terms \(-3(1-p)x\,\mathsf p_1(U)\mathsf p_1(U^{-1})\) or its \(V\) counterpart.
* Insert the first pure-vector reverse mode, with coefficient \(\beta=(1-p)(1-p^{-1})\), and use forward central degree \(d+1\).

Every higher-mode forward correction has surplus at least two. A residual reverse mode costs its positive physical degree and the additional forward degree needed to compensate its reverse central charge, again at least two. The \(q\)-dependent correction first has surplus two. Thus this list is exhaustive for the complete source.

Let

$$
\mathcal L_R(F)=\int_{U(m)^2}
W_{m,p}(U)W_{m,p}(V)
P_R(U^{-1})P_R(V)\,F(U,V)\,dU\,dV.
\tag{7}
$$

The radius factors cancel in each contributing term. Equation (5) and the central-degree audit give

$$
\frac{E_{m,N}}{p^{m^2}}
=6(1-p)A-3(1-p)(B_U+B_V)+\beta C,
\tag{8}
$$

where

$$
\begin{aligned}
A&=\mathcal L_R\!\left(
\mathsf p_1(U)\mathsf p_1(V^{-1})K_{3,d-1}\right),\\
B_U&=\mathcal L_R\!\left(
\mathsf p_1(U)\mathsf p_1(U^{-1})K_{3,d}\right),\\
B_V&=\mathcal L_R\!\left(
\mathsf p_1(V)\mathsf p_1(V^{-1})K_{3,d}\right),\\
C&=\mathcal L_R\!\left(
\mathsf p_1(U^{-1})\mathsf p_1(V)K_{3,d+1}\right).
\end{aligned}
\tag{9}
$$

These are exact projected finite-degree quantities. The all-mode analytic representation is used before the degree extraction.

## Hall–Littlewood projection

Write \(b_\lambda(p)=\prod_{j\ge1}(p;p)_{m_j(\lambda)}\) and \(\phi_m=(p;p)_m\). The finite-unitary scalar product is

$$
\int_{U(m)}W_{m,p}(U)P_\lambda(U)P_\mu(U^{-1})\,dU
=\frac{\delta_{\lambda\mu}}
{\phi_{m-\ell(\lambda)}b_\lambda}.
\tag{10}
$$

For a full-length partition, this equals the stable scalar product. Both \(R\) and \(T\) have length \(m\).

The one-box Hall–Littlewood multiplication rule gives

$$
\mathsf p_1P_R=P_T+c_{m,N}P_L,
\qquad
\mathsf p_1^\perp P_R=\kappa_NP_S,
\qquad
\mathsf p_1^\perp=\frac1{1-p}\frac{\partial}{\partial\mathsf p_1}.
\tag{11}
$$

The multiplication and adjoint identities are the one-box specializations of the skew coefficient and norm formulas in [Macdonald, §4–5](https://www.mat.univie.ac.at/~slc/opapers/s20macdonald.pdf). For clarity, the coefficient of \(P_R\) in \(\mathsf p_1P_S\) is \([m]_p=(1-p^m)/(1-p)\). Its adjoint coefficient is

$$
[m]_p\,\frac{b_S}{b_R}
=
\begin{cases}
1,&N\ge2,\\
(1-p)^{-1},&N=1,
\end{cases}
$$

including the empty partition when \(m=N=1\). For the first identity in (11), adding a box to the first row has coefficient one. The only other available corner gives \(L\); its coefficient is one for \(N\ge2\) and \([m+1]_p\) when the rectangle is a column.

Apply the Cauchy expansion

$$
K_3(z;U,V^{-1})
=\sum_\lambda z^{|\lambda|}
P_\lambda(U)Q_\lambda[3V^{-1}].
\tag{12}
$$

For \(A\), the first unitary projection selects \(S\), because it is the only partition one box below \(R\). Using (10)–(11) in the second projection yields

$$
A=\frac{[m]_p}{\phi_m}
\left\langle\mathsf p_1Q_S[3X],P_R\right\rangle_p
=\kappa_N^2J_S.
\tag{13}
$$

To evaluate \(B_U\), first project the \(V\) variable using the equivalent form \(K_3=\sum_\lambda Q_\lambda[3U]P_\lambda(V^{-1})\). It selects \(R\), and the normalization \(\phi_m\) cancels against \(Q_R=\phi_mP_R\). In exactly \(m\) variables,

$$
P_R(U^{-1})\,\mathsf p_1(U^{-1})=P_T(U^{-1}),
\tag{14}
$$

because \(P_R=\det(U)^N\). Since \(T\) is full length, its remaining finite projection equals its stable pairing:

$$
B_U=\left\langle\mathsf p_1P_R[3X],P_T\right\rangle_p.
\tag{15}
$$

The change of variables \(U\mapsto V^{-1}\), \(V\mapsto U^{-1}\) preserves the weight and determinant insertion and exchanges the self terms, so \(B_V=B_U\). Multiplication by \(\mathsf p_1\) and the repeated-alphabet operation obey \((\mathsf p_1F)[3X]=3\mathsf p_1F[3X]\). Therefore (11) turns (15) into

$$
B_U=B_V=\frac13\left(J_T+c_{m,N}J_{LT}\right).
\tag{16}
$$

Finally, the two extra power sums in \(C\) turn both full-length test polynomials into \(P_T\), giving

$$
C=J_T.
\tag{17}
$$

Insert (13), (16), and (17) in (8). The coefficient of \(J_T\) is

$$
\beta-2(1-p)
=(1-p)(1-p^{-1})-2(1-p)=p-p^{-1},
$$

which proves (4).

The appearance of \(J_{LT}\) matters. Although \(P_L\) vanishes in exactly \(m\) variables, \(P_L[3U]\) need not vanish there: the repeated alphabet has \(3m\) entries. Projecting away length \(m+1\) before applying the repeated-alphabet operation would incorrectly erase the final term of (4).

## Complex-nome bound

The transformed-polynomial argument in [batch 37](global-fredholm-complex-rectangle-37.md) has the following off-diagonal version. If \(|\lambda|=|\mu|=h\), \(s=|p|<1\), and

$$
\mathcal L(p)=\sup_{k\ge1}(3|1-p^k|)^{1/k},
$$

then

$$
\boxed{
|J_{\lambda\mu}|
\le
\left(\frac{\mathcal L(p)}{1-s}\right)^h
\frac{\sqrt{b_\lambda(s)b_\mu(s)}}
{|b_\lambda(p)b_\mu(p)|}.
}
\tag{18}
$$

Indeed, set \(Q'_\lambda[X;p]=Q_\lambda[X/(1-p);p]=\sum_\nu q_{\lambda\nu}(p)\mathsf p_\nu\). The exact bilinear expansion is

$$
J_{\lambda\mu}
=\frac1{b_\lambda(p)b_\mu(p)}
\sum_{\nu\vdash h}3^{\ell(\nu)}
q_{\lambda\nu}(p)q_{\mu\nu}(p)z_\nu
\prod_j(1-p^{\nu_j}).
\tag{19}
$$

The bound on \(\mathcal L\), followed by Cauchy–Schwarz in the ordinary Hermitian Hall norm, bounds the sum by \(\mathcal L^h\|Q'_\lambda[p]\|_0\|Q'_\mu[p]\|_0\). The nonnegative Kostka–Foulkes coefficients permit replacing \(p\) by \(s\) in these norms, as in batch 37. Finally,

$$
\|Q'_\lambda[s]\|_0^2
\le\frac{b_\lambda(s)}{(1-s)^h},
$$

and similarly for \(\mu\), proving (18). This comparison occurs after the signed unitary projection; it is not the divergent positive contour envelope.

Now take the required nome and scalar radius

$$
p=\frac9{10}-\frac i4,\qquad r=\frac27.
\tag{20}
$$

The unchanged certificate from batch 37 supplies

$$
s<\frac{187}{200},\qquad
\mathcal L(p)<\frac43,\qquad
|\phi_j(p)|>\frac9{100}\quad(j\ge0).
\tag{21}
$$

Also \(1/4<|1-p|<1\). Each of the shapes \(S,T,L\) has either one multiplicity group or one additional singleton, so

$$
|b_S(p)|,\ |b_T(p)|,\ |b_L(p)|>\frac9{400}.
\tag{22}
$$

This includes \(S=\varnothing\). Since \(b_\lambda(s)\le1\), equations (18)–(22) imply, for every pairing in (4),

$$
|J_{\lambda\mu}|
\le\left(\frac{400}{9}\right)^2
\left(\frac{800}{39}\right)^{|\lambda|}.
\tag{23}
$$

The scalar coefficients in (4) satisfy

$$
6|1-p|\,|\kappa_N|^2<24,\qquad
|p-p^{-1}|<3,\qquad
2|1-p|\,|c_{m,N}|<4.
\tag{24}
$$

For the last inequality when \(N=1\), use \((1-p)c_{m,1}=1-p^{m+1}\), rather than bounding the geometric sum term by term. Because \(800/39>1\), the \(S\) term of degree \(d-1\) can be bounded with exponent \(d+1\). The exact inequality \(31(400/9)^2<2^{16}\) therefore proves

$$
\boxed{
|E_{m,N}(p)|
\le2^{16}s^{m^2}
\left(\frac{800}{39}\right)^{mN+1}
\qquad(m,N\ge1).
}
\tag{25}
$$

## Far-sector tail

The scalar bounds already proved in batch 37 are

$$
\log s\le-\frac{51}{800},\qquad
r\,\frac{800}{39}=\frac{1600}{273}<e^{9/5}.
$$

For \(m\ge32N\), equation (25) gives

$$
\sup_{|x|\le2/7}|x|^{mN+1}|E_{m,N}|
\le2^{16}e^{9/5}
\exp\left[-\frac{51}{800}m^2+\frac95mN\right]
\le2^{19}e^{-3m^2/400}.
\tag{26}
$$

Here \(e^{9/5}<8\) suffices. Consecutive terms in the last Gaussian tail have ratio smaller than \(2/3\), exactly as in the batch-37 leading-jet estimate. Consequently

$$
\boxed{
\sup_{|x|\le2/7}
\sum_{m\ge32N}|x|^{mN+1}|E_{m,N}(p)|
\le3\cdot2^{19}\exp\left[-\frac{192}{25}N^2\right].
}
\tag{27}
$$

Thus the far-sector estimate extends from the minimal monomial to the first actual higher-degree monomial, with both self and reverse corrections included. The fixed-nome Gaussian factor also makes the sum of these first-surplus monomials entire in \(x\) at each fixed \(N\). Neither statement estimates all remaining degrees of a sector.

## Author certificate

Run

~~~sh
uv run python research/n4-sym-index-dressed-entropy/work/global_fredholm_first_surplus_38.py
~~~

The [script](global_fredholm_first_surplus_38.py) checks (4) by two distinct exact rational computations at \(p=1/3\) and \(p=2/5\), for \((m,N)=(1,1),(1,2),(1,3),(2,1),(2,2)\). The contour computation expands every residual mode that can affect the requested physical degree before taking the unitary constant term. For \(U(2)\), the needed weighted Haar moments follow directly from

$$
\frac{(1-z)(1-z^{-1})}
{2(1-p)^2(1-pz)(1-p/z)}.
$$

The symmetric-function computation uses the defining Hall–Littlewood symmetrization in sufficiently many variables, exact power-sum interpolation, and the stable diagonal power-sum norm. Thus it checks the \(N=1\) normalization, the empty shape, and the length-\(m+1\) contribution without evaluating (4) through the same Pieri identities used in its derivation. The [output](global-fredholm-first-surplus-38.json) records all ten matches and the new rational constant checks. These finite cases are consistency checks; equations (5)–(19) provide the all-rank argument, and the previously certified scalar inequalities (21) are not rerun.

## Remaining task

The first surplus already requires an off-diagonal pairing with a shape invisible in the finite-variable quotient before plethysm. This identifies a concrete algebraic feature that a complete shifted-trace estimate must retain. Equations (4) and (27) do not bound a surplus growing with \(mN\), the finite polynomial \(H_N\) from [batch 37](global-fredholm-resummation-37.md), or the complete sector tail. They give no coefficient-window lower bound and leave the universal entropy proposition open.
