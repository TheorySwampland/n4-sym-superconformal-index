# Conditional periodic Schur source

Date: 2026-10-28. This is a tenth-batch exploration companion to [the signed-pressure route](cylindric-signed-pressure.md). **The fixed-field finite-rank index is exactly a periodic Schur gap. Its Gaussian average is an interacting signed return problem, whose complete growing-order remainder is not evaluated here.** The derivation retains every scalar mode and the canonical charge extraction. It supplies exact contour coefficients for the quantitative return estimate in the parent route.

## Source and scope

Write
\[
f_m=x^m+(1-x^m)h_m,
\qquad
h_m=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)},
\qquad pq=xuv,
\]
and set
\[
g_m=(1-x^m)h_m,
\qquad
v_m=\frac{h_m}{1-h_m}.
\]
The family of interest is
\[
x=ir,\quad r=e^{-\delta},\quad
u=v=it,\quad p=te^{-i\pi/4},\quad q=rte^{-i\pi/4},
\qquad t\in\{1/4,2/9\},
\]
with \(\delta=1/\log(N+e)\) in the all-rank application. The statements below first hold with finitely many Gaussian modes and extend to the complete source whenever the displayed analytic series converge. At this family the exponential mode envelope supplies that convergence.

Use independent standard complex Gaussians \(Z_m\), normalized by \(\mathbb E|Z_m|^2=1\), and the specializations
\[
a_m:=p_m(a)=\sqrt{m g_m}\,Z_m,
\qquad
b_m:=p_m(b)=\sqrt{m g_m}\,\overline{Z_m}.
\]
The same square root is used in both expressions, so \(a_mb_m=mg_m|Z_m|^2\); this is a complex bilinear source, not a positive Schur measure. Let
\[
V(z)=\sum_{m\ge1}\frac{a_mz^m+b_mz^{-m}}m,
\qquad
K=D_xT(e^V),\quad D_x(i,i)=x^i,\quad i\ge0,
\]
where \(T(\phi)_{ij}=\phi_{i-j}\). Let \(e_N(K)\) denote the coefficient of \(s^N\) in \(\det(1+sK)\).

## Exact finite-wall identity

For each fixed field,
\[
\boxed{
e_N(K)
=x^{N(N-1)/2}
\sum_{\substack{\lambda\subset\mu\\\ell(\mu)\le N}}
x^{|\lambda|}
s_{\mu/\lambda}(a)s_{\mu/\lambda}(b).
}
\tag{1}
\]
In particular, the wall applies to the outer partition \(\mu\), and cannot be removed when applying the stable Cauchy identity.

To prove (1), split \(V=V_++V_-\). The Hardy Toeplitz factorization in this orientation is
\[
T(e^V)=T(e^{V_-})T(e^{V_+}),
\]
with an upper triangular first factor and a lower triangular second factor. A principal minor indexed by
\[
I=\{\lambda_N,\lambda_{N-1}+1,\ldots,\lambda_1+N-1\}
\]
contributes \(x^{N(N-1)/2+|\lambda|}\). Cauchy–Binet expands its Toeplitz determinant over intermediate sets
\[
J=\{\mu_N,\mu_{N-1}+1,\ldots,\mu_1+N-1\}.
\]
The triangular minors vanish unless \(\lambda\subset\mu\), and Jacobi–Trudi identifies them with the two skew Schur factors in (1). Both partitions have at most \(N\) parts because both sets have exactly \(N\) elements.

The unrestricted periodic partition sum is
\[
\mathcal Z_\infty(x;a,b)
=\sum_{\lambda\subset\mu}x^{|\lambda|}
s_{\mu/\lambda}(a)s_{\mu/\lambda}(b)
=\frac1{(x;x)_\infty}
\exp\!\left[
\sum_{m\ge1}\frac{a_mb_m}{m(1-x^m)}
\right]
=\frac{e^{\sum_m h_m|Z_m|^2}}{(x;x)_\infty}.
\tag{2}
\]
This is the period-one instance of Borodin's periodic Schur process. Its free-fermion trace and the role of the charge-zero projector are given in [Betea–Bouttier, equation (4.1) and the subsequent Γ-elimination](https://arxiv.org/html/1807.09022v2#S4); the original process and normalization are in [Borodin, §1](https://arxiv.org/pdf/math/0601019).

