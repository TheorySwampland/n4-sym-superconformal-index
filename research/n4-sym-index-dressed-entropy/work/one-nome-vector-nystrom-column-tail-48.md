# Vector-column tail for the macroscopic Nyström bound

Date: 2026-10-27. At the actual complete center profile with $r=7/10$, the first $24$ full vector-family columns can be truncated after row $192$ with the outward bounds

$$
\boxed{
\varepsilon_{F,\mathrm{geometry}}<8.857550\times10^{-6},
\qquad
\varepsilon_{B_{PP},\mathrm{omitted}}<7.636192\times10^{-7}.
}
\tag{1}
$$

The first error compares the complete columns, including every $p^n$, with the first $192$ rows computed from $1\le n\le220$. The second controls the omitted physical factors in their $24\times24$ principal block. Finite-matrix numerical input errors must be added separately.

The calculation uses exact profile data in Arb at 256-bit precision. It is a point certificate, not a radial-interval or pressure certificate. The code is [one-nome-vector-column-tail-certificate-48.py](one-nome-vector-column-tail-certificate-48.py); [its output](one-nome-vector-column-tail-certificate-48.json) records every Cauchy radius and factor-column bound. Only scalar disk moments were evaluated, on one thread. No matrix solver or particle-rank calculation was run on this branch, and the worker has exited.

## Positive vector remainder

Use the full Dirichlet basis, including mode one. For the actual center $c$, define

$$
M_c(u)=\frac{u+c}{1+cu},\qquad
T_A(u)=M_{-c}(A M_c(u))
=-d_A+\frac{t_Au}{1+d_Au},
$$
$$
d_A=\frac{c(1-A)}{1-Ac^2},\qquad
t_A=\frac{A(1-c^2)^2}{(1-Ac^2)^2}.
\tag{2}
$$

The normalized Dirichlet composition matrix is

$$
(\mathsf D_A)_{kl}
=\sqrt{\frac{k}{l}}[u^k]T_A(u)^l,
\qquad k,l\ge1.
\tag{3}
$$

At the nested physical center, $T_p$ is a strict disk self-map and $\mathsf D_p$ is a strict contraction. Composition modulo constants gives $\mathsf D_{p^n}=\mathsf D_p^n$. Thus the complete $p$-vector quadratic operator is

$$
\mathsf V_p=-\sum_{n\ge1}\mathsf D_{p^n}
=-\mathsf D_p(I-\mathsf D_p)^{-1}.
$$

Consequently

$$
\boxed{
B:=\tfrac12I-\operatorname{Re}\mathsf V_p
=\tfrac12(I-\mathsf D_p^*)^{-1}
(I-\mathsf D_p^*\mathsf D_p)(I-\mathsf D_p)^{-1}\ge0.
}
\tag{4}
$$

Let $P$ embed the first $M$ full modes, $L=P^*BP$, and $F=BP$. The positive Schur-complement identity gives

$$
B\ge FL^{-1}F^*.
\tag{5}
$$

The finite principal block is positive definite here; its numerical conditioning must still be enclosed in any use of (5). The present result supplies the missing full-row control of $F$.

## Exact weighted column norm

Fix one physical factor $A$ and one column $l$. For any real

$$
1<R<|d_A|^{-1},
$$

the map $T_A$ is holomorphic and univalent on $|u|<R$. Its image is the disk with center and radius

$$
z_R=-d_A-\frac{R^2t_A\overline d_A}{1-R^2|d_A|^2},
\qquad
s_R=\frac{R|t_A|}{1-R^2|d_A|^2}.
\tag{6}
$$

Apply the Dirichlet area formula to $T_A(u)^l$. It gives the exact identity

$$
\sum_{k\ge1}|(\mathsf D_A)_{kl}|^2R^{2k}
=\frac l\pi\int_{|z-z_R|<s_R}|z|^{2l-2}\,d^2z
$$
$$
\hspace{10mm}=
l\sum_{j=0}^{l-1}
\binom{l-1}{j}^2
\frac{|z_R|^{2(l-1-j)}s_R^{2j+2}}{j+1}.
\tag{7}
$$

The disk moment follows by expanding around its center and integrating the angular variable; only equal holomorphic and antiholomorphic powers survive. Since $R^{2k}\ge R^{2J+2}$ when $k>J$,

$$
\boxed{
\|(I-P_J)\mathsf D_Ae_l\|
\le b_{A,l}(J;R):=
R^{-J-1}
\left[
l\sum_{j=0}^{l-1}
\binom{l-1}{j}^2
\frac{|z_R|^{2(l-1-j)}s_R^{2j+2}}{j+1}
\right]^{1/2}.
}
\tag{8}
$$

This is geometric in $J$ at each fixed column. Crucially, $s_R=O(|A|)$ as $A\to0$, so (8) retains the small physical-factor weight. A bound on the supremum of $T_A^l$ without removing its constant coefficient would lose that property.

The Cauchy contour is applied to the exact rational map $T_A$. It may extend beyond the pole radius of the separate map $M_c$ because that apparent pole has canceled in the composition (2). No original source Fourier series is being evaluated outside its convergence domain.

A simpler, usually weaker, bound follows by applying Cauchy to the derivative. With

$$
Q_A(R)=|z_R|+s_R,\qquad
D_A(R)=\frac{|t_A|}{(1-|d_A|R)^2},
$$

one obtains

$$
\|(I-P_J)\mathsf D_Ae_l\|
\le
\frac{\sqrt l\,Q_A(R)^{l-1}D_A(R)R^{-J}}
{\sqrt{(J+1)(1-R^{-2})}}.
\tag{9}
$$

The certificate uses the sharper exact-area bound (8).

## Complete retained-family row tail

