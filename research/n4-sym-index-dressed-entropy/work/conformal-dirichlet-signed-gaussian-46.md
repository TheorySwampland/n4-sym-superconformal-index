# Exact signed Gaussian contraction of the conformal-center action

Date: 2026-10-25. Batch 46, baseline `91b79cd`. The exploration entry was reread in full. The complex Dirichlet composition matrix of [global center transport](one-nome-global-center-transport-45.md) has exact bilinear orthogonality. Although the unweighted composition operator is unbounded for every nonreal center parameter, the physical quadratic kernel and its inverse correction are holomorphic trace-class operators throughout the nesting domain. Their Fredholm determinant is exactly preserved. After removal of the centered first mode, the complete Gaussian action reduces to one scalar analytic function $a(c)$.

This yields an explicitly evaluable signed Gaussian benchmark, including the coarea polynomial. Its radial density is an exact derivative, so its center integral truncated at any fixed $r_0<1$ equals one plus an explicitly bounded exponentially small endpoint term. It also exposes a precise obstruction to replacing the actual centered-shape integral by that benchmark: its full center integral diverges at every fixed rank, whereas the actual transported integral is absolutely convergent. Independently, the first finite-rank Haar defect already occurs at bath degree $N+1$ and survives both cutoffs in the retained family with bath degree below $72N^2$. No additional computation or review rerun was used for the identities and obstructions below. The new derivation awaits separate review.

## Complex Dirichlet identity

For $|c|<1$, let

$$
M_c(z)=\frac{z+c}{1+cz},\qquad
M_c(z)^m=c^m+\sum_{k\ge1}C_{mk}(c)z^k,
\qquad
U_{mk}(c)=\sqrt{\frac{k}{m}}C_{mk}(c).
\tag{1}
$$

Every sum in the following identities converges for each fixed pair of external indices:

$$
\boxed{
\sum_{m\ge1}\frac{C_{mk}(c)C_{ml}(c)}m=\frac{\delta_{kl}}k,
\qquad
\sum_{k\ge1}kC_{mk}(c)C_{nk}(c)=m\delta_{mn}.
}
\tag{2}
$$

Equivalently,

$$
U(c)^{\mathsf T}U(c)=U(c)U(c)^{\mathsf T}=I,
\qquad U(c)^{\mathsf T}=U(-c),
\tag{3}
$$

as entrywise identities. The transpose is bilinear; no complex conjugation is present.

For the first identity, the Möbius relation

$$
1-M_c(z)M_c(w)
=\frac{(1-c^2)(1-zw)}{(1+cz)(1+cw)}
$$

gives, near $z=w=0$,

$$
\sum_{m\ge1}\frac{[M_c(z)^m-c^m][M_c(w)^m-c^m]}m
=-\log(1-zw).
\tag{4}
$$

Taking coefficients proves the first part of (2). For real $c$, composition by $M_c$ preserves the Dirichlet integral and has inverse composition by $M_{-c}$, modulo constants. Hence both identities in (2) and the transpose relation in (3) hold there. At fixed external indices their defining sums converge locally uniformly for $|c|<1$: fixed-row coefficients decay geometrically in the column index, and fixed-column coefficients grow at most polynomially in the row index times $|c|^m$ on compact sets away from zero. The value at zero is obtained directly from (1). Analytic continuation therefore proves (2)--(3) throughout the disk.

These identities do not make $U(c)$ a bounded orthogonal operator on $\ell^2$ when $c$ is nonreal. With the Dirichlet basis $z^m/\sqrt m$,

$$
\sum_{k\ge1}|U_{mk}(c)|^2
=\frac m\pi\int_{M_c(\mathbb D)}|z|^{2m-2}\,dA(z).
\tag{5}
$$

For nonreal $c$, the image disk extends outside the unit disk. It contains a positive-area region on which $|z|\ge r_0>1$, so the right side is bounded below by a positive constant times $m r_0^{2m-2}$. Thus $U(c)$ is unbounded, and arbitrary Hilbert-space products cannot be inferred from the entrywise equations (3).

## Physical trace-class continuation and inverse

