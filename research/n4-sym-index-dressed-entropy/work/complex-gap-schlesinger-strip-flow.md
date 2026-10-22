# Exact strip flow and simple contact detector

Date: 2026-10-22. The actual nilpotent Schlesinger system admits a three-variable lift in which each soft contact is a simple zero of one component. Initializing this lift at a proven slit-boundary target selects the required marked representation; arbitrary initial values would not do so. The strip coordinate removes the explicit stiffness at \(m=0,1\) and gives a direct contour-count integrand after the canonical tau correction.

## Actual matrix flow

Keep the nilpotent residues and the fixed nonzero \(A_\infty\) from [the actual PVI construction](complex-gap-actual-pvi-contact.md). Put
$$
w=\Log\frac{m}{1-m},\qquad
m(w)=\frac{e^w}{1+e^w},\qquad |\operatorname{Im}w|<\pi.
\tag{1}
$$
This maps the principal doubly slit modulus domain biholomorphically to the open strip. Since \(m_w=m(1-m)\), Schlesinger becomes
$$
(A_0)_w=(1-m)[A_m,A_0],\qquad
(A_1)_w=-m[A_m,A_1],\qquad
(A_m)_w=-(A_0)_w-(A_1)_w.
\tag{2}
$$
The residue sum, traces, and determinants are preserved. In particular \(A_\infty\) remains fixed and all finite residues remain nilpotent.

Define the gauge-invariant traces
$$
X=\operatorname{tr}(A_mA_0),\qquad
Y=\operatorname{tr}(A_mA_1),\qquad
T=\operatorname{tr}(A_m[A_0,A_1]).
\tag{3}
$$
Their algebraic relation is
$$
T^2=4XY(X+Y).
\tag{4}
$$
Indeed nilpotence of the residue sum gives \(\operatorname{tr}(A_0A_1)=-X-Y\), and the traceless rank-two Gram identity gives (4).

Direct differentiation of (3) yields the closed system
$$
\boxed{
X_w=-mT,\qquad
Y_w=(m-1)T,\qquad
T_w=2\bigl((m-1)X^2-mY^2-2XY\bigr).
}
\tag{5}
$$
For example, in the \(m\)-coordinate one has \(X_m=T/(m-1)\), \(Y_m=-T/m\). Differentiating (4) at \(T\ne0\) gives the last equation in (5), which then extends through \(T=0\) by analyticity. It also follows directly from (2).

The scaled Hamiltonian is
$$
\Sigma=(m-1)X+mY.
\tag{6}
$$
At a soft point, \((X,Y,T)=(h,-h,0)\). Equation (5) then gives \(T_w=2h^2\ne0\): \(T\) is a simple detector there. Its other zeros can satisfy \(X=0\) or \(Y=0\), however, so a search using \(T\) alone must distinguish the factors in (4).

## Simple spinor lift

Introduce \(a,b,u\) with
$$
X=-a^2,\qquad Y=b^2,\qquad
X+Y=-u^2,\qquad T=2abu,
\tag{7}
$$
and the constraint
$$
a^2=b^2+u^2.
\tag{8}
$$
The exact lifted equations are
$$
\boxed{
a_w=m b u,\qquad
b_w=(m-1)a u,\qquad
u_w=ab.
}
\tag{9}
$$
Differentiating (8) with (9) gives zero. Substitution of (7) into (9) gives all of (5), including its cubic identity. This is a local analytic lift of the actual trace flow, with its signs fixed by the initial anchor.

On the lift,
$$
\boxed{\Sigma=a^2-mu^2,\qquad
\frac{d\Sigma}{dm}=-u^2.}
\tag{10}
$$
The second identity follows either from (6) or directly from \(\Sigma_w=-m_wu^2\).

