# Energy pinning at the zero-modulus collision

Date: 2026-10-20. The small \(x=3\) branch has a quantitative derivative separation from the Dirichlet matching spectrum near \(m=0\). This pins its upper-lip matching points to the negative-real \(m\) slit: sufficiently near the collision, that matching cannot occur at any nonreal \(m\) in the upper half-plane. Coefficient conjugation gives the corresponding statement for the other higher character in the lower half-plane.

This is a local theorem for the small spectral branch, proved without a collision asymptotic. To exclude every bounded-\(h\) interior target sequence approaching \(m=0\), one must additionally show that all such sequences enter this branch and the appropriate matching factor. The two-wave collision calculation is separate from this energy argument.

## Coordinate and matching

Use the canonical connection and upper-stem convention of [the sheet calculation](complex-gap-sheet-braid.md). Write

$$
m=\left(\frac{1-q}{1+q}\right)^2,\qquad
\kappa=\frac1{4\pi^2},\qquad
\Delta_m(h)=-D_{\rm r}(m,h).
$$

The right trace is

$$
x=2-4\pi^2h\Delta_m(h)^2.
\tag{1}
$$

Set

$$
k=\sqrt m=\frac{1-q}{1+q},\qquad
t=k\frac{1-u}{1+u}.
\tag{2}
$$

The old poles \((q,1,-q,-1)\), with peripheral labels \((C,D,B,A)\), map to \((m,0,1,\infty)\). Direct substitution of the logarithmic differentials gives the same \(h\)-gauge system:

$$
\frac{d\phi_1}{dt}
=\left(\frac1t-\frac1{t-1}\right)\phi_2
=\frac{\phi_2}{t(1-t)},
\qquad
\frac{d\phi_2}{dt}
=\frac{h}{t-m}\phi_1.
\tag{3}
$$

There is no additional gauge or spectral rescaling.

For \(\operatorname{Im}m>0\), the canonical upper-detour matching \(D_{\rm s}=0\) is the analytic match between the \(D\)- and \(B\)-columns along the fixed segment \(0<t<1\). Indeed, at initial real \(0<m<1\), the real Möbius map (2) has negative determinant, so the prescribed upper detour in \(u\) becomes a lower detour around \(t=m\). Moving \(m\) into the upper half-plane leaves that pole above the fixed segment. The segment therefore represents the required continued path throughout the upper half-plane.

Put

$$
\mu=-m,\qquad h=-r,\qquad v=\phi_2.
$$

Eliminating \(\phi_1\) from (3) gives