Keep the physical parameters of the global transport note:

$$
p=e^{-13/170-5\pi i/102},\quad q=p^{50},\quad
\xi=ie^{-13/10},\quad \xi^3=pq,
$$
$$
f_m=1-\frac{(1-\xi^m)^3}{(1-p^m)(1-q^m)},
\qquad C_*=\prod_{m\ge1}(1-f_m)\ne0.
\tag{6}
$$

Write

$$
y(c)=\frac{2\operatorname{Im}c}{1-|c|^2},\qquad
Y_* =\frac{\sinh(13/340)}{\sin(5\pi/204)}.
$$

Use the connected nesting domain

$$
\Omega=\left\{c:|c|<1,\quad
|y(c)|<\min\bigl(Y_*,\sinh(13/20)\bigr)\right\}.
\tag{7}
$$

It contains the real interval $(-1,1)$ and the whole height-$49/100$ center profile. The physical kernel from the transported action is

$$
Q_{kl}(c)=\sqrt{kl}\,K_{kl}(c)
=\sum_{m\ge1} f_m U_{mk}(c)U_{ml}(c),
\qquad k,l\ge1.
\tag{8}
$$

This coefficient formula defines a holomorphic trace-class operator on $\ell^2$ throughout $\Omega$. To see the operator statement, use the physical factor product before expanding in the shape variables. Nesting gives a holomorphic logarithm for each factor $1-A M_c(z)M_c(w)$ on a bidisk slightly larger than the closed unit bidisk. The physical factor sum converges there locally uniformly in $c$. Its mixed coefficients are $K_{kl}$. On a compact neighborhood of any $c\in\Omega$, some $R_c>1$ and $B_c<\infty$ therefore satisfy

$$
|Q_{kl}(c)|\le B_c\sqrt{kl}\,R_c^{-k-l}.
\tag{9}
$$

The sum of these absolute values is finite, which proves trace class by the rank-one matrix expansion and also proves local trace-norm holomorphy. This argument uses the product continuation rather than an unbounded factorization involving $U(c)$.

The inverse correction has the same property. Put

$$
h_m=\frac1{1-f_m}-1
=\frac{(1-p^m)(1-q^m)}{(1-\xi^m)^3}-1,
\qquad
H_{kl}(c)=\sum_{m\ge1}h_mU_{mk}(c)U_{ml}(c).
\tag{10}
$$

Its logarithmic generating kernel is a locally normally convergent combination of nested logarithms. Indeed, with $b_n=\binom{n+2}{2}$,

$$
\begin{aligned}
h_m={}&-p^m-q^m+(pq)^m\\
&+\sum_{n\ge1}b_n\left[
\xi^{nm}-(p\xi^n)^m-(q\xi^n)^m+(pq\xi^n)^m
\right].
\end{aligned}
\tag{11}
$$

The factors at $p,q,pq$ satisfy the vector nesting condition, and every factor in the sum satisfies the strict radial condition because its modulus is at most $|\xi|^n$. The quadratic growth of $b_n$ is dominated by this geometric decay. Consequently $H$ obeys an estimate of the form (9) and is holomorphic trace class on $\Omega$.

For real $c$, bounded Dirichlet composition and (3) give the determinant and inverse directly. Trace-class analytic continuation then gives the actual operator identities

$$
\boxed{
\det(I-Q(c))=C_*,\qquad
(I-Q(c))^{-1}=I+H(c),\qquad c\in\Omega.
}
\tag{12}
$$

For the inverse, continue the two products $(I-Q)(I+H)=I$ and $(I+H)(I-Q)=I$ from the real interval. Thus (12) does not presume that the unbounded factors in (8) can be multiplied as bounded operators. In particular, the full physical Gaussian determinant has no zero anywhere in $\Omega$, even when the Hermitian part of $Q$ has an eigenvalue above one.

## Centered determinant and scalar action

Let $\mathcal R=\{2,3,\ldots\}$ and put $B=I-Q$. Define the scalar