At an irreducible point in the regular canonical trivial-bundle chart,
$$
\boxed{
u=0
\quad\Longleftrightarrow\quad
\Sigma'=0
\quad\Longleftrightarrow\quad
\text{the actual opposite-residue soft condition}.
}
\tag{11}
$$
The nonzero solution cannot attain \(a=b=u=0\) at an ordinary strip point, by uniqueness of (9), since the zero solution is an equilibrium. Thus at \(u=0\), one has \(a=\pm b\ne0\), and
$$
\boxed{h=-a^2,\qquad u_w=ab\ne0.}
\tag{12}
$$
Every contact is therefore a simple zero of \(u\). This avoids both the double zeros of \(\Sigma'\) and the extraneous \(X=0\) or \(Y=0\) zeros of \(T\).

Equation (11) retains the canonical bundle qualification from the PVI construction. Numerical satisfaction of the trace constraint by an unrelated solution of (9) would not identify the required representation.

## Boundary anchor and marking

The [boundary Sturm construction](complex-gap-negative-modulus-boundary-spectrum.md) gives exact parameter pairs
$$
m_0=-\mu_n,\qquad h_0=-r(\mu_n)<0.
\tag{13}
$$
The lower-lip point has character \(\chi_2\); its upper-lip conjugate has character \(\chi_1\). To select the \(\chi_2\) branch on the principal domain, use the lower-lip local continuation
$$
w_0=\log\frac{\mu_n}{1+\mu_n}-i\pi.
\tag{14}
$$
Its initial matrix residues are exactly
$$
A_0=E_{12},\quad A_1=-E_{12},\quad
A_m=h_0E_{21},\quad A_\infty=-h_0E_{21}.
$$
The corresponding lift is
$$
\boxed{(a,b,u)(w_0)=(\sqrt{r(\mu_n)},\sqrt{r(\mu_n)},0).}
\tag{15}
$$
It has \(u_w(w_0)=r(\mu_n)>0\).

The strip ODE is regular at this finite boundary point: \(1+e^{w_0}\ne0\). It therefore extends to a neighborhood of the anchor, and can be continued into the strip along specified paths. This is an actual marked Schlesinger initial condition, not an arbitrary Painlevé solution. The numerical value of an anchor still needs to be computed with controlled accuracy; the existence theorem alone does not provide its digits.

A full-residue reconstruction along selected paths can compare (3) with (7), verify the fixed \(A_\infty\) and nilpotent identities, and test regularity of the canonical chart at a proposed contact. These are diagnostics for the actual realization, not a replacement for a rigorous count or local root enclosure.

## Tau correction of a contour count

On a regular chart, let \(\tau\) be the canonical isomonodromic tau function, normalized by
$$
\frac{\tau_m}{\tau}=\frac{\Sigma}{m(m-1)}.
$$
Then
$$
\frac{\tau_w}{\tau}=-\Sigma.
\tag{16}
$$
Whenever \(u\ne0\),
$$
\boxed{
\frac{d}{dw}\log(\tau u)
=\frac{ab}{u}-\Sigma.
}
\tag{17}
$$
The [bundle-corrected contact construction](complex-gap-tau-contact-count.md) supplies the divisor statement needed to use this formula across bundle jumps: \(\tau u\) extends holomorphically and is nonzero at those jumps, while its zeros at actual contacts are simple. Thus the right side of (17) is the logarithmic derivative of the corrected contact function.

For a positively oriented contour in the strip avoiding contacts on its boundary, the exact contact count is consequently
$$
\boxed{
N=\frac1{2\pi i}
\oint\left(\frac{ab}{u}-\Sigma\right)\,dw.
}
\tag{18}
$$
A numerical quadrature of (18) is exploratory until its continuation, contour separation, and error are controlled. Winding of \(u\) alone counts zeros minus its poles and can be contaminated by bundle jumps; the correction in (17) is part of the actual count.

No contour count or interior candidate is asserted by this algebraic reduction alone. The subsequent [Arb contour certificate](complex-gap-schlesinger-ball-count.md) proves that the actual marked branch has no contact in the closed rectangle \(-8\le\operatorname{Re}w\le8\), \(|\operatorname{Im}w|\le3.05\); it leaves the remaining principal strip unresolved.
