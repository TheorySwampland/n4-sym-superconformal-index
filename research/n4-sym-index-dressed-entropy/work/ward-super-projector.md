# Finite super-Macdonald projector contraction

A spectral projector of Durfee side $r$ has a finite $4r$-variable formula in which the contracted character remains one Schur specialization. The formula uses a finite algebraic continuation of the super-Macdonald pairing, so it is valid at generic ordinary parameters $(q,t)=(q,u^{-1})$ without interpreting a divergent $t$-base product as an integral. The spectral normalization can also be centered so that its remaining dependence on the diagram size is polynomial on the auxiliary Diophantine tori. The dual functional itself has not been bounded; this is a structural reduction, not the desired bounded-Durfee character theorem. The derivation is new exploration and awaits review.

## Convention and source

Let $\lambda,\mu\vdash d$, let $r$ be the Durfee side of $\lambda$, and assume $r\geq1$. Use ordinary Macdonald polynomials $P_\lambda(\,·\,;q,t)$, with $t=u^{-1}$, and write

$$
A_m=\frac{1-t^m}{1-q^m},\qquad c=\frac tq,\qquad
b_\lambda(q,t)=\prod_{v\in\lambda}
\frac{1-q^{a(v)}t^{l(v)+1}}
{1-q^{a(v)+1}t^{l(v)}}.
\tag{1}
$$

Thus $\langle p_\nu,p_\nu\rangle_{q,t}=z_\nu/A_\nu$, where $A_\nu=\prod_iA_{\nu_i}$, and $\langle P_\lambda,P_\lambda\rangle_{q,t}=b_\lambda^{-1}$. The ordinary and modified realizations have the same contracted projector trace, since their connecting plethystic transformation is diagonal in the power sums. Therefore

$$
Y_{\mu,\lambda}
=\operatorname{Tr}(\mathsf K_\mu\Pi_\lambda)
=b_\lambda\langle\mathsf K_\mu P_\lambda,P_\lambda\rangle_{q,t}.
\tag{2}
$$

