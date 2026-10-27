# Stable physical data at the imaginary reference center

Date: 2026-10-27. Batch 55. The exploration entry and the complete batch-54 profile and height-enclosure notes were reread. At a purely imaginary center, every composition coefficient has a fixed phase and a polynomial amplitude with nonnegative coefficients. A two-dimensional positive recurrence evaluates those amplitudes without cancellation. The complete scalar and linear source also admit absolutely convergent full-source formulas at this reference, even though the quadratic $p$-vector family must retain its nested-factor interpretation.

The formulas below provide endpoint height enclosures and complete analytic output-tail bounds for finite moment trials. They do not assert a new numerical rank-one gap or a negative physical interval. The separate finite-matrix certificate owns that calculation. No computation, old rerun, or independent review is used here. The derivation awaits separate review.

## Fixed phases and a positive recurrence

Let $d=it$, $0\le t<1$, and define

$$
M_{it}(w)^m=(it)^m+\sum_{k\ge1}C_{mk}(it)w^k,
\qquad v_m(it)_k=\sqrt{k}\,C_{mk}(it).
$$

Substituting $w=iz$ gives

$$
M_{it}(iz)=i\frac{z+t}{1-tz}.
$$

Consequently, for $m\ge1$, $k\ge0$,

$$
\boxed{
C_{mk}(it)=i^{m-k}\mathsf P_{mk}(t),\qquad
\mathsf P_{mk}(t)=[z^k]\left(\frac{z+t}{1-tz}\right)^m
=\sum_{j=0}^{\min(m,k)}
\binom mj\binom{m+k-j-1}{k-j}t^{m+k-2j}.
}
\tag{1}
$$

Every displayed coefficient is nonnegative. An efficient recurrence follows by multiplying the generating function by $1-tz$:

$$
\boxed{
\mathsf P_{mk}
=t\mathsf P_{m,k-1}+\mathsf P_{m-1,k-1}+t\mathsf P_{m-1,k},
\qquad m,k\ge1,
}
\tag{2}
$$

with $\mathsf P_{00}=1$, $\mathsf P_{0k}=0$ for $k>0$, and $\mathsf P_{m0}=t^m$. A rectangle $m\le M$, $k\le K$ takes $O(MK)$ arithmetic operations, consisting only of positive additions and multiplications. The finite coefficient formula and recurrence agree exactly, including their phases.

For a height interval $t\in[t_-,t_+]\subset[0,1)$,

$$
\boxed{
\mathsf P_{mk}(t)\in[\mathsf P_{mk}(t_-),\mathsf P_{mk}(t_+)].
}
\tag{3}
$$

The endpoint evaluations give the exact scalar range. Multiplication by the fixed phase $i^{m-k}$ gives the complex coefficient enclosure; the amplitude does not acquire an interval-dependent phase.

The differentiated composition identity gives another positive formula:

$$
\boxed{
(1+t^2)\mathsf P_{mk}'(t)
=m\bigl(\mathsf P_{m-1,k}(t)+\mathsf P_{m+1,k}(t)\bigr).
}
\tag{4}
$$

For example, this follows from $d_tv_m(it)=im(v_{m-1}-v_{m+1})/(1+t^2)$ after inserting the phases from (1). Thus a midpoint enclosure may use the coefficient-specific derivative bound

$$
\sup_{[t_-,t_+]}|\mathsf P_{mk}'|
\le\frac{m}{1+t_-^2}
\left[\mathsf P_{m-1,k}(t_+)+\mathsf P_{m+1,k}(t_+)\right].
\tag{5}
$$

This can be smaller than using the same Dirichlet row-norm radius for every output coefficient.

## Physical quadratic entries

Use the unchanged physical parameters $P=|p|$, $Q=|q|$, $X=|\xi|$ and split

$$
f_m=-\frac{p^m}{1-p^m}+g_m,
\qquad
g_m=\frac{3(\xi^m-\xi^{2m})}{(1-p^m)(1-q^m)}
-\frac{q^m}{1-q^m}.
\tag{6}
$$

The nonvector quadratic kernel is $K_{\rm rem}=\sum_m(g_m/m)v_mv_m^{\mathsf T}$. Equations (1)--(3) give the direct real entry formula

$$
\boxed{
(H_{\rm rem})_{kl}(it)
=\sqrt{kl}\sum_{m\ge1}
\frac{\mathsf P_{mk}(t)\mathsf P_{ml}(t)}m
\operatorname{Re}\left[(-1)^mi^{-k-l}g_m\right].
}
\tag{7}
$$

The real weights in square brackets are independent of height. Retained terms can therefore be enclosed by sign-splitting these fixed weights and using the monotone endpoint products from (3), rather than multiplying broad complex intervals. The complete source and output-mode tails remain necessary; (7) changes only the stable evaluation of the retained entries.

The $p$-vector quadratic family is not replaced by its original mode series. Its nested-factor representation and the existing complete vector inequality remain as in [the rank-one gap calculation](one-nome-chiral-rank-one-certificate-51.md).

