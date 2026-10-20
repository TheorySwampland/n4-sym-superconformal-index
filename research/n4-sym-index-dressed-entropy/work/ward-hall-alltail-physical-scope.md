# Physical scope of the Hall character theorem

Date: 2026-10-20. The [Hall character theorem](ward-hall-alltail-character.md) closes the character estimate on either Hall axis. This note records its exact relationship to the original entropy question. It uses the existing complete physical Ward identity and the established conditional corner argument; it does not assert a two-parameter extension.

## Established boundary statement

For every partition $\mu=(d-b,\tau)$, every $0\le\rho,U<1$, and the universal constant $B_{\rm H}=2^{26}$, the new theorem gives

$$
\|X_\mu(\xi;0,u)\|_{\rho,U}
\le
A_{\rm H}(\rho,U)\,p(d)f^\mu B_{\rm H}^{b},
\qquad
A_{\rm H}(\rho,U)
=\frac{(-\rho;U)_\infty}{(1-U)(\rho;U)_\infty}.
\tag{1}
$$

The norm sums the absolute values of the joint Taylor coefficients in $\xi,u$. The statement includes all tail shapes and the complete grand-fugacity series. Exchanging the Macdonald parameters gives the same conclusion on the other Hall axis.

Define

$$
\kappa_*(\tau)=\sum_{(i,j)\in\tau}\min(i,j).
\tag{2}
$$

Since $\kappa_*(\tau)\ge|\tau|=b$, (1) implies the stronger boundary version of the sufficient character hypothesis in [Physical activity and near-row character](ward-physical-character.md), equation (17). Its prefactor can diverge as $U\uparrow1$ without changing this conclusion.

The Hall axis fixes one tangential parameter at zero. It therefore does not provide a sequence in which both tangential radii approach one, as required by the corner argument. Analyticity on the axes alone supplies no quantitative control over the mixed coefficients.

## Remaining sufficient statement

Fix a grand-fugacity radius $0<\rho<1$. The remaining sufficient character estimate is the existence of a finite $B=B(\rho)\ge1$ such that, for every pair of strict radii $Q,U<1$,

$$
\boxed{
\|X_\mu(\xi;q,u)\|_{\rho,Q,U}
\le
A(\rho,Q,U)\,p(d)f^\mu B^{\kappa_*(\tau)}.
}
\tag{3}
$$

Here $A$ must be independent of $d,\mu$, while $B$ must also be independent of $Q,U$. The norm in (3) includes independent complex $q,u$ coefficients. A constant $B(Q,U)$ that grows without bound as $Q,U\uparrow1$ would not provide the fixed transverse radii used below. The Hall theorem establishes (3) on the axes but does not establish (3) in the open two-parameter bidisc.

The stronger right side $A\,p(d)f^\mu B^b$ would also suffice. No operator-norm estimate for the Ward ratio is required; the [complex operator obstruction](ward-hall-complete-complex-operator-obstruction.md) is compatible with (1).

## Conditional physical consequence

The complete physical letter already has the exact representation

$$
\sum_{N\ge0}\xi^N I_N^U
=\frac{G(\xi;q,u)}{F(s,h,z)}
\operatorname{Tr}_{\Lambda}\!\left(\Psi_A\mathsf R_\xi(q,u)\right),
\qquad
A_m=\frac{s^m+h^m-(sh)^m-z^m}{1-z^m},
\tag{4}
$$

where $q=x_1$, $u=x_2$, $s=y$, $z=x_3$, and ultimately $h=quz/s$. Thus there is no additional extension of the operator needed to include positive $s$.

If (3) holds, the supersymmetric Schur majorant in [ward-physical-character.md](ward-physical-character.md), equations (19a)–(19g), gives

$$
\left\|\operatorname{Tr}_{\Lambda}
(\Psi_A\mathsf R_\xi)\right\|_{\rho,Q,U,S,H,Z}
\le
A(\rho,Q,U)\,
\mathcal Z\!\left(
\frac{H+(1+H)B^2S+B^2Z}{1-B^2Z}
\right),
\tag{5}
$$

provided

$$
H+B^2(1+H)S+2B^2Z<1.
\tag{6}
$$

The scalar factor $G/F$ has finite coefficient norm at each fixed strict tuple. Extracting the rank coefficient in (4) consequently bounds the exact index norm by $M\rho^{-N}$, which has zero pressure on the $N^2$ scale.

After imposing the physical relation, set $S=V$, $Z=R$, and $H=R/V$. This dominates the second angular radius $QUR/V$ for all $Q,U<1$. Condition (6) becomes

$$
H+B^2V(1+3H)<1.
\tag{7}
$$

Choose any fixed $c\in(0,\pi^2)$ and then a sufficiently large fixed $L$, with

$$
V=e^{-L},
\qquad H=e^{-c/L},
\qquad R=VH.
\tag{8}
$$

The left-over gap is $1-H\sim c/L$, while the nonconstant term in (7) is $O_B(e^{-L})$. Hence (7) holds for large enough $L$. The angular inverse temperatures obey

$$
\log(1/V)\log(1/H)=c<\pi^2.
\tag{9}
$$

The [corner threshold](corner-threshold.md) would then give a strict interior failure of the proposed universal entropy equality. The transfer from $U(N)$ to the specified $SU(N)$ index uses the existing finite-norm abelian factor at fixed interior radii.

This consequence remains conditional on (3). The Hall theorem resolves a substantial boundary estimate; it does not decide the original universal proposition. The missing estimate is uniform control of the mixed two-parameter contracted character.