$$
-\bigl((t+\mu)v'\bigr)'
=r\,\frac{v}{t(1-t)},
\qquad
v(0)=v(1)=0.
\tag{4}
$$

A nonzero analytic match supplies a nonzero solution \(v\). Its endpoint behavior is linear, so all integrals below are finite and the boundary terms vanish. Conversely, a nonzero endpoint-regular Dirichlet solution of (4), with \(h\ne0\), reconstructs the analytic horizontal match through \(\phi_1=(t+\mu)v'/h\).

On the target locus, the upper matching is \(\chi_1=(3,1,3)\). On the lower \(m\) half-plane, the fixed segment is the reflected path. Its target character is \(\chi_2=(3,1,2)\), because the exact marked reflection exchanges the two higher characters. This orientation is essential: the same named character is not fixed on both lips.

## Small amplitude branch

The condition \(x=3\), with \(h=-r\), is

$$
F(\mu,r):=
r\Delta_{-\mu}(-r)^2-\kappa=0.
\tag{5}
$$

At \(m=0\), the normalized determinant is exactly

$$
\Delta_0(h)=\frac{\sin(\pi\sqrt h)}{\pi\sqrt h}.
$$

Hence the unique negative-real-\(h\) solution at the collision is

$$
r_0=\gamma^2,\qquad
\gamma=\frac{\operatorname{arsinh}(1/2)}{\pi},
\qquad
0<r_0<\kappa<2.
\tag{6}
$$

The determinant is holomorphic jointly near \((m,h)=(0,-r_0)\), by its canonical Fredholm representation. Moreover,

$$
\partial_rF(0,r_0)
=\frac{\sqrt5}{4\pi\gamma}>0.
\tag{7}
$$

The implicit-function theorem therefore gives a holomorphic function \(r(\mu)\) on a disk about zero, with \(r(0)=r_0\), which describes every nearby solution of \(x=3\). Its Taylor coefficients are real.

The derivative is much smaller than the Dirichlet threshold needed below:

$$
0\le r'(0)\le r_0<2.
\tag{8}
$$

Here is a comparison proof, avoiding a perturbative evaluation. For real \(\mu\ge0\), write

$$
\Delta_{-\mu}(-r)
=\prod_{n\ge1}
\left(1+\frac{r}{\alpha_n(\mu)}\right).
$$

The eigenvalues \(\alpha_n(\mu)\) are those of the real right-interval problem with

$$
D_\mu(s)=\sqrt{1+4\mu s(1-s)},\qquad
p_\mu(s)=(1-s)D_\mu(s),\qquad
w_\mu(s)=\frac1{sD_\mu(s)}.
$$

For \(0\le\mu_1<\mu_2\), put \(c=(1+\mu_2)/(1+\mu_1)\). Pointwise,

$$
1\le\frac{D_{\mu_2}}{D_{\mu_1}}\le\sqrt c.
$$

The min–max principle gives

$$
\alpha_n(\mu_1)\le\alpha_n(\mu_2)
\le c\,\alpha_n(\mu_1).
\tag{9}
$$

The positive solution of (5) is unique because its left-hand side before subtraction of \(\kappa\) is strictly increasing from zero to infinity as \(r\) increases. The normalized product and (9) then imply

$$
r(\mu_1)\le r(\mu_2)<c\,r(\mu_1).
\tag{10}
$$

For the strict upper inequality, evaluate the left side of (5) at \(r=c\,r(\mu_1)\). Every determinant factor is at least the corresponding factor at \(\mu_1\), while the leading factor \(r\) is multiplied by \(c>1\). Its value is at least \(c\kappa>\kappa\). Taking \(\mu_1=0\), dividing (10) by \(\mu_2\), and passing to zero proves (8).

Thus one can choose \(\delta>0\) so that \(r\) is holomorphic on \(|\mu|<\delta\) and

$$
\sup_{|\mu|<\delta}|r'(\mu)|<2.
\tag{11}
$$

No numerical radius is claimed.

## Sharp Dirichlet gap

For a nonzero endpoint-regular solution of (4), define

$$
N=\int_0^1\frac{|v|^2}{t(1-t)}\,dt,\qquad
A=\int_0^1t|v'|^2\,dt,\qquad
B=\int_0^1|v'|^2\,dt.
$$

Integration by parts gives the exact complex identity

$$
rN=A+\mu B.
\tag{12}
$$

The fixed weight has the sharp Dirichlet inequality

$$
\boxed{B\ge2N.}
\tag{13}
$$

For example, \(\varphi(t)=t(1-t)\) satisfies

$$
-\varphi''=2\,\frac{\varphi}{t(1-t)}.
$$

The ground-state identity is

$$
\int_0^1|v'|^2\,dt
-2\int_0^1\frac{|v|^2}{t(1-t)}\,dt
=\int_0^1\varphi^2
\left|\left(\frac v\varphi\right)'\right|^2dt
\ge0.
$$

It first holds for smooth test functions and extends by the Dirichlet form closure; the analytic endpoint solutions of (4) belong to that form domain.

Taking imaginary parts in (12),

$$
\operatorname{Im}r
=\operatorname{Im}\mu\,\frac BN.
\tag{14}
$$

In particular, every nonreal \(\mu\) supporting the Dirichlet match must satisfy

$$
|\operatorname{Im}r|\ge2|\operatorname{Im}\mu|.
\tag{15}
$$

## Pinning theorem

**Theorem.** There is a disk \(|\mu|<\delta\) such that the small amplitude branch \(h=-r(\mu)\) has no nonzero Dirichlet match (4) at any nonreal \(\mu\) in that disk.

Write \(\mu=a+ib\). The vertical segment from \(a\) to \(a+ib\) lies in the disk, and \(r(a)\) is real. Equation (11) therefore gives

$$
|\operatorname{Im}r(a+ib)|
\le |b|\sup_{|\zeta|<\delta}|r'(\zeta)|
<2|b|
\qquad(b\ne0).
\tag{16}
$$

This contradicts (15).

Consequently, sufficiently near \(m=0\):

* The small \(x=3\) branch cannot attain \(\chi_1\) at \(\operatorname{Im}m>0\).
* Its reflected branch cannot attain \(\chi_2\) at \(\operatorname{Im}m<0\).
* The theorem allows the real-negative-\(m\) boundary matches established by the Dirichlet eigenvalue crossing argument.

In particular, existence of infinitely many slit-boundary targets does not imply interior targets approaching those boundary points. The imaginary-part identity separates the analytic amplitude curve from every nonreal Dirichlet eigenvalue.

## Limit of the conclusion

The \(x=3\) equation has other local spectral branches at \(m=0\). In terms of \(g^2=h\), their limiting values obey

$$
\sin^2(\pi g)=-\frac14,
\qquad
g\in\mathbb Z\pm i\gamma.
$$

The energy proof above concerns the \(g=\pm i\gamma\) branch only. It does not itself exclude the other bounded branches, identify the correct matching factor for every target sequence, or control \(|h|\to\infty\) as \(m\to0\). Those are distinct collision-asymptotic questions. A sufficiently strong two-wave expansion can supply the first two steps; the present theorem supplies exact pinning once that reduction is justified.