$$
\boxed{
a(c)=(B^{-1})_{11}
=(1-c^2)^2\sum_{m\ge1}\frac{m c^{2m-2}}{1-f_m}.
}
\tag{13}
$$

The sum converges for every $|c|<1$. Its particularly useful form is

$$
a(c)=1+(1-c^2)^2\sum_{m\ge1}m h_m c^{2m-2}.
\tag{14}
$$

Since $h_m$ decays geometrically, the last sum extends to a neighborhood of $c=1$. An alternative rapidly convergent explicit expression follows from (11):

$$
\begin{aligned}
a(c)=(1-c^2)^2\sum_{n\ge0}b_n\bigg[
&\frac{\xi^n}{(1-\xi^n c^2)^2}
-\frac{p\xi^n}{(1-p\xi^n c^2)^2}\\
&-\frac{q\xi^n}{(1-q\xi^n c^2)^2}
+\frac{pq\xi^n}{(1-pq\xi^n c^2)^2}
\bigg].
\end{aligned}
\tag{15}
$$

The Fredholm minor formula gives

$$
\boxed{\det B_{\mathcal R\mathcal R}=C_*a(c).}
\tag{16}
$$

Where $a(c)\ne0$, the centered block is invertible and its Schur complement satisfies

$$
B_{11}-B_{1\mathcal R}B_{\mathcal R\mathcal R}^{-1}B_{\mathcal R1}
=a(c)^{-1}.
\tag{17}
$$

The complete linear term of the transported action also simplifies exactly. Using the functions $S,L_k$ from the global transport note, set

$$
t_k=\sqrt k\,L_k(c),\qquad w_k=\frac{(-c)^k}{\sqrt k}.
$$

Then, as $\ell^2$ identities on $\Omega$,

$$
\boxed{t=Bw,\qquad S=-w^{\mathsf T}Bw.}
\tag{18}
$$

For a direct derivation, put $v_m=c^m/\sqrt m$. Equation (4) with one argument specialized to zero, or the identity $1-cM_c(z)=(1-c^2)/(1+cz)$, gives $U^{\mathsf T}v=-w$. On the real interval, the definitions then give $t=-U^{\mathsf T}\operatorname{diag}(1-f_m)v=Bw$ and $S=-v^{\mathsf T}\operatorname{diag}(1-f_m)v=-w^{\mathsf T}Bw$. All terms are holomorphic $\ell^2$ expressions on $\Omega$, so the equalities continue there.

Completing the centered quadratic form now yields

$$
\boxed{
S+t_{\mathcal R}^{\mathsf T}B_{\mathcal R\mathcal R}^{-1}t_{\mathcal R}
=-\frac{c^2}{a(c)}.
}
\tag{19}
$$

This retains the full complex action. It is stronger than a bound on the Hermitian part of $Q$.

## Explicit signed Gaussian benchmark

Let $\mathcal G_c$ denote the centered Gaussian contraction in the variables $X_k=P_k/\sqrt k$, $k\ge2$, with standard independent complex Gaussian covariance before inserting $Q$. When the real quadratic part is stable, this is the ordinary convergent Gaussian integral. Elsewhere, the following expression defines its analytic continuation from that convergent region. It is unambiguous wherever $a(c)\ne0$:

$$
\begin{aligned}
\Gamma_N(c)
&:=C_*(1-c^2)^{-2}e^{N^2S(c)}
\mathcal G_c\left[
e^{N t_{\mathcal R}^{\mathsf T}(X+\overline X)+\overline X^{\mathsf T}Q_{\mathcal R\mathcal R}X}
\right]\\
&=\boxed{\frac{1}{(1-c^2)^2a(c)}
\exp\left[-\frac{N^2c^2}{a(c)}\right].}
\end{aligned}
\tag{20}
$$

Here the first line specifies the formal observable; $\mathcal G_c$ uses the standard Gaussian base measure and the displayed quadratic insertion. Finite-dimensional Gaussian contractions converge to (20) on stable compact subsets, and the Fredholm determinant and inverse above give its continued value. The physical normalization $C_*$ has cancelled exactly. Formula (20) is a scalar, directly evaluable signed contraction of the full transformed action.