Define the normalized fixed-field gap
\[
\mathcal G_N(x;a,b)
=\frac{\sum_{\lambda\subset\mu,\,\ell(\mu)\le N}
x^{|\lambda|}s_{\mu/\lambda}(a)s_{\mu/\lambda}(b)}
{\mathcal Z_\infty(x;a,b)}.
\tag{3}
\]
The quotient is a signed analytic gap functional. No probability inequality such as \(|\mathcal G_N|\le1\) is available for the present complex field.

## Canonical charge coefficient

Transposition makes the finite-length wall a right particle gap. Let \(\omega\) be the involution
\[
p_m(\omega a)=(-1)^{m-1}a_m,
\qquad
s_{\mu/\lambda}(a)=s_{\mu'/\lambda'}(\omega a).
\]
Then \(\ell(\mu)\le N\) is equivalent to \(\mu'_1\le N\), or to absence of Maya particles from
\[
L_N=\{N+1/2,N+3/2,\ldots\}.
\]
For an auxiliary charge fugacity \(c\), put
\[
\Theta(c;x)=\sum_{j\in\mathbb Z}c^j x^{j^2/2},
\]
using a fixed square root of \(x\), and define
\[
\mathcal F(z)=
\exp\!\left[
\sum_{m\ge1}\frac{(-1)^{m-1}(a_mz^m-b_mz^{-m})}
{m(1-x^m)}
\right],
\tag{4}
\]
\[
\kappa_c(z,w)=
\sum_{j\in\mathbb Z+1/2}
\frac{(z/w)^j}{1+(cx^j)^{-1}}.
\tag{5}
\]
The series in (5) converges for \(|xz|<|w|<|z|\). On the half-integer lattice, set
\[
\mathsf K_c(k,k')
=\oint\frac{dz}{2\pi iz}\oint\frac{dw}{2\pi iw}
z^{-k}w^{k'}\frac{\mathcal F(z)}{\mathcal F(w)}
\kappa_c(z,w).
\tag{6}
\]
The contours satisfy the preceding inequalities and lie in the common analyticity annulus of \(\mathcal F\). They may be fixed at \(|z|=e^{\delta/4}\), \(|w|=e^{-\delta/4}\) on the slow inward family.

The exact canonical formula is
\[
\boxed{
\mathcal G_N(x;a,b)
=[c^0]\,\Theta(c;x)
\det\bigl(1-\mathsf K_c\bigr)_{\ell^2(L_N)}.
}
\tag{7}
\]
The determinant is the charge-shifted gap; extracting \(c^0\) returns the original charge-zero process. Equations (4)–(6) specialize [Betea–Bouttier, Theorem 3.1 and equations (3.12), (4.7), (4.8)](https://arxiv.org/html/1807.09022v2#S3). Equation (7) follows by retaining the charge coefficient in their trace construction. A determinant with a fixed charge fugacity alone is not the canonical gap.

Charge extraction itself has a useful uniform scale. With \(|x|=e^{-\delta}\) and \(|c|=1\),
\[
|\Theta(c;x)|\le1+\sqrt{2\pi/\delta},
\qquad
|\Theta(c;x)|^{-1}
\le\exp\!\left(\frac{5\pi^2}{6\delta}\right).
\tag{8}
\]
The first bound compares a Gaussian sum with its integral. For the second, the Jacobi triple product gives
\[
|\Theta(c;x)|\ge
\prod_{m\ge1}(1-e^{-m\delta})
\prod_{m\ge1}(1-e^{-(m-1/2)\delta})^2.
\]
Use \(m-1/2\ge m/2\) and
\[
-\log\prod_{m\ge1}(1-e^{-am})
=\sum_{k\ge1}\frac1{k(e^{ak}-1)}
\le\frac{\pi^2}{6a}.
\]
At \(\delta=1/\log(N+e)\), both directions in (8) cost at most a power of \(N\). Thus shift mixing is not, by itself, a quadratic-pressure loss. A uniform bound for the signed determinant remains necessary.

## Exact return coefficient after the Gaussian tilt

Write
\[
S_N(q)=\sum_{k\in L_N}q^k
=\frac{q^{N+1/2}}{1-q}.
\]
The fixed-field Fredholm determinant in (7) has the expansion
\[
\det(1-\mathsf K_c)_{L_N}
=1+\sum_{n\ge1}\frac{(-1)^n}{n!}
\oint\prod_{i=1}^n
\left[
\frac{dz_i}{2\pi iz_i}\frac{dw_i}{2\pi iw_i}
S_N(w_i/z_i)
\right]
\det\!\left[\kappa_c(z_i,w_j)\right]_{i,j=1}^n
\prod_{i=1}^n\frac{\mathcal F(z_i)}{\mathcal F(w_i)}.
\tag{9}
\]
To see the factor \(1/n!\), apply Andréief twice to the lattice determinant. Summing over the particle positions gives \(\det[S_N(w_i/z_j)]\). Its permutation terms become identical after relabeling the \(z\) variables and using the alternating sign of the \(\kappa\) determinant. This cancels one of the two factorials from the double Andréief formula. Half-integer powers are taken consistently; the complete integrand is single-valued.

There is also an exact way to perform the charge extraction before estimating a fixed return order. Set \(\theta_x(q)=(q;x)_\infty(x/q;x)_\infty\). Frobenius's identity in the normalization (5) gives
\[
\begin{aligned}
\mathcal C_n(z,w)
&:=[c^0]\,\Theta(c;x)\det[\kappa_c(z_i,w_j)]\\
&=(x;x)_\infty^{2n}
\sqrt{\prod_{i=1}^n\frac{w_i}{z_i}}\,
\frac{
\prod_{i<j}\frac{w_j}{z_j}
\theta_x(z_j/z_i)\theta_x(w_i/w_j)}
{\prod_{i,j}\theta_x(w_j/z_i)}.
\end{aligned}
\tag{9a}
\]
Indeed, the grand-canonical determinant equals the second line times \(\Theta(c\prod_i z_i/w_i;x)/\Theta(c;x)\). Its constant charge coefficient is therefore exactly the second line. Formula (9a) is the meromorphic form of [Betea–Bouttier, equations (4.11)–(4.12)](https://arxiv.org/html/1807.09022v2#S4); converting their denominator factors with \(\theta_x(q^{-1})=-q^{-1}\theta_x(q)\) produces the displayed monomial. Thus (9) may be averaged and canonically projected by using \(\mathcal C_n\) directly. Keeping the \(c\) contour instead is sometimes more convenient for a bound.

Suppose \(\Re(1-h_m)>0\), and define the normalized signed Gaussian tilt
\[
\mathbb E_h[\Phi]
=\prod_m(1-h_m)
\mathbb E\left[e^{\sum_mh_m|Z_m|^2}\Phi\right].
\tag{10}
\]
For each fixed return order \(n\), let
\[
A_m=\sum_{i=1}^n(z_i^m-w_i^m),
\qquad
B_m=\sum_{i=1}^n(z_i^{-m}-w_i^{-m}).
\]
Completing the Gaussian square gives the exact identity
\[
\boxed{
\mathbb E_h\left[
\prod_{i=1}^n\frac{\mathcal F(z_i)}{\mathcal F(w_i)}
\right]
=\exp\!\left[
-\sum_{m\ge1}\frac{v_mA_mB_m}{m(1-x^m)}
\right].
}
\tag{11}
\]
The signs from \(\omega\) occur twice and cancel. Thus the averaged return coefficient is the integral in (9) with its final product replaced by (11), followed by the charge extraction \([c^0]\Theta(c;x)\). This is an interacting contour integral, not a free-fermion determinant after averaging.

The complete source has the elementary envelope
\[
v_m=
\frac{u^m+v^m-(uv)^m-p^m-q^m+(pq)^m}
{(1-u^m)(1-v^m)},
\]
\[
|v_m|
\le\frac{4t^m+2t^{2m}}{(1-t^m)^2}
\le8t^m,
\qquad t\le1/4.
\tag{12}
\]
Where the independent source-domain estimate \(|v_m|\le39/40\) is available, one may use the stronger envelope \(\min(39/40,8t^m)\). The contractive bound also implies \(\Re(1-h_m)>0\), since \(1-h_m=(1+v_m)^{-1}\).

Equation (11) and any finite sum of return orders are justified directly by Gaussian integration and complete-mode convergence on the stated contours. **Interchanging the tilted average with the entire infinite return sum requires additional uniform control.** The possible growth of the term \(A_mB_m\), quadratic in the return order, is precisely the part not removed by (12). The parent route estimates a growing but truncated range of return orders; this companion does not identify the remaining tail with zero.

The canonically projected integrand has a useful equivalent form. Expanding only the thermal products in (9a) gives
\[
\mathcal C_n(z,w)
=\det\!\left[
\frac{\sqrt{w_j/z_i}}{1-w_j/z_i}
\right]_{i,j=1}^n
\exp\!\left[
-\sum_{m\ge1}\frac{x^mA_mB_m}{m(1-x^m)}
\right].
\tag{12a}
\]
Together with (11), this means that the exact averaged canonical return integrand contains
\[
\det\!\left[
\frac{\sqrt{w_j/z_i}}{1-w_j/z_i}
\right]
\exp\!\left[
-\sum_{m\ge1}\frac{d_mA_mB_m}{m}
\right],
\qquad
d_m=\frac{x^m+v_m}{1-x^m}
=\frac{f_m}{1-f_m}.
\tag{12b}
\]
Thus canonical projection restores the full dual-mode interaction. No source mode disappears in passing to a periodic Schur process.

For normalization, if
\[
R_N=(x;x)_N\,
\mathbb E\!\left[
\sum_{\lambda\subset\mu,\,\ell(\mu)\le N}
x^{|\lambda|}s_{\mu/\lambda}(a)s_{\mu/\lambda}(b)
\right]
\]
is the U(N) generating function multiplied by \((x;x)_N\), before the SU scalar subtraction, then
\[
R_N=\frac{(x;x)_N}{(x;x)_\infty}
\prod_m(1-h_m)^{-1}\,
\mathbb E_h[\mathcal G_N].
\tag{13}
\]
Dividing by the stable bath factor gives exactly
\[
H_N=\frac{(x;x)_N}{(x;x)_\infty}\,
\mathbb E_h[\mathcal G_N].
\tag{14}
\]
For the original SU(N) normalization, define
\[
D_N(x)=\prod_{j=2}^N(1-x^j),\qquad
G=\sum_{m\ge1}\frac{g_m}{m},\qquad
Z=\prod_{m\ge1}(1-h_m)^{-1}.
\]
The exact relations are
\[
\boxed{
D_N(x)\,\mathcal I_N=e^{-G}R_N,
\qquad
H_N=\frac{R_N}{Z}
=\frac{e^G D_N(x)\mathcal I_N}{Z}.
}
\tag{14a}
\]
Here the scalar contribution \(\exp[-\sum_m x^m/m]=1-x\) has combined with \((x;x)_N\), while the regular SU singlet contributes \(e^{-G}\). Neither the wall nor the canonical charge coefficient absorbs that latter factor. For the auxiliary odd-source marker used in the parent route, the original scalar subtraction retains its unmarked physical \(G\).

## Four-step boundary product

The native pair function
\[
W_x(z)=\frac{F(z)}{F(xz)},\qquad
F(z)=\frac{(z;p,q)_\infty(uvz;p,q)_\infty}
{(uz;p,q)_\infty(vz;p,q)_\infty}
\]
has an exact boundary reduction on the physical family. For \(B(z)=(z;p,q)_\infty\),
\[
\frac{B(z)}{B(p^{-4}q^4z)}
=\frac{\prod_{k=0}^3(zq^k;p)_\infty}
{\prod_{j=1}^4(zp^{-j}q^4;q)_\infty}.
\tag{15}
\]
This follows by first shifting the \(q\) index by four, then shifting the \(p\) index by minus four. Apply (15) at \(z,uvz,uz,vz\), with the two denominator arguments inverted. Since \(x^4=(q/p)^4=r^4\), it gives an explicit four-strip expression for
\[
\prod_{a=0}^3W_x(x^az)=\frac{F(z)}{F(r^4z)}.
\tag{16}
\]
All double-lattice interior factors cancel. At \(r=1\), the boundary products cancel as well; at every strict inward point the four strips remain.

There is an all-mode upper estimate on the unit circle. Write
\[
F(z)=(1-z)G(z),\qquad
\log G(z)=\sum_{m\ge1}\frac{h_mz^m}{m}.
\]
The same numerator estimate as in (12) gives \(|h_m|\le8t^m\). For \(|z|=1\),
\[
\left|\frac{1-z}{1-r^4z}\right|
\le\frac2{1+r^4}\le e^{2\delta},
\]
and
\[
\left|\log\frac{G(z)}{G(r^4z)}\right|
\le\sum_m\frac{|h_m|(1-r^{4m})}{m}
\le4\delta\sum_m|h_m|
\le\frac{32}{3}\delta.
\]
Consequently,
\[
\boxed{
\left|\prod_{a=0}^3W_x(x^az)\right|
\le e^{38\delta/3}.
}
\tag{17}
\]
Its complete ordered-pair product at arbitrary rank is bounded by
\[
\exp\!\left[\frac{38}{3}\delta N(N-1)\right]
=\exp[o(N^2)]
\]
at the slow radius. This evaluates a fused four-sheet modulus. It does **not** estimate the unfused index: the quotient in (16) vanishes at \(z=1\), so there is no uniform inverse comparison, and the original finite-rank return has not been replaced by a product of independent fused pairs.

## Exact one-return sheet test

The four-sheet deck transformations are \(z\mapsto i^az\), \(w\mapsto i^bw\). They preserve the inward radial contours. They are distinct from the radial translations \(z\mapsto x^az\) in (16). A common deck transformation of every \(z_i,w_i\) leaves \(A_mB_m\) unchanged, so it cannot suppress the nonresonant source.

For one return, let \(q=w/z\). Equation (12b), including the spatial factor from (9), reduces exactly to
\[
\mathcal R_{N,1}
=-\oint\frac{dq}{2\pi iq}\,
\frac{q^{N+1}}{(1-q)^2}
\exp\!\left[
\sum_{m\ge1}\frac{d_m}{m}
(q^m+q^{-m}-2)
\right],
\qquad |q|=e^{-\delta/2}.
\tag{18}
\]
This includes the entire physical source and the finite-rank factor. Define
\[
\mathsf P_4\phi(q)=\frac14\sum_{j=0}^3\phi(i^jq).
\]
Independent sheet summation replaces the integrand in (18) by its exact \(\mathsf P_4\) projection. It retains all Laurent degrees divisible by four; the final contour still selects degree zero.

There is a bounded algebraic test of whether this projection could remove the nonresonant interaction identically. As a formal source diagnostic, mark the first mode by \(d\) and set the other dual modes to zero. This is not an approximation to the physical source in (18). For every integer \(k\ge1\),
\[
[d^k]\,
\mathsf P_4\!\left[
\frac{q^{N+1}}{(1-q)^2}
e^{d(q+q^{-1}-2)}
\right]
=\frac1{k!}\,
\mathsf P_4\!\left[
q^{N+1-k}(1-q)^{2k-2}
\right].
\tag{19}
\]
The identity uses \(q+q^{-1}-2=(1-q)^2/q\). In each congruence class of \(N\), at least one of the first three coefficients is nonzero:

| Rank class | Nonzero projected coefficient |
| --- | --- |
| \(N\equiv0\pmod4\) | \([d]=q^N\) |
| \(N\equiv1\pmod4\) | \([d^2]=q^{N-1}/2\) |
| \(N\equiv2\pmod4\) | \([d^3]=q^{N-2}(1+q^4)/6\) |
| \(N\equiv3\pmod4\) | \([d^2]=q^{N+1}/2\) |

Hence independent root labels do not remove the nonresonant integrand as a formal source identity, even after the Cauchy return factor is included. At the same time, the final canonical coefficient has a stronger finite-rank constraint:
\[
[q^0d^k]\,
\frac{q^{N+1}}{(1-q)^2}e^{d(q+q^{-1}-2)}
=0\quad(1\le k\le N),
\]
\[
[q^0d^{N+1}]\,
\frac{q^{N+1}}{(1-q)^2}e^{d(q+q^{-1}-2)}
=\frac1{(N+1)!}.
\tag{20}
\]
More generally, for \(k\ge N+1\) the coefficient equals
\[
\frac{(-1)^{k-N-1}}{k!}
\binom{2k-2}{k-N-1}.
\]
The nonzero entries in the table are therefore not low-order canonical returns. Equations (19)–(20) separate an exact sheet obstruction from the further cancellation imposed by the original finite-rank coefficient.

## Quadratic Hardy boundary

The corresponding transfer-operator obstruction is explicit and retains the inward radius. Let \(S\) be the unilateral shift on \(\ell^2(\mathbb Z_{\ge0})\), and let \(P_{<m}\) project onto levels \(0,\ldots,m-1\). Then
\[
S^{*m}S^m=1,\qquad
S^mS^{*m}=1-P_{<m}.
\]
For a marked single mode, put
\[
K_m=D_xe^{B S^{*m}}e^{A S^m},
\qquad
\sigma_4(y)=1+y+y^2+y^3.
\]
Moving the four dilation factors to the left gives
\[
K_m^4=D_{x^4}
\prod_{j=3,2,1,0}
e^{B x^{jm}S^{*m}}e^{A x^{-jm}S^m}.
\]
The mixed coefficient is exactly
\[
\boxed{
[AB]K_m^4
=D_{x^4}\left\{
\sigma_4(x^m)\sigma_4(x^{-m})\,1
-\left(3x^{-m}+2x^{-2m}+x^{-3m}\right)P_{<m}
\right\}.
}
\tag{21}
\]
To obtain (21), the four same-factor choices contribute \(4\,1\). For a pair of factors at separation \(d\), there are \(4-d\) choices; their two orders contribute \(x^{dm}\,1\) and \(x^{-dm}(1-P_{<m})\). The scalar terms sum to \(\sigma_4(x^m)\sigma_4(x^{-m})\).

For \(4\nmid m\), the bulk term vanishes as \(x\to i\), while the boundary term generally remains. For example, when \(m=1\),
\[
[AB]K_1^4\longrightarrow(2+2i)P_{<1}.
\tag{22}
\]
This is precisely the term absent in the bilateral shift algebra. It cannot be deleted when the transfer acts on the Hardy space that implements finite rank.

The physical Gaussian contraction makes the complete quadratic boundary term equally explicit. Use \(A=a_m/m\), \(B=b_m/m\). Then
\[
\mathbb E_h[AB]=\frac{(1-x^m)v_m}{m}.
\]
At each nonresonant root mode,
\[
-\left(3x^{-m}+2x^{-2m}+x^{-3m}\right)
\frac{(1-x^m)v_m}{m}
\longrightarrow\frac{4v_m^{(0)}}m,
\tag{23}
\]
where \(v_m^{(0)}\) is the physical limit at \(r=1\). Resonant boundary terms \(4\mid m\) tend to zero. Consequently the boundary part of the complete Gaussian quadratic Taylor coefficient converges to
\[
\boxed{
\mathcal B^{(2)}_0
=4\sum_{\substack{m\ge1\\4\nmid m}}
\frac{v_m^{(0)}}mP_{<m},
\qquad
\|\mathcal B^{(2)}_0\|_1
\le4\sum_{m\ge1}|v_m^{(0)}|<\infty.
}
\tag{24}
\]
For example, complete-mode convergence of this boundary part is uniform for \(0<\delta\le1/4\), by (12) and \(t e^{3/4}<1\). This range contains every sufficiently large rank on the slow-radius family. Finite-mode algebra (21) is exact at every strict inward radius.

The operator in (24) is nonzero at both specified values of \(t\). The difference of its diagonal entries at levels zero and one is \(4v_1^{(0)}\), and the numerator of \(v_1^{(0)}\) has real part
\[
t(t-\sqrt2)<0.
\]
Thus no source-uniform four-sheet identity can replace the Hardy transfer by its resonant bilateral symbol without an additional boundary factor. This is a statement about the quadratic Taylor coefficient in a source marker. It does not evaluate the nonlinear operator at full marker one, and it does not imply a positive quadratic pressure. The resonant bulk term is also not discarded in taking this boundary limit.

## Literature boundary

The exact Fermi-gas evaluation of the N=4 **Schur specialization** uses a one-nome elliptic Cauchy identity and a translationally invariant free gas; see [Bourdier–Drukker–Felix, equations (1)–(7)](https://arxiv.org/pdf/1507.08659). The present unrestricted index retains the two-nome source and the Gaussian average in (11). The Schur-limit result therefore supplies the determinant mechanism, not an evaluated amplitude on this quarter-root family.

Periodic Macdonald processes also admit free-field trace formulas and explicit stable partition functions; [Koshida, arXiv:2001.04607](https://arxiv.org/abs/2001.04607) develops that extension. Here the finite Macdonald section is already handled by the Baxter route. The conditional periodic Schur representation above is a different exact interface: it exposes a finite-wall gap before the Gaussian average, and locates the remaining difficulty in the averaged high-return tail.

No original four-charge coefficient window, full unstable amplitude, or universal entropy equality is evaluated in this companion.
