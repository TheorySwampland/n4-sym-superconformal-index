# Fixed scalar cycle as a subextensive insertion

The exact cycle identity in [scalar-cycle.md](scalar-cycle.md) admits a stronger estimate for a cycle of fixed length. Its complete analytic remainder is a polynomial insertion whose coefficient norm is subexponential at transverse charge of order $N^2$. This controls the size of the insertion before the remaining gauge integration; it does not control cancellation in that signed integration. At the fifth-root plateau benchmark, a separate exact shift identity also rules out a finite ordinary theta-kernel reduction of the pair interaction.

## Conditional insertion

Use $t=x_1$, $z=x_2$, $w=x_3$, $p=y$, and $q=tzw/p$, with the notation

$$
h_m=1-\frac{(1-z^m)(1-w^m)}{(1-p^m)(1-q^m)},
\qquad
R_n=\sum_{m\ge1}\frac{(1-t^m)h_m}{m}p_m p_{-m}.
$$

Fix a cycle length $d\ge1$, let $r=N-d$, and distinguish its eigenvalues $u=(u_1,\ldots,u_d)$ from the spectator eigenvalues $U=(U_1,\ldots,U_r)$. Define

$$
G_{N,d}(u,U)=\exp\bigl(R_N(u,U)-R_r(U)\bigr),
\qquad
\mathcal T_{d,t}=(1-t^d)\mathcal C_{d,t},
\qquad
W_{N,d}=\mathcal T_{d,t}G_{N,d}.
\tag{1}
$$

All expressions in this section are coefficientwise in the transverse fugacities. In particular, at fixed transverse degree they are finite Laurent polynomials in the gauge eigenvalues. For a balanced cycle Fourier monomial $u^n$, the exact multiplier from [scalar-cycle.md](scalar-cycle.md) is

$$
\mathcal T_{d,t}(u^n)=t^{M(n)},
\qquad
M(n)=\sum_{i=1}^d(i-1)n_i+d\max_{0\le j\le d}\sum_{i=1}^j n_i.
\tag{2}
$$

Unbalanced monomials are annihilated. Since $M(n)\ge0$, this operator projects Fourier monomials and shifts scalar powers without increasing the absolute coefficient norm.

The scalar polynomial $W_{N,d}-1$ is divisible by $1-t^d$. Indeed, at any $\xi$ with $\xi^d=1$, (2) equals the orbit evaluation on $u_i=v\xi^{i-1}$. Every mode in $R_N-R_r$ then vanishes: if $\xi^m\ne1$, its orbit sum is zero, while if $\xi^m=1$, its coefficient contains $1-\xi^m$. Thus

$$
W_{N,d}(\xi,U)=1.
$$

This argument applies at all $d$th roots, including roots of smaller order. Consequently there is a coefficientwise polynomial $Z_{N,d}$ such that

$$
\boxed{
W_{N,d}=1+(1-t^d)Z_{N,d},
\qquad
\mathcal C_{d,t}e^{R_N}
=e^{R_r}\left(\frac1{1-t^d}+Z_{N,d}\right).
}
\tag{3}
$$

The second formula retains the entire analytic remainder, with arbitrary spectator rank. It holds as a formal transverse series, rather than merely as a Laurent expansion at one scalar root. The zero-transverse-degree coefficients are $W_{N,d,0}=1$ and $Z_{N,d,0}=0$.

## Coefficient norm

For a transverse exponent $\beta=(a_2,a_3,a_4)$, put $H=a_2+a_3+a_4$. Define $\|F_H\|_1$ by summing the absolute values of all scalar and gauge Fourier coefficients and all transverse labels of degree $H$. The allowed labels at fixed $H$ form a finite set: the nonscalar letter expansion uses $z,w,p,q$, each of transverse degree one, even though $q=tzw/p$ contains $p^{-1}$. The norm therefore retains, and bounds individually, the original three transverse labels. Set

$$
\|F\|_\rho=\sum_{H\ge0}\rho^H\|F_H\|_1,
\qquad 0<\rho<1.
$$

At degree $H$, the intrinsic scalar degree in $G_{N,d}$ is at most $2H$, and the total gauge Fourier norm is at most $2H$. A balanced cycle Fourier vector has $M(n)\le(d-1)H$. Hence