If a profile $c(r)=r e^{i\psi(r)}$ has bounds $|a(c(r))|\ge a_0>0$ and $\operatorname{Re}(e^{2i\psi(r)}/a(c(r)))\ge\gamma>0$, then its Gaussian benchmark obeys

$$
|\Gamma_N(c(r))|
\le\frac{1}{a_0|1-c(r)^2|^2}e^{-\gamma N^2r^2}.
\tag{21}
$$

This implication concerns the Gaussian benchmark. The actual centered-shape measure is not replaced by a Gaussian in (21).

The separate [complete-profile certificate](centered-gaussian-profile-46.md) proves $a_0=1/8$ and $\gamma=4/5$ for the actual height-$49/100$ profile. Consequently its physical signed Gaussian contraction satisfies

$$
\boxed{
|\Gamma_N(c(r))|\le\frac{8}{|1-c(r)^2|^2}e^{-4N^2r^2/5},
\qquad 0\le r<1.
}
\tag{21a}
$$

That interval computation includes all physical modes through an analytic tail enclosure. It is separate from the analytic identities proved here.

The coarea polynomial can also be contracted exactly. Write

$$
J=B^{-1},\qquad e(c)=J_{21},\qquad b(c)=J_{22},
$$
$$
\nu_2(c)=\frac{c^2}{\sqrt2}+\frac{c\,e(c)}{a(c)},
\qquad V_{22}(c)=b(c)-\frac{e(c)^2}{a(c)}.
\tag{22}
$$

The conditional Gaussian mean of $X_2$ is $N\nu_2$, and its bilinear covariance is $V_{22}$. The coefficient formula in (1) also gives the useful scalar relation

$$
e(c)=\frac{1-c^2}{2\sqrt2}\,a'(c).
\tag{23}
$$

Since $|P_2|^2=2X_2\overline X_2$, insertion of the exact algebraic coarea factor $N^2-|P_2|^2$ multiplies (20) by

$$
N^2(1-2\nu_2(c)^2)-2V_{22}(c).
\tag{24}
$$

If the centered delta function is included in the standard full Gaussian measure, it adds the density $1/\pi$ of $X_1$ at zero. Thus the complete normalized Gaussian coarea benchmark is

$$
\boxed{
\Gamma_N^{\mathrm{coarea}}(c)
=\frac{N^2(1-2\nu_2(c)^2)-2V_{22}(c)}{\pi}\,\Gamma_N(c).
}
\tag{25}
$$

This is an exact Gaussian identity, not an approximation theorem for the actual positive coarea measure.

## Exact truncated Gaussian center integral

The coarea polynomial and center Jacobian turn (25) into an exact derivative. To distinguish the square of the center from the radial probe, set $z=c^2$ and write $\mathfrak a(z)=a(c)$. Define