## Direct complete scalar and linear source

At the imaginary reference, the complete scalar and linear coefficients have the exact formulas

$$
\boxed{
S(it)=\log(1+t^2)+\sum_{m\ge1}\frac{f_m(-t^2)^m}{m},
}
\tag{8}
$$
$$
\boxed{
L_k(it)=i^{-k}\left[
\frac{t^k}{k}+\sum_{m\ge1}\frac{(-1)^mf_mt^m}{m}
\mathsf P_{mk}(t)\right].
}
\tag{9}
$$

Equivalently, the complete analytic source is

$$
L_{it}(z)=-\log(1+itz)
+\sum_{m\ge1}\frac{f_m(it)^m}{m}
\left[M_{it}(z)^m-(it)^m\right].
\tag{10}
$$

These formulas retain the full $f_m$, including the $p$-vector source. They are absolutely convergent on the circle because $PtB<1$, where

$$
Y=\frac{2t}{1-t^2},\qquad A=\sqrt{1+Y^2},\qquad B=A+Y=\frac{1+t}{1-t}.
$$

Thus no large real-frame scalar/linear cancellation is introduced. The distinction is specific: the scalar and linear series converge, while the quadratic $p$-vector mode series need not converge at this height.

For a source cutoff $L$, define the positive tail sums

$$
G_j(z)=\sum_{m>L}m^j|g_m|z^m,\qquad
F_j(z)=\sum_{m>L}m^j|f_m|z^m.
$$

With $S_j(r)=\sum_{m>L}m^jr^m$, their complete geometric enclosures are

$$
\boxed{
G_j(z)\le
\frac{3[S_j(Xz)+S_j(X^2z)]}{(1-P^{L+1})(1-Q^{L+1})}
+\frac{S_j(Qz)}{1-Q^{L+1}},
\quad
F_j(z)\le\frac{S_j(Pz)}{1-P^{L+1}}+G_j(z).
}
\tag{11}
$$

All arguments used below are strictly below one. For example, $S_0(r)=r^{L+1}/(1-r)$ and $S_1(r)=r^{L+1}[(L+1)/(1-r)+r/(1-r)^2]$.

Evaluate the following bounds at the upper height of a parameter interval. The omitted complete scalar and linear source obey

$$
|S^{>L}|\le\frac{F_0(t^2)}{L+1},
\qquad
\sup_{|z|=1}|L_{it}^{>L}(z)|
\le\frac{F_0(tB)+F_0(t^2)}{L+1}.
\tag{12}
$$

Their coefficient-vector version is

$$
\left\|\bigl(\sqrt{k}L_k^{>L}\bigr)_{k\ge1}\right\|
\le\frac ABF_0(tB).
\tag{13}
$$

Here $\|v_m(it)\|\le mAB^{m-1}$ was used. Bounds (11)--(13) are complete source tails, not estimates for a fixed finite collection of modes.

## Analytic output tails for finite moment trials

Let a finite trial be $w_\ell=\nu_\ell/\sqrt\ell$ for $1\le\ell\le J$, and zero afterwards. No feasibility assumption is needed for the formulas. If $\nu$ is supplied by the positive moment body, then $|\nu_\ell|\le1$ and $\|w\|^2\le\sum_{\ell\le J}1/\ell$ may be used.

Fix an output contour radius $R>1$ with $t_+R<1$. The image of $R\mathbb D$ under $M_{it}$ has center modulus and radius bounded by

$$
Y_R=\frac{t_+(1+R^2)}{1-t_+^2R^2},\qquad
A_R=\frac{R(1+t_+^2)}{1-t_+^2R^2},\qquad
B_R=Y_R+A_R=\frac{R+t_+}{1-Rt_+}.
\tag{14}
$$

Write $\nu_m(Y,A)$ for the exact positive disk norm in equation (11) of [the height-enclosure note](one-nome-actual-join-height-enclosure-54.md). For the nonvector part, set

$$
\mathcal M_R^{\rm rem}
=\sum_{m\ge1}\frac{|g_m|}{m}
\nu_m(Y_+,A_+)\nu_m(Y_R,A_R).
\tag{15}
$$

It converges when $X B_+B_R<1$, $X^2B_+B_R<1$, and $QB_+B_R<1$. Its omitted source tail is bounded explicitly by

$$
\sum_{m>L}\frac{|g_m|}{m}
\nu_m(Y_+,A_+)\nu_m(Y_R,A_R)
\le\frac{A_+A_R}{B_+B_R}G_1(B_+B_R).
\tag{16}
$$

The weighted Dirichlet norm of the analytic nonvector output applied to $w$ is at most $\|w\|\mathcal M_R^{\rm rem}$. Hence, if its output harmonics above $K$ are omitted, their complete circle value is at most

$$
\boxed{
\frac{R^{-(K+1)}}{\sqrt{(K+1)(1-R^{-2})}}
\,\|w\|\mathcal M_R^{\rm rem}.
}
\tag{17}
$$

