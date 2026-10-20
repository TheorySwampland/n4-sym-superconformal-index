# An operator crosscheck of the central Floquet obstruction

This note gives an independent operator proof of the central energy-sector exclusion for the [soft four-cusp connection](complex-gap-soft-fuchsian.md). It uses the full first-order system and a selfadjoint inverse derivative; it does not reproduce the scalar angular-sector proof.

Put \(h=g^2\) and

$$
\Lambda=\frac{h(1+q)^2}{4q}.
$$

For \(0<|q|<1\) and \(\operatorname{Im}q>0\), the central trace condition

$$
\operatorname{tr}(M_{-q}M_q)=1
$$

implies

$$
\boxed{
\operatorname{Im}\Lambda\le0
\quad\Longrightarrow\quad
\operatorname{Im}h<0.
}
$$

Equivalently, \(\operatorname{Im}h\ge0\) forces \(\operatorname{Im}\Lambda>0\). This is incompatible with the pair of right-interval inequalities \(\operatorname{Im}h>0\) and \(\operatorname{Im}\Lambda<0\). It is not a claim that all central Floquet energies have one fixed sign of \(\operatorname{Im}h\).

## Circle system

Choose the principal square root of \(q\), and parametrize

$$
u=\sqrt q\,e^{it},\qquad 0\le t\le2\pi.
$$

Its radius lies strictly between \(|q|\) and \(1\), so it separates the two central cusps from the two outer cusps and meets no pole. Define

$$
k=\frac{1-q}{1+q},\qquad
R=\frac{2\sqrt q}{1-q},\qquad
\zeta=\frac{i}{R}
=\frac{i(1-q)}{2\sqrt q},
\qquad
\eta=\frac{g}{kR}
=\frac{g(1+q)}{2\sqrt q}.
$$

Direct substitution into the four-cusp first-order system gives, for \(Y=(y,v)^{\mathsf T}\),

$$
\boxed{
(\sin t+\zeta)y'=\eta v,\qquad
(\sin t-\zeta)v'=\eta y.
}
\tag{1}
$$

Here prime denotes differentiation with respect to the real circle parameter \(t\). The exact parameter relations are

$$
\eta^2=\Lambda,\qquad
1-\zeta^2=\frac{(1+q)^2}{4q},\qquad
h=\frac{\eta^2}{1-\zeta^2}.
\tag{2}
$$

Because the connection is traceless, its circle monodromy has determinant one. Trace one therefore supplies two distinct Floquet multipliers

$$
\mu=e^{i\pi/3}\quad\text{or}\quad e^{-i\pi/3}.
$$

Take a nonzero horizontal solution belonging to either eigenvalue. It satisfies

$$
Y(2\pi)=\mu Y(0),\qquad |\mu|=1,\qquad \mu\ne1.
\tag{3}
$$

The based circle trace agrees with the central pair trace; changing the stem only conjugates its monodromy.

## Selfadjoint inverse derivative

On the Hilbert space of vector functions with the unitary boundary condition (3), let \(\partial_\mu=d/dt\). Its Sobolev domain is

$$
\{Y\in H^1([0,2\pi];\mathbb C^2):
Y(2\pi)=\mu Y(0)\}.
$$

Integration by parts gives \(\partial_\mu^*=-\partial_\mu\). Since \(\mu\ne1\), the derivative has no constant kernel and has a bounded inverse. Equivalently, its scalar Fourier eigenvalues are \(i(n+\alpha)\), where \(\alpha=\pm1/6\).

Set

$$
Q=\begin{pmatrix}0&1\\-1&0\end{pmatrix},
\qquad
\sigma_3=\begin{pmatrix}1&0\\0&-1\end{pmatrix},
\qquad
H=Q\partial_\mu^{-1}.
$$

The constant matrix \(Q\) commutes with the derivative and its inverse. Both \(Q\) and \(\partial_\mu^{-1}\) are skew-adjoint. Therefore

$$
\boxed{\quad H^*=H.\quad}
$$