$$
\deg_t W_{N,d,H}\le(d+1)H,
\qquad
\|W_{N,d,H}\|_1\le\|G_{N,d,H}\|_1.
\tag{4}
$$

For a scalar polynomial $P=(1-t^d)Q$ of degree at most $D$, coefficientwise summation along the $d$ residue classes gives

$$
\|Q\|_1\le\frac12\left\lfloor\frac Dd\right\rfloor\|P\|_1.
$$

Indeed, each residue-class coefficient string has total sum zero. Each partial sum is bounded by both the preceding and the following absolute coefficient mass, hence by half the total mass, and there are at most $\lfloor D/d\rfloor$ quotient coefficients in that string. Applying this separately to each transverse and spectator Fourier label in (3) gives, for $H\ge1$,

$$
\boxed{
\|Z_{N,d,H}\|_1
\le\frac{(d+1)H}{2d}\|G_{N,d,H}\|_1.
}
\tag{5}
$$

There are only

$$
M_{N,d}=N^2-(N-d)^2=2dN-d^2
$$

ordered pairs in $R_N-R_r$. The residual-letter majorant of [scalar-cycle.md](scalar-cycle.md) therefore gives

$$
\|G_{N,d}\|_\rho
\le\exp\bigl[M_{N,d}\mathcal G(\rho)\bigr],
\qquad
\mathcal G(\rho)=\sum_{m\ge1}
\frac{8\rho^m+4\rho^{2m}}{m(1-\rho^m)^2}.
\tag{6}
$$

The same bound holds for $G_{N,d}^{-1}$ before cycle projection. It is not an inverse bound for $W_{N,d}$ or for a subsequently integrated index. For fixed $0<\rho<1$, the coefficientwise majorant behind (6) and equations (4)–(5) imply

$$
\|W_{N,d}\|_\rho\le e^{M_{N,d}\mathcal G(\rho)},
\qquad
\|Z_{N,d}\|_\rho
\le\frac{d+1}{2d}M_{N,d}\rho\mathcal G'(\rho)
e^{M_{N,d}\mathcal G(\rho)}.
\tag{7}
$$

In particular both insertions have norm $\exp(O_d(N))$ on any fixed strict weighted radius.

A bound without transverse weights is also available. For $s>0$,

$$
\mathcal G(e^{-s})
\le12\sum_{m\ge1}\frac{e^{-sm}}{m(1-e^{-sm})^2}
\le\frac{12\zeta(3)}{s^2},
\tag{8}
$$

where the last step uses $e^{-x}/(1-e^{-x})^2=(4\sinh^2(x/2))^{-1}\le x^{-2}$. Cauchy's coefficient bound in (6), followed by optimization in $s$, yields

$$
\log\|G_{N,d,H}\|_1
\le
\frac{3}{2^{2/3}}
\bigl[12\zeta(3)M_{N,d}\bigr]^{1/3}H^{2/3},
\qquad H>0,
\tag{9}
$$

whenever the coefficient is nonzero. Combining this with (4)–(5) proves

$$
\boxed{
\log\!\left(1+\|W_{N,d,H}\|_1+\|Z_{N,d,H}\|_1\right)
=O_d\!\left(N^{1/3}H^{2/3}+\log(H+1)+1\right).
}
\tag{10}
$$

For fixed $d$ and $H=O(N^2)$, the bound is $O_d(N^{5/3})=o(N^2)$. The same conclusion holds after summing all degrees up to a fixed multiple of $N^2$, since that adds only a polynomial number of terms. More generally, the explicit estimate (9), together with $(d+1)/(2d)\le1$, gives $O(d^{1/3}N^{5/3}+\log N)$ uniformly for $1\le d\le N$. Thus every sublinear cycle length $d=o(N)$ still has subexponential insertion norm at this charge scale. For $d=5$, $M_{N,5}=10N-25$, and the scalar-degree bound in (4) is $6H$.

## Local scalar cancellation

The subextensive coefficient bound does not make a scalar residue into a local coefficient lower bound. There is a simple exact obstruction at the cycle-operator level. For

$$
F_L=t^L u_1^L u_2^{-L},\qquad L\ge1,
$$