This follows from Cauchy--Schwarz between the weighted coefficient norm and $\sum_{k>K}R^{-2k}/k$. The same estimate holds after taking coefficient real part to obtain $H_{\rm rem}$.

For the complete linear source, the corresponding weighted norm is bounded by

$$
\mathcal M_R^{\rm lin}=
\sqrt{-\log(1-t_+^2R^2)}
+\sum_{m=1}^{L}\frac{|f_m|t_+^m}{m}\nu_m(Y_R,A_R)
+\frac{A_R}{B_R}F_0(t_+B_R).
\tag{18}
$$

Replacing $\|w\|\mathcal M_R^{\rm rem}$ in (17) by (18) gives its complete output-tail bound. It includes the full $p$-vector linear contribution.

On the whole proposed height range $0\le Y\le49/100$, one may use $R=5/4$: the simple bounds $t_+<29/125$, $B_+<161/100$, and $B_R<21/10$ give $t_+B_R<1/2$ and $X B_+B_R<1$ (already $X<7/25$ suffices). The $X^2$ and $Q$ ratios are smaller. These estimates require no source or rank scan.

## Complete vector output for the same finite trial

The quadratic vector family keeps its exact rational composition columns. For $A=p^n$, at $d=it$ write

$$
d_A=\frac{it(1-A)}{1+At^2},\qquad
e_A=\frac{A(1+t^2)^2}{(1+At^2)^2},\qquad
T_A(z)=-d_A+\frac{e_Az}{1+d_Az}.
$$

Let $q_\nu(z)=\sum_{\ell=1}^J\bar\nu_\ell z^\ell/\ell$. The complex vector output is exactly

$$
\boxed{
\mathcal V_w(z)=-\sum_{n\ge1}
\left[q_\nu(T_{p^n}(z))-q_\nu(T_{p^n}(0))\right].
}
\tag{19}
$$

Coefficient real part is taken on each physical column before combining it with the possibly complex trial coefficients. Equivalently, the physical trial output is $[\mathcal V_w(z)+\overline{\mathcal V_{\bar w}(\bar z)}]/2$. Taking coefficient real part of $\mathcal V_w$ alone would also conjugate the trial and is not the correct operation for a complex trial. All bounds below apply to both terms. Formula (19) retains the explicit small factor $p^n$ in every power difference.

For $|z|\le R$ and the whole height interval, set

$$
D_n=\frac{t_+(1+P^n)}{1-P^nt_+^2},\quad
E_n=\frac{P^n(1+t_+^2)^2}{(1-P^nt_+^2)^2},\quad
V_n=\frac{E_nR}{1-D_nR},\quad Z_n=D_n+V_n.
\tag{20}
$$

The denominators are positive for $R=5/4$, since $D_n\le Y_+\le49/100$. The $n$th summand of (19) is bounded by

$$
V_n\sum_{\ell=1}^J|\nu_\ell|Z_n^{\ell-1}.
\tag{21}
$$

For an omitted factor tail $n>K_p$, put

$$
\alpha=P^{K_p+1},\quad \Omega=\frac{\alpha}{1-P},\quad
D_* =\frac{t_+(1+\alpha)}{1-\alpha t_+^2},
$$
$$
V_* =\frac{(1+t_+^2)^2R}{(1-\alpha t_+^2)^2(1-D_*R)},
\qquad Z_*=D_*+\alpha V_*.
$$

Its complete value on $|z|\le R$ is at most

$$
\boxed{\Omega V_*\sum_{\ell=1}^J|\nu_\ell|Z_*^{\ell-1}.}
\tag{22}
$$

For a positive moment trial and $Z_*<1$, the finite sum can be replaced by $1/(1-Z_*)$. Adding (21) for $n\le K_p$ to (22) gives a complete analytic bound $\mathcal M_R^{\rm vec}$ for (19). Its omitted output harmonics above $K$ then have circle value at most

$$
\boxed{\mathcal M_R^{\rm vec}\frac{R^{-(K+1)}}{1-R^{-1}}.}
\tag{23}
$$

No quadratic $p$-mode continuation is hidden in these bounds. The finite polynomial $h_w$ and the fixed degree-15 rank-one source contribute no output tail beyond their displayed degrees. Equations (17), (18), and (23), together with their complete source-tail estimates, therefore supply the analytic tail budget for the physical support source built from a finite moment trial.

## Scope of the data interface

The formulas apply at the actual imaginary reference height, before real automorphism transport or positive moment reweighting. They preserve the prescribed physical source and its phases. The positive recurrence controls coefficient evaluation; it is not a positivity assertion for the full complex kernel. The scalar, linear, and finite-trial output bounds include every omitted physical source and output mode explicitly.

Whether the fixed rational rank-one direction yields a uniform gap on the enlarged height range, and whether the resulting actual support rate is negative on the remaining middle profile, are separate finite certificate questions. Neither conclusion is inferred from the stable arithmetic identities alone.
