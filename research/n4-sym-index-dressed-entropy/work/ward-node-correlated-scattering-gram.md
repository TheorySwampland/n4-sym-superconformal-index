# Correlated scattering Gram and two-channel pairing

Date: 2026-10-20. The compressed oscillator scattering operator and the complete coherent hole map admit a common graph factorization. Keeping those two factors together gives an exact norm \(\exp(\|t\|^2/2)\), independently of native rank. Its squared norm is integrable under every strict geometric Gaussian covariance. Separately, the full two-channel node source has an exact triangular Gaussian pairing after its scalar vacuum loops are summed. These statements retain the missing scattering factor in the source; they do not bound the full matrix Wiener norm. The derivation awaits independent review.

## Compressed oscillator

Use the Hall Fock space, the Schur length projection \(\Pi_N\), and

\[
a_m=\sqrt m\,\partial_{p_m},
\qquad
a_m^\dagger=p_m/\sqrt m,
\qquad
c_m=\Pi_Na_m\Pi_N\big|_{\operatorname{Ran}\Pi_N}.
\tag{1}
\]

The space \(\operatorname{Ran}\Pi_N\) identifies with \(\bigwedge^N\ell^2(\mathbb Z_{\ge0})\). Under this identification,

\[
c_m=\frac1{\sqrt m}d\Gamma(S_-^m),
\tag{2}
\]

where \(S_-\) is the unilateral lowering shift. For a finite sequence \(t=(t_m)\), put

\[
A(t)=\sum_m t_ma_m,\qquad
C(t)=\sum_m t_mc_m,\qquad
L(t)=\sum_m\frac{t_m}{\sqrt m}S_-^m.
\tag{3}
\]

The coherent hole operator is

\[
G_N(t)=e^{A(t)}\Pi_Ne^{-A(t)}
      =e^{C(t)}\Pi_Ne^{-A(t)}.
\tag{4}
\]

The complete hole expansion and its Frobenius-coordinate coefficients are established in [the Gaussian hole Gram formula](ward-node-gaussian-hole-gram.md).

## One-particle graph

On the bilateral one-particle space split the sites into
\(\mathsf L=\{-1,-2,\ldots\}\) and \(\mathsf U=\{0,1,\ldots\}\). Write the bilateral lowering exponential as

\[
E(t)=
\begin{pmatrix}
E_{LL}(t)&E_{LU}(t)\\
0&B(t)
\end{pmatrix},
\qquad
H(t)=E_{LU}(t)B(t)^{-1}.
\tag{5}
\]

Here \(B(t)=e^{L(t)}\). The bilateral exponential is normal, because its lowering generator commutes with the corresponding raising generator. Its upper block therefore satisfies

\[
B(t)B(t)^\dagger
=B(t)^\dagger B(t)+E_{LU}(t)^\dagger E_{LU}(t).
\]

Consequently

\[
\boxed{
R(t):=B(t)^{-\dagger}B(t)B(t)^\dagger B(t)^{-1}
=I+H(t)^\dagger H(t).
}
\tag{6}
\]

This is an exact positive identity. Taking \(N\)-th exterior powers gives

\[
\Gamma_N(R(t))
=e^{-C(t)^\dagger}e^{C(t)}
 e^{C(t)^\dagger}e^{-C(t)}.
\tag{7}
\]

Let \(v(t):\mathsf U\longrightarrow\mathsf U\oplus\mathsf L\) be the graph embedding
\(v(t)x=x\oplus H(t)x\), and define \(V_N(t)=\bigwedge^N v(t)\). Then

\[
V_N(t)^\dagger V_N(t)=\Gamma_N(R(t)).
\tag{8}
\]

The hook-minor formula for \(H(t)\), followed by Cauchy–Binet and the Schur Cauchy identity, gives

\[
\begin{aligned}
\det R(t)
&=\sum_\lambda |s_\lambda[T]|^2\\
&=\exp\!\left(\sum_{m\ge1}|t_m|^2\right),
\qquad p_m[T]=\sqrt m\,t_m.
\end{aligned}
\tag{9}
\]

Since \(R(t)\ge I\), the product of any \(N\) of its eigenvalues is at most its Fredholm determinant. Thus