The source input is the super-Macdonald orthogonality theorem of [Atai–Hallnäs–Langmann, Theorem 1 and equations (31), (44), (48)](https://arxiv.org/abs/2103.07400). In $r|r$ variables its nonzero norms occur exactly for Durfee-$r$ diagrams. Its literal contours are initially defined for $0<q,t<1$ with separated variable radii. Below, every ordinary vacuum is normalized to one before continuation; no unnormalized measure constant is used.

## Algebraic block functional

For a symmetric Laurent polynomial $f(x_1,\ldots,x_r)$ of total degree zero, define

$$
\boxed{
\mathcal L_{r;a,b}(f)
=[P_{(M^r)}(x;a,b)]\,
(x_1\cdots x_r)^M f(x),
}
\tag{3}
$$

where $M$ clears all negative exponents and the brackets mean a coefficient in the finite-variable Macdonald basis. Set $\mathcal L$ to zero on nonzero total degree. Rectangle translation of Macdonald polynomials makes (3) independent of $M$. In the ordinary convergence chamber, finite-variable orthogonality gives

$$
\mathcal L_{r;a,b}(f)
=\frac{\operatorname{CT}(\Delta_r(x;a,b)f(x))}
{\operatorname{CT}\Delta_r(x;a,b)}.
\tag{4}
$$

Equation (3), rather than (4), defines its rational continuation. In particular,

$$
\mathcal L_{r;a,b}=\mathcal L_{r;a^{-1},b^{-1}},
\qquad
\mathcal L_{r;t,q}=\mathcal L_{r;u,q^{-1}},
\tag{5}
$$

by the simultaneous-inversion invariance of $P_\alpha$.

For two $r$-letter alphabets $X,Y$, introduce the uncentered specialization

$$
\phi_r^0(p_m)=p_m(X)-A_m^{-1}p_m(Y),
\qquad F_\lambda(X,Y)=\phi_r^0P_\lambda.
\tag{6}
$$

Let

$$
C_c(X,Y)=\prod_{i,j=1}^r
\frac1{(1-cx_i/y_j)(1-y_j/x_i)},
$$

expanded in small $y_j/x_i$ using

$$
\frac1{(1-c/z)(1-z)}
=-\sum_{L\geq1}\left(\sum_{a=1}^L c^{-a}\right)z^L.
\tag{7}
$$

For homogeneous $F,G$ of degree $d$, define

$$
\boxed{
\widehat B_r^0(F,G)
=\mathcal L_{r;q,t}^{X}\mathcal L_{r;t,q}^{Y}
\left[
C_c(X,Y)F(X,Y)G(X^{-1},cY^{-1})
\right].
}
\tag{8}
$$

Only cross monomials with total degree $\sum_{i,j}L_{ij}\leq d$ can contribute: separate $Y$-degree balance requires $\sum L_{ij}$ to equal the difference between two degrees in $[0,d]$. Thus (8) is finite. The cross expansion has at most $\binom d{r^2}$ contributing index arrays, with zero understood when $d<r^2$. On $|q|=Q$, $|u|=U<1$, its total absolute coefficient mass is at most

$$
\binom d{r^2}\left(\frac{QU}{1-QU}\right)^{r^2},
\tag{9}
$$

because $|c|=(QU)^{-1}>1$. This is only the cross-kernel cost; it does not estimate the two block functionals or the dual polynomial.

After changing the source's centered $Y$ variables by $Y\mapsto c^{-1/2}Y$, its normalized pairing becomes (8). Consequently

$$
\widehat B_r^0(F_\lambda,F_\kappa)
=\delta_{\lambda\kappa}\widehat n_\lambda
\tag{10}
$$

in the original chamber. Both sides now have finite rational definitions, so (10) continues to generic $(q,u^{-1})$. For shapes outside the $(r,r)$ fat hook, $F_\kappa=0$; for shapes in that hook but not containing $(r^r)$, the pairing is zero. For Durfee-$r$ shapes, $\widehat n_\lambda$ is generically nonzero.

## Centered normalization

Write the east and south partitions as

$$
e=(\lambda_1-r,\ldots,\lambda_r-r),\qquad
s=(\lambda'_1-r,\ldots,\lambda'_r-r).
$$

Define the finite product

$$
D_r(\alpha;a,b)
=\prod_{i=1}^r
\frac{(b^{r-i+1};a)_{\alpha_i}}
{(ab^{r-i};a)_{\alpha_i}}.
\tag{11}
$$

The ordinary normalized squared norm is $D_r(\alpha;a,b)/b_\alpha(a,b)$. Applying the source's super norm formula with normalized ordinary vacua, and then using

$$
b_s(t,q)=c^{-|s|}b_s(u,q^{-1}),
$$

gives the exact cancellation

$$
\boxed{
b_\lambda\widehat n_\lambda
=D_r(e;q,u^{-1})D_r(s;u,q^{-1})
=:D_eD_s.
}
\tag{12}
$$

Thus the apparent factor $c^{|s|}$ in the original super norm must not be estimated separately.

For the centered specialization, put

$$
\phi_r(p_m)=p_m(X)-c^{m/2}A_m^{-1}p_m(Y),
\quad S_\lambda=\phi_rP_\lambda,
\quad \mathscr S_\lambda=c^{|s|/2}S_\lambda,
\quad \bar b_\lambda=c^{-|s|}b_\lambda.
\tag{13}
$$

Transport (8) under $Y\mapsto c^{1/2}Y$ to define $\widehat B_r$. Equivalently its centered cross factor is $\prod_{i,j}[(1-c^{1/2}x_i/y_j)(1-c^{1/2}y_j/x_i)]^{-1}$, and its dual argument is $(X^{-1},Y^{-1})$. The same finite-degree convention applies. Then

$$
\widehat B_r(\mathscr S_\lambda,\mathscr S_\lambda)
=\frac{D_eD_s}{\bar b_\lambda}.
\tag{14}
$$

There is also a bounded-width source expansion. Define skew $P$ by the coproduct $P_\lambda[X+Z]=\sum_\eta P_{\lambda/\eta}[X]P_\eta[Z]$. Macdonald duality gives

$$
\boxed{
\mathscr S_\lambda(X,Y)
=\sum_{s\subseteq\nu\subseteq s+(r^r)}
(-1)^{|\nu|}c^{-(|\nu|-|s|)/2}
P_{\lambda/\nu'}(X;q,u^{-1})
Q_\nu(Y;u,q^{-1}).
}
\tag{15}
$$

Terms outside this interval vanish: $Q_\nu$ requires $\ell(\nu)\leq r$, containment requires $\nu_j\leq\lambda'_j=s_j+r$, and the $r$-variable skew polynomial requires $\lambda'_j-\nu_j\leq r$. Thus there are at most $(r+1)^r$ terms. Every explicit power of $c$ in (15) has modulus at most one on the physical torus. The remaining skew and ordinary Macdonald factors have not been bounded here.

## Contracted projector formula

Use the complete centered alphabet from [ward-superalphabet-character.md](ward-superalphabet-character.md):

$$
\mathcal B_r
=A XX'+\widehat A YY'
-(qu)^{-1/2}(XY'+YX'),
\qquad
\widehat A=\frac{1-q^{-1}}{1-u}.
\tag{16}
$$

All products and ratios here are plethystic. Define the unnormalized dual functional

$$
\mathfrak D_\lambda(H)
=\widehat B_r(H,\mathscr S_\lambda).
$$

Then the exact bounded-variable contraction is

$$
\boxed{
Y_{\mu,\lambda}(q,u)
=\frac{\bar b_\lambda}{D_e^2D_s^2}
\mathfrak D_\lambda^{X,Y}
\mathfrak D_\lambda^{X',Y'}
\bigl(s_\mu[\mathcal B_r]\bigr).
}
\tag{17}
$$

It uses $4r$ variables, independently of the arm and leg lengths. The complete character dependence is the single Schur value in (17), to which the universal-base estimate in the linked note applies. Formula (8) makes every functional evaluation in (17) a finite rational operation, rather than a contour assertion outside the source chamber.

For normalization, start with the Macdonald Cauchy kernel

$$
\Omega_A(V,Z)
=\exp\left(\sum_{m\geq1}\frac{A_m}{m}p_m(V)\phi_r(p_m)(Z)\right)
=\sum_\kappa b_\kappa P_\kappa(V)S_\kappa(Z).
$$

Orthogonality yields $\widehat B_r(\Omega_A,S_\lambda)=b_\lambda\widehat n_\lambda P_\lambda(V)$. Contracting two such kernels against $\mathsf K_\mu$ in the ordinary Macdonald scalar product gives

$$
\sum_{\nu\vdash d}\frac{\chi^\mu(\nu)}{z_\nu}
A_\nu\phi_r(p_\nu)(Z)\phi_r(p_\nu)(W)
=s_\mu[\mathcal B_r].
$$

Equation (2) therefore gives the unscaled prefactor $1/(b_\lambda\widehat n_\lambda^2)$. Rescaling both dual polynomials as in (13), and using (12), gives exactly the prefactor in (17).

## Degree cost of the spectral normalization

Fix $r$ and an auxiliary torus with $Q,U<1$ and $Q^m\ne U^n$ for positive integers $m,n$. Each product $D_r(\alpha;q,u^{-1})$ and its inverse is bounded uniformly over all $\alpha$ of length at most $r$. The same holds after exchanging $Q,U$. One explicit justification uses

$$
L(V,W)=\prod_{j\geq0}\min\{1,|1-WV^j|\},
\qquad
U(V,W)=\prod_{j\geq0}(1+WV^j).
\tag{18}
$$

For $W V^j\ne1$, these are positive and finite, and they bound every finite Pochhammer segment with base modulus $V$ and initial modulus $W$. In (11), only the finitely many initial moduli $U^{-k}$ and $QU^{-(k-1)}$, $1\leq k\leq r$, occur. In particular, $D_e,D_s$ introduce no degree-dependent exponential.

Assume additionally the radial Diophantine condition used for the auxiliary tori: for some $c_0>0$,

$$
|m\log Q-n\log U|\geq\frac{c_0}{m+n}
\qquad(m,n\geq0,\ m+n>0).
\tag{19}
$$

Then a constant $C_r(Q,U)$ satisfies

$$
\boxed{
|\bar b_\lambda|+|\bar b_\lambda|^{-1}
\leq C_r(Q,U)(d+1)^{r^2}
\qquad(\operatorname{Durfee}(\lambda)=r).
}
\tag{20}
$$

To see this, separate the $r^2$ core cells from the east and south regions. In each east row, group consecutive cells by their leg length, which is at most $r-1$. Their norm factors form at most $r$ finite $q$-Pochhammer segments, uniformly bounded above and below by (18). In each south column, first remove the factor $c$ per cell. The remaining cell factor is

$$
\frac1c\frac{1-q^a u^{-l-1}}{1-q^{a+1}u^{-l}}
=\frac{1-q^{-a}u^{l+1}}{1-q^{-a-1}u^l},
$$

and $a\leq r-1$. Grouping by $a$ gives uniformly bounded finite $u$-Pochhammer segments. These removed factors are exactly $c^{|s|}$.

For a core cell, rewrite its factor as

$$
u^{-1}\frac{u^{l+1}-q^a}{u^l-q^{a+1}}.
$$

Condition (19) bounds this ratio and its inverse by $C(Q,U)(a+l+2)\leq C(Q,U)(d+1)$, uniformly over all phases. Multiplying over the core proves (20). Equations (12), (14), and (20) consequently bound the centered scalar normalization in (17) polynomially in $d$, for fixed $r$.

## Remaining functional estimate

The reduction does not justify bounding $\mathcal L$ by a positive unit-circle integral at $t=u^{-1}$. For example, the exact continued block moment is

$$
\mathcal L_{2;q,u^{-1}}
\bigl(p_1(X)p_1(X^{-1})\bigr)
=\frac{(1-q)(1+u)}{u-q}.
\tag{21}
$$

It has a genuine resonance pole. Already at Hall–Littlewood $q=0$ and $t>1$, the unchanged normalized unit-circle density gives $1+t^{-1}$ for this moment, while (3) gives $1+t$. A convergent rewrite with an unchanged contour is therefore insufficient.

What is now explicit is the fixed variable count, the finite cross expansion, the centered norm, the bounded-width source expansion, and the retained all-tail Schur factor. Controlling the action of $\mathfrak D_\lambda\otimes\mathfrak D_\lambda$ on that factor remains necessary. No absolute contour bound, all-projector sum, or full joint character estimate follows from (17) alone.
