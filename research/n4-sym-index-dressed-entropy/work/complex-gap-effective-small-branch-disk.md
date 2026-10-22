# Effective disk for the small trace-three branch

Date: 2026-10-22. The small trace-three branch has a uniform holomorphic continuation to the explicit complex disk \(|\mu|<1/2\), with derivative bounded by \(9/475<1/50\). A Volterra contraction proves this directly, without numerical integration or interval certificates. Combined with the exact Dirichlet energy identity, it makes [the earlier collision pinning theorem](complex-gap-collision-energy-pinning.md) effective.

## Explicit statement

Write

$$
\Delta(\mu,r):=\Delta_{-\mu}(-r),\qquad
\kappa=\frac1{4\pi^2},\qquad
\gamma=\frac{\operatorname{arsinh}(1/2)}{\pi}.
\tag{1}
$$

**Theorem.** For every \(|\mu|<1/2\), the normalized trace-three equation

$$
r\Delta(\mu,r)^2=\kappa
\tag{2}
$$

has exactly one solution in \(|r|\le1/30\). These solutions form a holomorphic function satisfying

$$
\boxed{
r(0)=\gamma^2,\qquad
|r(\mu)|<\frac{80}{2401}<\frac1{30},\qquad
|r'(\mu)|<\frac9{475}<\frac1{50}.}
\tag{3}
$$

Its coefficients are real, so \(r(\overline\mu)=\overline{r(\mu)}\). It is the continuation of the unique positive real trace-three branch from [the boundary spectrum theorem](complex-gap-negative-modulus-boundary-spectrum.md#the-trace-three-branch).

Every endpoint-regular Dirichlet match

$$
-((t+\mu)v')'=r(\mu)\frac{v}{t(1-t)},
\qquad v(0)=v(1)=0,
\tag{4}
$$

with \(|\mu|<1/2\) has real \(\mu\). In particular, using the established marking of the fixed segment, there is no \(\chi_1=(3,1,3)\) contact with \(\operatorname{Im}m>0\), \(|m|<1/2\), \(|h|\le1/30\), and no reflected \(\chi_2=(3,1,2)\) contact with \(\operatorname{Im}m<0\) in the same modulus and accessory-parameter bounds.

## Canonical Volterra representation

The exact right-pair coordinate used in [the boundary anchor construction](complex-gap-boundary-anchor.md#canonical-trace-three-condition) gives

$$
Y_x=\frac{V}{x(1+\mu x)},\qquad
V_x=\frac{rY}{1-x},\qquad 0<x<1.
\tag{5}
$$

The canonical \(D\)-column has \(Y(0)=1,V(0)=0\). Integrating twice gives

$$
Y=1+rK_\mu Y,
\tag{6}
$$
$$
(K_\mu f)(x)
=\int_0^x\frac{1}{s(1+\mu s)}
\int_0^s\frac{f(t)}{1-t}\,dt\,ds.
\tag{7}
$$

This is a bounded operator on \(C[0,1]\), holomorphic in operator norm for \(|\mu|<1\). The endpoint logarithm in the inner integral is integrable in the outer integral. On any closed \(\mu\)-disk of radius below one, the geometric expansion of \((1+\mu s)^{-1}\), together with the same integrable majorant, proves operator-norm holomorphy.

The canonical \(C\)-column has \(Y_C(1)=0,V_C(1)=1\). Near one, \(Y_C=O(1-x)\), while \(V_D=O(1+|\log(1-x)|)\). Constancy of the determinant therefore gives

$$
\Delta(\mu,r)
=\lim_{x\uparrow1}(Y_DV_C-Y_CV_D)
=Y_D(1).
\tag{8}
$$

Equation (8) agrees with the normalized canonical determinant for nonzero \(\mu\) and extends to \(\mu=0\) by holomorphy. Thus no unknown multiplicative normalization enters (6).

## Uniform operator bound

For \(|\mu|\le1/2\), with the supremum norm on \(C[0,1]\),

$$
\|K_\mu\|
\le2\int_0^1\frac{-\log(1-s)}s\,ds
=\frac{\pi^2}{3}
<\frac{10}{3}.
\tag{9}
$$

The integral equals \(\sum_{n\ge1}n^{-2}=\pi^2/6\), by integrating the nonnegative logarithmic series. Differentiation of the outer kernel in (7) gives the sharper bound

$$
\|\partial_\mu K_\mu\|
\le4\int_0^1-\log(1-s)\,ds
=4.
\tag{10}
$$

Let \(b=1/30\) and \(Q=b\pi^2/3=\pi^2/90<1/9\). Uniformly for \(|r|\le b\), the Neumann inverse of \(I-rK_\mu\) exists. From (6),

$$
\|Y\|\le\frac1{1-Q},\qquad
|\Delta-1|\le\frac Q{1-Q}<\frac18,
\qquad |\Delta|>\frac78.
\tag{11}
$$

Differentiating (6) in \(r\) and \(\mu\), respectively, yields

$$
Y_r=(I-rK_\mu)^{-1}K_\mu Y,
\qquad
Y_\mu=(I-rK_\mu)^{-1}r(\partial_\mu K_\mu)Y.
\tag{12}
$$

Consequently

$$
|\Delta_r|
\le\frac{\pi^2/3}{(1-Q)^2}
<\frac{135}{32},\qquad
|\Delta_\mu|
\le\frac{4/30}{(1-Q)^2}
<\frac{27}{160}.
\tag{13}
$$

All these estimates concern jointly complex \(\mu,r\); they do not use positivity of a complex spectrum.

## Holomorphic contraction

Define

$$
\Phi_\mu(r)=\frac{\kappa}{\Delta(\mu,r)^2}.
\tag{14}
$$

The elementary bounds \(49/5<\pi^2<10\) imply \(\kappa<5/196\). Equations (11) and (13) give

$$
|\Phi_\mu(r)|
<\frac5{196}\left(\frac87\right)^2
=\frac{80}{2401}
<\frac1{30},
\tag{15}
$$
$$
|\partial_r\Phi_\mu(r)|
<2\frac5{196}\frac{135}{32}
\left(\frac87\right)^3
=\frac{5400}{16807}
<\frac13.
\tag{16}
$$

Thus \(\Phi_\mu\) is a uniform contraction of the closed disk \(|r|\le1/30\) into its interior. Iteration from \(r=0\) gives the unique fixed point. Every iterate is holomorphic in \(\mu\), and the convergence is uniform on \(|\mu|<1/2\); the limit is holomorphic. Since \(\Delta\ne0\) throughout the bidisk, fixed points are exactly the solutions of (2) there.

At \(\mu=0\), the known normalized determinant is

$$
\Delta(0,r)=\frac{\sinh(\pi\sqrt r)}{\pi\sqrt r}.
\tag{17}
$$

It gives the fixed point \(r=\gamma^2<\kappa<1/30\). Uniqueness identifies the fixed point branch with the desired small trace-three branch. Real coefficients in (7) and uniqueness prove conjugation symmetry. On the nonnegative real axis it coincides with the positive branch of the canonical product.

Differentiating (2) on this branch gives

$$
r'(\mu)
=-\frac{2r\Delta_\mu}{\Delta+2r\Delta_r}.
\tag{18}
$$

The same estimates show

$$
|\Delta+2r\Delta_r|
>\frac78-\frac2{30}\frac{135}{32}
=\frac{19}{32},
\tag{19}
$$
$$
|r'(\mu)|
<\frac{(2/30)(27/160)}{19/32}
=\frac9{475}<\frac1{50}.
\tag{20}
$$

This proves every bound in (3).

## Effective energy pinning

For a nonzero endpoint-regular solution of (4), set

$$
N=\int_0^1\frac{|v|^2}{t(1-t)}\,dt,\qquad
A=\int_0^1t|v'|^2\,dt,\qquad
B=\int_0^1|v'|^2\,dt.
\tag{21}
$$

The endpoint behavior is linear, so integration by parts gives

$$
r(\mu)N=A+\mu B.
\tag{22}
$$

The ground-state identity for \(\varphi=t(1-t)\) gives \(B\ge2N\), as proved in [the collision energy note](complex-gap-collision-energy-pinning.md#sharp-dirichlet-gap). Hence, for nonreal \(\mu\),

$$
|\operatorname{Im}r(\mu)|
=|\operatorname{Im}\mu|\frac BN
\ge2|\operatorname{Im}\mu|.
\tag{23}
$$

On the other hand, write \(\mu=a+ib\). The vertical segment from \(a\) to \(a+ib\) lies inside \(|\mu|<1/2\), and \(r(a)\) is real. Equation (20) gives

$$
|\operatorname{Im}r(a+ib)|
\le|r(a+ib)-r(a)|
<\frac9{475}|b|
\qquad(b\ne0),
\tag{24}
$$

contradicting (23). This proves the asserted absence of nonreal Dirichlet matches. The character assignment follows from the fixed-segment marking already established in the collision energy note: upper \(m\) corresponds to \(\chi_1\), and lower \(m\) to its reflected \(\chi_2\).

## Scope

The result supplies an explicit collision disk and a quantitative separation of more than \(1.98\) between the energy slope threshold and the branch derivative bound. It includes all trace-three roots with \(|h|\le1/30\) in that disk, since the contraction proves uniqueness throughout the accessory-parameter disk.

It does not bound the other trace-three branches with larger complex \(|h|\), nor prove that every collision sequence enters the small branch and the indicated matching factor. Such a reduction is still needed to turn this conditional collision exclusion into a finite global candidate box. No prior artifact was changed, and no contour scan or numerical certificate was rerun for this argument.