equation (2) gives $M=4L$ for a five-cycle, whereas the orbit exponent is $E=-L$. Thus

$$
\mathcal C_{5,t}F_L=\frac{t^{5L}}{1-t^5},
\qquad
\frac{\mathcal E_{5,t}F_L}{1-t^5}=\frac1{1-t^5},
$$

and their exact analytic difference is

$$
\mathcal B_{5,t}F_L
=-\sum_{j=0}^{L-1}t^{5j}.
\tag{11}
$$

Multiplication by any untouched spectator function preserves this identity. The residue is unchanged, while the first $L$ scalar progression coefficients disappear. For $L=\Theta(N^2)$ the cancelling polynomial itself has only $\Theta(N^2)$ coefficient norm. Thus even a subexponential bound on an analytic remainder is compatible with a macroscopic delay of scalar dressing. This example concerns the cycle operator; it is not a claim that this single monomial dominates the actual index source.

Equation (10) is nevertheless stronger than the generic support bound: it establishes that the actual fixed block contributes no independent $N^2$ coefficient entropy. After the spectator integration, $Z_{N,d}$ becomes a signed Wilson insertion in a rank-$(N-d)$ core. A comparison of that expectation with the uninserted core, together with control of the other permutation cycles, remains necessary. Neither the pointwise integrand factorization nor its coefficient norm supplies such a comparison.

## Inverse obstruction

The forward norm bound cannot be complemented by a rank-uniform inverse in the same coefficient norm. This already fails for an actual specialization of the source. Set $t=w=0$ and take the formal edge $p=q=0$, leaving only $h_m=z^m$. Set all $r=N-5$ spectator eigenvalues to one. Since $\mathcal T_{5,0}$ is ordinary constant-term extraction, the insertion becomes

$$
W_r(z)=\operatorname{CT}_{u_1,\ldots,u_5}
\left\{
\prod_{i,j\le5}(1-zu_i/u_j)^{-1}
\prod_{i\le5}\bigl[(1-zu_i)(1-z/u_i)\bigr]^{-r}
\right\}.
\tag{12}
$$

This is a specialization of the original formal series: terms containing $q=tzw/p$ vanish at the indicated edge. For $z=c/r$, uniformly on compact sets of $c$,

$$
W_r(c/r)\longrightarrow
\left(\sum_{k\ge0}\frac{c^{2k}}{(k!)^2}\right)^5.
\tag{13}
$$

The internal product tends to one, and the remaining product tends uniformly on the gauge torus to $\exp[c\sum_i(u_i+u_i^{-1})]$. This proves (13) by integration. The bracket has a zero $c=i\gamma$ with $1<\gamma<3/2$: at $c=i$ its alternating series is positive, whereas at $c=3i/2$ it is negative. Elementary alternating-series remainder estimates suffice for both signs. Hurwitz's theorem therefore gives zeros of $W_r$ at $|z|<1.6/r$ for all sufficiently large $r$.

Thus the formal inverse of this specialization has convergence radius $O(r^{-1})$. Any finite inverse norm at a fixed positive transverse radius would imply convergence at this specialization, so no such rank-uniform inverse exists. This concerns the full scalar coefficient norm used above. It does not assert a zero at $t=\zeta$: the exact identity $W_{N,5}(\zeta,U)=1$ still holds.

There is also an obstruction to absorbing the insertion into a shift of the double-trace couplings. Scale $h_m\mapsto\epsilon h_m$ and write $T_m=p_m(U)$. At $t=\zeta$, the coefficient in $Z_{N,5}$ of the quartic spectator monomial is

$$
[\epsilon^4 T_1^2T_{-1}^2]Z_{N,5}
=\frac{25}{2}(1-\zeta)^2h_1^4\ne0
\tag{14}
$$

when $h_1\ne0$. To obtain it, retain the two positive and two negative $m=1$ cross terms in $G$, and use the finite Fourier sum (2), which gives

$$
\left.\mathcal C_{5,t}\bigl[p_1(u)^2p_{-1}(u)^2\bigr]\right|_{t=\zeta}
=\frac{50}{(1-\zeta)^2}.
$$