\[
\|\Gamma_N(R(t))\|\le e^{\|t\|^2},
\qquad
\|V_N(t)\|\le e^{\|t\|^2/2}.
\tag{10}
\]

For a finite sequence \(t\), the generating function of \(H\) is analytic in a disk larger than the unit disk, so the displayed Fredholm expressions are well-defined. The formulas also extend through the Schur-coordinate limit when \(\sum_m|t_m|^2<\infty\).

For independent lowering and raising parameters \(t,w\), the same bilateral block calculation yields

\[
\begin{aligned}
R(t,w)
&=B(\overline w)^{-\dagger}
  B(t)B(\overline w)^\dagger B(t)^{-1}\\
&=I+H(\overline w)^\dagger H(t).
\end{aligned}
\tag{11}
\]

Here the bar merely turns the adjoint into a formal raising expression with coefficients \(w_m\). The exterior Gram factorization gives

\[
\boxed{
\|\Gamma_N(R(t,w))\|
\le
\exp\!\left(\frac{\|t\|^2+\|w\|^2}{2}\right).
}
\tag{12}
\]

No stronger estimate with exponent \(\|t\|\|w\|\) is used.

## Correlated hole factor

The graph and the complete hole map have a complementary-minor identity:

\[
\boxed{
G_N(t)G_N(t)^\dagger
=\det R(t)\,\Gamma_N(R(t)^{-1}).
}
\tag{13}
\]

One finite-dimensional proof diagonalizes \(H^\dagger H\) on \(\mathsf U\). A chosen occupied \(N\)-particle subset excludes those particle indices from every reverse hole insertion. Summing the squares of all complementary minors contributes the product of \(1+\sigma_j^2\) over the unoccupied indices, where \(\sigma_j\) are the singular values of \(H\). This is exactly \(\det R\) times the inverse product over the occupied indices. Exterior covariance proves the statement in an arbitrary basis. The trace-class determinant in (9) permits the finite-dimensional exhaustion.

Define the combined map

\[
K_N(t)=V_N(t)G_N(t).
\tag{14}
\]

Using (8) and (13),

\[
K_N(t)K_N(t)^\dagger
=\det R(t)\,
 V_N(t)\Gamma_N(R(t))^{-1}V_N(t)^\dagger.
\tag{15}
\]

The last factor is the orthogonal projection onto the range of \(V_N(t)\). Hence the correlated norm is exact:

\[
\boxed{
\|K_N(t)\|=e^{\|t\|^2/2}.
}
\tag{16}
\]

This estimate keeps the scattering graph and every hole number together. It is stronger than multiplying their separate pointwise norm estimates.

For independent circular complex Gaussian variables with
\(\mathbb E_Q|t_m|^2=Q^m\), \(0<Q<1\), equation (16) gives

\[
\boxed{
\mathbb E_Q\|K_N(t)\|^2
=\prod_{m\ge1}(1-Q^m)^{-1}.
}
\tag{17}
\]

The bound is independent of \(N\), and no covariance \(Q^m/(1-Q^m)\) has been substituted into a hole Gram operator.

## Remaining row factor

The right node channel after scalar loop resummation is

\[
\mathcal T_q^R(\Pi_N)
=\left(\prod_m(1-q^m)\right)
\mathbb E_q\!
\left[e^{C(t)}e^{C(t)^\dagger}\Pi_Ne^{-A(t)}\right].
\tag{18}
\]

For real \(q\in(0,1)\), equations (4), (7), and (8) rewrite the integrand exactly as

\[
e^{C(t)^\dagger}V_N(t)^\dagger K_N(t).
\tag{19}
\]

Thus (17) controls one full column factor of the actual channel. The other row factor is not controlled by (17). Its pointwise Gram product is

\[
\begin{aligned}
&\bigl(e^{C(t)^\dagger}V_N(t)^\dagger\bigr)
 \bigl(V_N(t)e^{C(t)}\bigr)\\
&\qquad=e^{C(t)}e^{C(t)^\dagger}.
\end{aligned}
\tag{20}
\]

The Gaussian mean of (20) still contains arbitrary internal raising degrees. Replacing its compressed oscillators by the full bosonic oscillators produces the familiar factors \((1-q^m)^{-n_m-1}\), whose source-degree base is radius dependent. Therefore a separate Cauchy–Schwarz estimate of (19) does not prove the required full-source bound.