$$
F(z)=\frac{z}{\mathfrak a(z)},\qquad
\mathfrak h(z)=\frac{1+z}{1-z}+z\frac{\mathfrak a'(z)}{\mathfrak a(z)},
\tag{25a}
$$

where these derivatives are with respect to $z$. Equations (22)--(23) give

$$
\begin{aligned}
\nu_2&=\frac z{\sqrt2}
\left[1+(1-z)\frac{\mathfrak a'}{\mathfrak a}\right],\\
V_{22}&=\mathfrak a+
\frac{(1-z)^2}{2}(\mathfrak a'+z\mathfrak a'')
-\frac{z(1-z)^2\mathfrak a'^2}{2\mathfrak a}.
\end{aligned}
\tag{25b}
$$

For the covariance formula, put $T(z)=\mathfrak a(z)/(1-z)^2$ in the defining series for $J_{22}$. The coefficient of $w^2$ in $M_c(w)^m$ gives

$$
J_{22}=\frac{(1-z)^4}{2}(zT''+T')
-2z(1-z)^3T'+2z(1-z)^2T
=\mathfrak a+\frac{(1-z)^2}{2}(\mathfrak a'+z\mathfrak a'').
$$

Subtracting $J_{21}^2/\mathfrak a$ gives (25b). Direct differentiation now proves

$$
\boxed{
1-2\nu_2^2=(1-z)^2\mathfrak a F'\mathfrak h,
\qquad
2V_{22}=(1-z)^2\mathfrak a\mathfrak h'.
}
\tag{25c}
$$

The common-rotation integral of the center Jacobian is $\pi\,dz$, because

$$
\frac{dz}{dr}=2r e^{2i\psi(r)}(1+ir\psi'(r)).
$$

Its factor $\pi$ cancels the centered Gaussian delta density $1/\pi$ in (25). Hence the complete normalized Gaussian radial density is exactly

$$
\boxed{
\bigl[N^2F'(z)\mathfrak h(z)-\mathfrak h'(z)\bigr]
e^{-N^2F(z)}\,dz
=-d\left[\mathfrak h(z)e^{-N^2F(z)}\right].
}
\tag{25d}
$$

Let $\mathfrak I_N^{\mathrm G}(r_0)$ denote the center integral of (25), including its full Jacobian and common rotation, over $0\le r\le r_0<1$ on the actual profile. The scalar certificate guarantees $\mathfrak a\ne0$ along this path. Since $F(0)=0$ and $\mathfrak h(0)=1$, equation (25d) gives the complete signed value

$$
\boxed{
\mathfrak I_N^{\mathrm G}(r_0)
=1-\mathfrak h(c(r_0)^2)
\exp\left[-N^2\frac{c(r_0)^2}{a(c(r_0))}\right].
}
\tag{25e}
$$

In particular, for every fixed $0<r_0<1$, the complete-profile certificate proves the evaluable signed bound

$$
\boxed{
|\mathfrak I_N^{\mathrm G}(r_0)-1|
\le|\mathfrak h(c(r_0)^2)|e^{-4N^2r_0^2/5}.
}
\tag{25f}
$$

The prefactor is independent of $N$ at fixed $r_0$. Both the Gaussian shape integral and the compact center integral have therefore been contracted explicitly. No bound on the actual Haar-to-Gaussian difference is used or implied by (25e)--(25f).

## Fixed-rank boundary obstruction

For the actual global profile with height $Y>0$, write $\delta=1-r$. Its boundary behavior is

$$
\psi(r)=Y\delta+O(\delta^2),\qquad
c(r)=1-(1-iY)\delta+O(\delta^2),
$$
$$
1-c(r)^2=2(1-iY)\delta+O(\delta^2),\qquad
r e^{2i\psi(r)}(1+ir\psi'(r))\longrightarrow1-iY.
\tag{26}
$$

Equation (14) and the geometric decay of $h_m$ imply

$$
a(c)=1+O((1-c^2)^2),\qquad
e(c)=O((1-c^2)^2),\qquad b(c)=1+O((1-c^2)^2).
\tag{27}
$$

For $b$, use (10) with fixed indices $2,2$; each $U_{m2}$ has a factor $1-c^2$, and the geometric $h_m$ controls the remaining polynomial in $m$ near $c=1$. Consequently

$$
\nu_2(c)\to\frac1{\sqrt2},\qquad V_{22}(c)\to1,
\qquad
N^2(1-2\nu_2(c)^2)-2V_{22}(c)\to-2
\tag{28}
$$

at every fixed rank. The Gaussian coarea factor therefore does not cancel the boundary pole. Combining (20), (25), and the center Jacobian in (26), and integrating the common rotation over $0\le\varphi\le2\pi$, gives the nonzero asymptotic

$$
\boxed{
2\pi r e^{2i\psi(r)}(1+ir\psi'(r))
\Gamma_N^{\mathrm{coarea}}(c(r))
\sim-\frac{e^{-N^2}}{(1-iY)(1-r)^2}
\qquad(r\uparrow1).
}
\tag{29}
$$

Thus the full improper Gaussian center integral diverges, both in absolute value and as a signed integral, for every fixed $N$. The phase has a nonzero limit, so there is no oscillatory interpretation that makes this ordinary endpoint limit converge. The version without the coarea polynomial has the same nonintegrable order.

In contrast, the exact transported Haar integral for $N\ge3$ is absolutely convergent by the positive shape normalization and cap argument in batch 45. The moment constraints of its centered-shape measure are therefore essential at the boundary. In particular, even uniform nonvanishing of $a(c)$ and a strictly decreasing Gaussian quadratic action do not supply the global Haar bound. The factor $e^{-N^2}$ in (29) does not remove a fixed-rank boundary divergence; exchanging the rank limit with the boundary limit would require a separate estimate.

The separate batch-46 [actual boundary estimate](one-nome-center-boundary-suppression-46.md) now supplies that missing estimate for the true outer center region. For $N\ge6$, its undeformed CUE center obeys $\mathbb P(|\mathrm{center}|>1-\delta)\le e^{3N^2}\delta^{N^2/12}$. The global complex comparison then bounds the full physical outer-center total variation by $\exp[N^2(A+\log\delta/12)]$ with a fixed finite source constant $A$. A sufficiently small fixed $\delta$ makes this contribution smaller than any prescribed $e^{-\eta N^2}$. Thus (29) obstructs a global Gaussian replacement; it does not obstruct removal of the actual boundary region by the separate Haar estimate. The remaining Gaussian comparison can be restricted to a compact range of center radii.

## The defect lies inside the retained finite family

The [bath-degree exclusion](frozen-first-mode-degree-exclusion-45.md) retains the canonical blocks $0\le d<72N^2$, each with the unchanged native cutoff $348N^2$, and keeps the physical first mode exact. Exact center transport applies to that finite insertion as well as to the complete source. It preserves their established error as an error of the full period. It does not make the centered-shape measure Gaussian or give a pointwise Gaussian error for each center parameter.

There is an exact finite-degree way to see the missing Haar information. Set the independent first-mode source to zero for this coefficient comparison and use the canonical bath block

$$
Q_d(p;U)=\sum_{\substack{\nu\vdash d\\m_1(\nu)=0}}
\frac{f_\nu(p)}{z_\nu}\,p_\nu(U)p_\nu(U^{-1}).
\tag{30}
$$

At degree $d=N+1$, finite-rank Schur orthogonality omits exactly the partition $(1^{N+1})$. Its symmetric-group character has square one on every cycle type. Hence

$$
\int_{U(N)}p_\nu(U)p_\nu(U^{-1})\,dU=z_\nu-1,
\qquad \nu\vdash N+1,
\tag{31}
$$

whereas independent Gaussian traces with variance $k$ have expectation $z_\nu$. It follows that

$$
\boxed{
\int Q_{N+1}(p;U)\,dU-\mathbb E_{\mathrm G}Q_{N+1}(p)
=-[u^{N+1}]\exp\left(\sum_{k\ge2}\frac{f_k(p)u^k}{k}\right).
}
\tag{32}
$$

On the actual native curve $f_k(p)=-p^k+O(p^{k+1})$. For $d=N+1\ge2$, the native leading term of the right side is obtained from $(1-pu)e^{pu}$:

$$
\boxed{
\int Q_d\,dU-\mathbb E_{\mathrm G}Q_d
=\frac{d-1}{d!}p^d+O(p^{d+1}),\qquad d=N+1.
}
\tag{33}
$$

Multiplication by $C(p)=1+O(p)$ preserves this nonzero leading coefficient. Its degree is below both retained cutoffs, so the defect survives the native Taylor operation and the removal of high bath degrees. It is also a coefficient of the entire frozen-first-mode family at $g=0$; keeping $e^{g|p_1|^2}$ exact does not turn the Haar functional into the Gaussian functional. Equation (33) is a coefficient obstruction, not a lower bound on their difference at the physical nome, where further cancellations remain possible.

The signed determinant identity (12), centered action (19), and scalar contraction (20) retain the physical phases exactly, and (21a) bounds the actual-source Gaussian benchmark. With the true boundary region separately suppressed, transfer to the finite-rank endpoint still requires control of the constrained centered Haar functional on the remaining compact center region. Neither complex Dirichlet orthogonality nor the reduction to bath degree below $72N^2$ supplies that estimate.