The factor $1/(2!2!)$ from the exponential and $a_1^4=(1-\zeta)^4h_1^4$ give (14). Moreover $\log W_{N,5}=(1-t^5)Z_{N,5}+O((1-t^5)^2)$, so this quartic term occurs already in its first root jet. A recursion that changes only quadratic trace couplings therefore omits a nonzero term of the exact conditional insertion.

## Elliptic interaction at the fifth root

At the benchmark of [plateau-potential.md](plateau-potential.md), put

$$
\zeta=e^{-2\pi i/5},\qquad
r=e^{-\pi/\sqrt{15}},\qquad
p=re^{\pi i/5},\qquad z=w=\zeta^2p.
$$

Here $q=p$ and $p^5=-r^5$. Write $\Gamma(x)=\Gamma_e(x;p,p)$ and $\theta(x)=\theta(x;p)$. The unordered pair factor of the index is

$$
\mathscr W(u)=
\frac{\Gamma(\zeta u^{\pm1})\Gamma(\zeta^2p u^{\pm1})^2}
{\Gamma(u^{\pm1})}.
\tag{15}
$$

Cartan factors and fugacity-only normalizations do not affect the following pairwise identity. Elliptic reflection gives

$$
\mathscr W(u)=H(u)C(u)^2,
\quad
H(u)=\frac{\Gamma(\zeta u)\Gamma(\zeta/u)}{\Gamma(u)\Gamma(1/u)},
\quad
C(u)=\frac{\Gamma(\zeta^2pu)}{\Gamma(\zeta^3pu)}.
$$

The functional equations $\Gamma(px)=\theta(x)\Gamma(x)$ and $\theta(px)=-x^{-1}\theta(x)$ imply

$$
\frac{H(pu)}{H(u)}
=\zeta^{-2}\frac{\theta(\zeta u)}{\theta(\zeta^4u)},
\qquad
\frac{C(pu)}{C(u)}
=\zeta\frac{\theta(\zeta^2u)}{\theta(\zeta^3u)}.
$$

The constant phases cancel, giving

$$
\boxed{
\mathscr W(pu)=\mathscr R(u)\mathscr W(u),
\qquad
\mathscr R(u)=
\frac{\theta(\zeta u)\theta(\zeta^2u)^2}
{\theta(\zeta^4u)\theta(\zeta^3u)^2},
\qquad
\mathscr R(pu)=\mathscr R(u).
}
\tag{16}
$$

The elliptic function $\mathscr R$ is nonconstant, with distinct fifth-torsion zeros and poles. Therefore

$$
\mathscr W(p^n u)=\mathscr R(u)^n\mathscr W(u).
\tag{17}
$$

In particular the fifth-power shift retains the nonconstant multiplier $\mathscr R(u)^5$, despite its real nome $p^5$.

There is an equivalent divisor certificate. At $u=\zeta^j p^{-n}$, $n\ge2$, the zero-minus-pole orders of $\mathscr W$ are

$$
\boxed{(2,\ n-1,\ 2n,\ -2n,\ -n-1),\qquad j=0,\ldots,4.}
\tag{18}
$$

For equal nomes, $\Gamma_e(x;p,p)$ has a pole of multiplicity $n+1$ at $x=p^{-n}$ and a zero of multiplicity $n-1$ at $x=p^n$, $n\ge2$. Substitution in (15) gives (18). The vector denominator contributes the fixed order two at $j=0$, the scalar contributes the orders at $j=1,4$, and the two remaining chirals contribute those at $j=2,3$.

A fixed finite product or ratio of ordinary theta factors at nome $p^k$ has bounded divisor multiplicities down this radial lattice. Its $p^k$-shift multiplier is monomial. Equations (16)–(18) exclude an identification of $\mathscr W$ with such a finite product, up to a fugacity-only normalization or scalar monomial. Thus elementary gamma multiplication does not turn this specialization into a finite ordinary Schur or elliptic-Cauchy pair kernel. This statement does not exclude a larger auxiliary-space representation or another integrable structure.

The cyclic cancellation $\prod_{j=0}^4\mathscr W(\zeta^j u)=1$ is consistent with this obstruction: a complete root orbit cancels, but the unfused pair retains a genuine elliptic-gamma interaction. None of these identities establishes or refutes the plateau coefficient rate.