The [correlated creation Gram estimate](ward-node-correlated-creation-gram.md) controls a different, explicitly identified raising-times-hole contraction by a universal base \(\sqrt2\). It likewise retains the scattering insertion as an unresolved factor; neither estimate permits discarding that insertion.

## Two-channel scalar resummation

The following calculation fixes all pairing orientations. Work first in one oscillator mode and write \(x=q^m\), \(y=u^m\). In the double normal-order channel use independent formal Gaussian pairs

\[
\mathbb E(tw)=\frac{x}{1-x},
\qquad
\mathbb E(zs)=\frac{y}{1-y},
\tag{21}
\]

with every other elementary pairing zero. The double commutator formula in [the boundary channel](ward-node-boundary-channel.md) gives the unnormalized channel integrand

\[
e^{za}e^{ta}e^{-sa^\dagger}\Pi_N
e^{sa^\dagger}e^{-ta}e^{wa^\dagger}.
\tag{22}
\]

Weyl reordering, followed by compression of the middle factors, gives

\[
e^{-tw-ts-zs}\,
e^{-sa^\dagger}
e^{(t+z)c}
e^{(s+w)c^\dagger}
\Pi_Ne^{-ta}.
\tag{23}
\]

Absorbing the two diagonal factors \(e^{-tw}\), \(e^{-zs}\) changes the two covariances in (21) to \(x,y\) and contributes \((1-x)(1-y)\). The remaining factor \(e^{-ts}\) has no self-contraction. It changes only the cross pairing \(\mathbb E(zw)\). Thus the resummed pairing, with rows \((t,z)\) and columns \((w,s)\), is

\[
\boxed{
\mathsf C(x,y)=
\begin{pmatrix}
x&0\\
-xy&y
\end{pmatrix}.
}
\tag{24}
\]

In particular,
\(\mathbb E_{\mathsf C}(ts)=0\) and
\(\mathbb E_{\mathsf C}(zw)=-xy\).
These orientations can also be checked directly from the first cross contraction
\(\mathbb E[zw(-ts)]=-xy\) after the diagonal resummation.

Taking the product over oscillator modes, the scalar factors just obtained cancel \(Z_\infty(q,u)\) in the original-node channel. Therefore the complete original source operator is

\[
\boxed{
P_N(q,u)
=\mathbb E_{\mathsf C}\!
\left[
e^{-\sum_m s_ma_m^\dagger}
e^{\sum_m(t_m+z_m)c_m}
e^{\sum_m(s_m+w_m)c_m^\dagger}
\Pi_Ne^{-\sum_m t_ma_m}
\right],
}
\tag{25}
\]

where different modes are independent and
\(\mathsf C_m=\mathsf C(q^m,u^m)\).

Equation (25) is a formal Gaussian pairing identity; the triangular pairing need not be a positive Gaussian covariance. One diagonal-covariance realization is to start with independent pairs \((t,w)\) of covariance \(x\) and \((z_0,s)\) of covariance \(y\), then set \(z=z_0-yt\). Both eigenvalues of (24) remain strict geometric activities. This fact alone does not bound the operator integrand.

For an explicit insertion of the mixed scattering operator, let
\[
T_m=t_m+z_m,\qquad W_m=s_m+w_m.
\]
Writing the formal left hole map as
\(G_N^\sharp(s)=e^{-\sum s_ma_m^\dagger}\Pi_Ne^{\sum s_mc_m^\dagger}\),
the integrand in (25) equals

\[
G_N^\sharp(s)\,
e^{\sum_m w_mc_m^\dagger}
\Gamma_N(R(T,W))\,
e^{\sum_m z_mc_m}
G_N(t).
\tag{26}
\]

The negative inner pairing \(\mathbb E(z_mw_m)=-(qu)^m\), both outer hole maps, and the complete scattering insertion are all retained. Bounding the middle factors independently would discard correlations present in this expression.

Equations (16)–(17) give a rank-independent norm for one correlated scattering-and-hole factor, and (25) gives the exact independent-parameter organization after scalar loop cancellation. A full joint coefficient-majorant estimate for \(P_{N,r}\), or for its inverse-Cauchy completed source, remains open.