Let \(Z=Y'\). Multiplying the two equations in (1) by \(\sigma_3\) gives the exact pencil equation

$$
\boxed{
(\zeta I+\sin t\,\sigma_3)Z=\eta HZ.
}
\tag{4}
$$

No positivity of \(H\) is asserted or needed; it is generally indefinite.

Taking the Hermitian inner product with \(Z\), define

$$
D=\langle Z,Z\rangle>0,\qquad
C=\langle Z,\sin t\,\sigma_3Z\rangle\in\mathbb R,\qquad
A=\langle Z,HZ\rangle\in\mathbb R.
$$

The strict positivity of \(D\) follows because a constant nonzero solution cannot have the nontrivial multiplier \(\mu\). Moreover

$$
|C|<D.
$$

Indeed, \(|\sin t|<1\) except at a set of measure zero, and a nonzero square-integrable \(Z\) cannot be supported on that set. Equation (4) now reduces to

$$
\boxed{\quad \zeta D+C=\eta A.\quad}
\tag{5}
$$

## Real-parameter representation of the energy

Write \(q=re^{i\phi}\), with \(0<r<1\) and \(0<\phi<\pi\). Then

$$
\zeta=a+ib,
$$

where

$$
a=\frac{r^{-1/2}+r^{1/2}}2\sin\frac\phi2>0,
\qquad
b=\frac{r^{-1/2}-r^{1/2}}2\cos\frac\phi2>0.
$$

Thus \(\zeta\) is in the open first quadrant. Taking imaginary parts of (5) shows \(A\ne0\). Put

$$
c=\frac CD\in(-1,1),\qquad
a_0=\frac AD\in\mathbb R\setminus\{0\},
\qquad
K=\frac1{a_0^2}>0.
$$

Every central unitary-Floquet solution satisfies the exact representation

$$
\boxed{
\eta=\frac{\zeta+c}{a_0},\qquad
\Lambda=K(\zeta+c)^2,\qquad
h=K\frac{(\zeta+c)^2}{1-\zeta^2},
\quad -1<c<1.
}
\tag{6}
$$

The real number \(c\) depends on the solution. Formula (6) is a necessary numerical-range restriction, not a parametrization of all eigenvalues.

## Separation of the two imaginary-part conditions

From (6),

$$
\operatorname{Im}\Lambda=2Kb(a+c).
\tag{7}
$$

Suppose \(\operatorname{Im}\Lambda\le0\). Then \(c\le-a<0\). Since \(c>-1\), this also gives \(a<1\), and hence

$$
1+ac>0.
$$

A direct calculation gives

$$
\boxed{
\operatorname{Im}h
=\frac{2Kb\bigl[(a+c)(1+ac)+cb^2\bigr]}
{|1-\zeta^2|^2}.
}
\tag{8}
$$

The first term in brackets is nonpositive, and the second is strictly negative. Consequently \(\operatorname{Im}h<0\), proving the stated obstruction.

The argument requires both imaginary-part conditions. It neither assumes nor proves that \(\operatorname{Im}h\) has the same sign for all Floquet branches.

## Real parameter and conjugation

For \(0<q<1\), one has \(\zeta=ib\), with \(b>0\), and the same selfadjoint identity still gives (6). If \(h\) were positive real, then \(\Lambda=(1+b^2)h\) would also be positive real. Its imaginary part forces \(c=0\), but then \(\Lambda=-Kb^2<0\), a contradiction. Thus

$$
0<q<1,\quad h>0
\quad\Longrightarrow\quad
\operatorname{tr}(M_{-q}M_q)\ne1.
$$

For \(\operatorname{Im}q<0\), complex conjugation gives the reflected statement

$$
\operatorname{Im}\Lambda\ge0
\quad\Longrightarrow\quad
\operatorname{Im}h>0.
$$

Therefore the central trace-one condition is incompatible with the corresponding lower-half-plane right-interval sector as well.

## Scope of the exclusion

Combining this central result with the right-interval energy statement

$$
\begin{cases}
\operatorname{Im}h>0,\quad
\operatorname{Im}\Lambda<0,
&\operatorname{Im}q>0,\\
h>0,
&0<q<1,\\
\operatorname{Im}h<0,\quad
\operatorname{Im}\Lambda>0,
&\operatorname{Im}q<0
\end{cases}
$$

excludes simultaneous right-interval analyticity and central trace one throughout

$$
0<|q|<1,\qquad q\notin(-\infty,0].
$$

The central proof above is complete on its own; this combined corollary uses the separate right-interval statement. Applying the exclusion to the original moment problem additionally uses the necessity of the soft Fuchsian connection and the marked monodromy matching established in the companion notes. It does not address a contour continuation outside that construction or the original signed-coefficient asymptotics.