For $J\ge M$, the identity part of $F$ has no rows above $J$. With physical cutoff $N_p$, triangle inequality in each column and then the Frobenius bound give

$$
\left\|(I-P_J)\sum_{n=1}^{N_p}
\operatorname{Re}\mathsf D_{p^n}P\right\|
\le
\left\{
\sum_{l=1}^M
\left[\sum_{n=1}^{N_p}b_{p^n,l}(J;R_{n,l})\right]^2
\right\}^{1/2}.
\tag{10}
$$

Any admissible radii $R_{n,l}>1$ give a valid bound. The script selects a radius from a small floating candidate set, then converts the selected decimal radius to Arb and checks its admissibility. The complete disk moment is subsequently evaluated outward. The radius search is therefore only a choice of contour; its floating estimates do not enter the certified inequality.

At the exact point specified below, $J=192$, $M=24$, and $N_p=220$, (10) gives

$$
\boxed{\varepsilon_{\rm row}<8.093930459\times10^{-6}.}
\tag{11}
$$

All $24$ column bounds are recorded in the output. The last is below $5.498435\times10^{-6}$; early columns are much smaller.

## Entire omitted physical family

The omitted operator affects both rows below and above $J$, so it is bounded as a full operator. Put $P_0=|p|$, $a_*=P_0^{N_p+1}$, and $r=|c|$. For $|A|\le a_*$,

$$
|d_A|\le d_*:=\frac{r(1+a_*)}{1-a_*r^2},\qquad
|t_A|\le t_*|A|,
\qquad
t_*:=\frac{|1-c^2|^2}{(1-a_*r^2)^2}.
$$

Hence

$$
R_A\le R_*|A|,\qquad
R_*:=\frac{t_*}{1-d_*^2},\qquad
q_A\le q_*:=d_*+a_*R_*(1+d_*)<1.
$$

The complete Dirichlet area bound gives

$$
\|\mathsf D_A\|\le\frac{R_A}{1-q_A^2}
\le\frac{R_*}{1-q_*^2}|A|.
$$

Summing the entire omitted vector family proves

$$
\boxed{
\left\|\sum_{n>N_p}\operatorname{Re}\mathsf D_{p^n}\right\|
\le\varepsilon_p:=
\frac{R_*}{1-q_*^2}\frac{P_0^{N_p+1}}{1-P_0}.
}
\tag{12}
$$

The outward values are

$$
\frac{P_0^{221}}{1-P_0}<6.214817626\times10^{-7},\qquad
\frac{R_*}{1-q_*^2}<1.228707291,
$$
$$
\boxed{\varepsilon_p<7.636191725\times10^{-7}.}
\tag{13}
$$

Because (12) is an operator bound, restricting it to the $M$ columns costs no factor $\sqrt M$. It also bounds the omitted principal block directly.

Let $F_0$ be the first $J$ rows of $\tfrac12I+\sum_{n=1}^{N_p}\operatorname{Re}\mathsf D_{p^n}$ on the first $M$ columns, embedded by zero outside those rows. Let $L_0$ be its first $M$ rows. Equations (11)--(13) imply

$$
\boxed{
\|F-F_0\|\le\varepsilon_{\rm row}+\varepsilon_p
<8.857549632\times10^{-6},\qquad
\|L-L_0\|\le\varepsilon_p.
}
\tag{14}
$$

These compare exact finite matrices with the complete operators. Any subsequent Arb-to-float or finite-matrix assembly error is additional and is not hidden in (14).

## Exact point and certified scope

The scalar calculation uses precisely the physical profile employed by the main Nyström computation:

$$
p=e^{-13/170-5\pi i/102},\quad q=p^{50},\quad \xi=ie^{-13/10},
\quad r=7/10,
$$
$$
\psi_0=-\tfrac12\arg(1-f_1),\qquad
\psi(r)=\arcsin\left[
\frac{\sin\psi_0(1-r^2)}
{\sqrt{(1-r^2)^2+(2r\sin\psi_0/(49/100))^2}}
\right],\qquad c=re^{i\psi(r)}.
$$

Its displayed midpoints are

$$
\psi=0.17510692623768076\ldots,\qquad
c=0.6892955415832981\ldots+0.12194940079142554\ldots i.
$$

The script recomputes this point in Arb; it does not use the displayed decimal approximation as an exact input. At $r=0.7$ the complete profile $\psi_{47}$ equals this original boundary profile.

The preliminary [scalar assessment](one-nome-vector-column-tail-assessment-48.py) and [its output](one-nome-vector-column-tail-assessment-48.json) suggested that row order $128$ was less favorable. Those floating diagnostics are not the certificate. Only the outward $J=192$, $M=24$ result above is asserted here.

## Use in a Gaussian estimate

The Nyström operator majorant has an infinite constant part $\tfrac12I$. It can be used to prove an operator gap or to bound an inverse by monotonicity. It is not trace class and must not itself be inserted into a Gaussian moment-generating-function determinant.

In a covariance argument with a finite-rank correction $C$, the determinant and centered-shape comparison belong to the actual trace-class operator $\mathsf H-C$. An inequality $\mathsf H\le\overline{\mathsf H}$ can then give

$$
\tau^*(I-\mathsf H+C)^{-1}\tau
\le\tau^*(I-\overline{\mathsf H}+C)^{-1}\tau
$$

when the upper operator has the required positive gap. The finite block and scalar tail of that inverse may be estimated separately. This distinction keeps the physical determinant prefactor attached to the actual operator.

The present result supplies the column and principal-block errors needed for that argument. It does not certify a covariance optimizer, a negative physical pressure, or a nonzero radial band around $r=0.7$. Those remaining steps are separate from the completed point-tail enclosure.
