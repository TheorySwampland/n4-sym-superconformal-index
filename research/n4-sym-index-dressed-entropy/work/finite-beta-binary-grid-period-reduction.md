# Exact period reduction of the midpoint binary packet

Date: 2026-10-20. At the exact folded midpoint grid, the naive full-angle binary packet has a finite difference primitive. Its closed period reduces to three simple torsion residues and a pair of equal scalar-source residues. The selected-flavor poles introduced by the binary multiplier cancel explicitly in the primitive. A common contour indentation gives incidence minus one for each torsion class. This is an exact finite-regulator identity; it does not identify the naive period with the corrected physical packet or prove that the displayed residue sum is nonzero. The deduction awaits independent review.

The general period-current mechanism is already present in [Bethe current closure](finite-beta-bethe-current-closure.md), especially its shift identity and pole-clearing construction. The [continuous period formula](finite-beta-continuous-period-jet.md) likewise retains source and period corrections, while [the oriented scalar contour](finite-beta-oriented-contour.md) keeps the original source under contour transport. The new content here is the finite midpoint-orbit primitive, its exact three-torsion divisor, and its pole inventory on this particular full-angle shell.

## Midpoint difference

Keep the complete physical \(W,R\), parameters \(p,t,v\), and actual regulator \(\delta=\beta/N^2\) from [the binary strip note](finite-beta-binary-core-strip-saddle.md). Set

$$
K=N-1,\qquad
\rho=e^{L/K},\qquad
w=p/v,\qquad w^2=t,\qquad X=z\sqrt\rho,
\tag{1}
$$

with the displayed exponential branches. Define

$$
F(z)=\prod_{j=0}^{K-1}W(z\rho^{-j-1/2}),\qquad
P(z)=\prod_{j=0}^{K-1}[1+R(z\rho^{-j-1/2})],\qquad H(z)=F(z)P(z).
\tag{2}
$$

Thus \(H\) is the complete naive binary source at the exact grid, with its common core-only weight divided out. The midpoint identities give

$$
P(\rho z)=P(z),\qquad
H(\rho z)=r(z)H(z),\qquad r(z)=R(z\sqrt\rho).
\tag{3}
$$

Put

$$
A(z)=\prod_{\ell=0}^{K-1}r(\rho^\ell z),\qquad
S(z)=\sum_{\ell=0}^{K-1}\prod_{h=0}^{\ell-1}r(\rho^h z).
\tag{4}
$$

The empty product is one. Since \(r(pz)=r(z)\), \(A\) is \(\rho\)-periodic and

$$
r(z)S(\rho z)=S(z)-1+A(z).
\tag{5}
$$

Consequently

$$
\boxed{
G(z)=\frac{S(z)H(z)}{A(z)-1}
=\frac{T_K(z)}{A(z)-1},\qquad
T_K(z)=\sum_{\ell=0}^{K-1}H(\rho^\ell z),\qquad
G(\rho z)-G(z)=H(z).}
\tag{6}
$$

These are identities of meromorphic functions, including at apparent intermediate singularities.

## Three torsion points

Theta multiplication gives

$$
A(z)=
\frac{\theta(tX;\rho)\theta(X/w;\rho)^2}
{\theta(X/t;\rho)\theta(wX;\rho)^2}.
\tag{7}
$$

Write

$$
D(X)=\theta(X/t;\rho)\theta(wX;\rho)^2,\qquad d_0=D(1).
\tag{8}
$$

There is an exact cleared expression

$$
\boxed{
A(z)-1=
-d_0\,\frac{X\theta(X^2;\rho)}
{\theta(X;\rho)D(X)}.}
\tag{9}
$$

To verify it, both sides are elliptic in \(X\) modulo \(\rho\). Their poles are the simple point \(t\) and the double point \(w^{-1}\). The three zeros are the nontrivial two-torsion points \(X=-1,\sqrt\rho,-\sqrt\rho\). Equivalently, the Weierstrass representation of the degree-three multiplier makes \(A=1\) the equation \(\wp'=0\). At \(X=1\), the removable theta quotient in (9) has value \(2\), and \(A=-1\), fixing the constant.

At the actual regulator these poles are distinct and none is a two-torsion point. For example, a collision \(t^2=\rho^n\) would require \(n=2K/N^2\), a nonzero number strictly between zero and one for large \(N\). The analogous condition for \(w^{\pm1}\) is equally impossible. Thus all three zeros of \(A-1\) are simple.

Their classes in the original variable can be represented by

$$
z=1,\qquad z=-1,\qquad z=-\sqrt\rho.
\tag{10}
$$

The third representative is equivalent to \(-\rho^{-1/2}\) modulo \(\rho\). The complete gamma source is holomorphic at these classes: its possible source divisors are in the distinct classes listed below. A binary zero can make a residue vanish, but creates no additional pole.

With \(\dot A=z\partial_zA\), define

$$
\boxed{
\mathfrak r_\zeta=
\operatorname*{Res}_{z=\zeta}G(z)\frac{dz}{z}
=\frac{T_K(\zeta)}{\dot A(\zeta)},\qquad
\zeta\in\{1,-1,-\sqrt\rho\}.}
\tag{11}
$$

For a representative \(X_\zeta=\zeta\sqrt\rho\) satisfying \(X_\zeta^2\in\rho^{\mathbb Z}\) but \(X_\zeta\notin\rho^{\mathbb Z}\), the denominator is explicitly

$$
\dot A(\zeta)=
-\frac{2d_0 X_\zeta^3\theta'(X_\zeta^2;\rho)}
{\theta(X_\zeta;\rho)D(X_\zeta)}.
\tag{12}
$$

Both \(\dot A\) and the residue in (11) are invariant under changing \(\zeta\) by a power of \(\rho\). Indeed, (6) implies
\(T_K(\rho z)=T_K(z)+(A(z)-1)H(z)\).
The [strip torsion-residue calculation](finite-beta-binary-core-strip-bethe-residue.md) evaluates the signed large-\(K\) behavior of \(\mathfrak r_1\); no estimate of the other residues is imported here.

## Cancellation of multiplier poles

Let \(b_*=p^\zeta\) and \(C_\theta\) denote the exact extra-root parameter and normalization of [the elliptic lift-factor calculation](finite-beta-one-lift-elliptic-root.md). Its finite theta product is

$$
P(z)=C_\theta^K
\frac{\theta(X;\rho)\theta(b_*X;\rho)\theta(X/b_*;\rho)}
D(X).
\tag{13}
$$

Combining (6), (9), and (13) gives

$$
\boxed{
G(z)=Q(X)\sum_{\ell=0}^{K-1}F(\rho^\ell z),\qquad
Q(X)=-
\frac{C_\theta^K}{d_0}
\frac{\theta(X;\rho)^2\theta(b_*X;\rho)\theta(X/b_*;\rho)}
{X\theta(X^2;\rho)}.}
\tag{14}
$$

The apparent singularities at \(X\in\rho^{\mathbb Z}\) are removable. Thus the only poles of \(Q\) are the three torsion classes. In particular, neither the scalar nor the doubled-flavor denominator of the binary multiplier remains in (14).

For explicit source bookkeeping, gamma multiplication gives, with \(\Gamma_{\rho,p}(x)=\Gamma_e(x;\rho,p)\),

$$
F(z)=
\frac{\Gamma_{\rho,p}(tX/p)\Gamma_{\rho,p}(t\rho/X)
\Gamma_{\rho,p}(vX/p)^2\Gamma_{\rho,p}(v\rho/X)^2}
{\Gamma_{\rho,p}(X/p)\Gamma_{\rho,p}(\rho/X)}.
\tag{15}
$$

The vector denominator contributes no poles in the original paired expression. Every remaining source pole is therefore in one of the four classes

$$
X=t\rho^{\mathbb Z},\quad
X=t^{-1}\rho^{\mathbb Z},\quad
X=v\rho^{\mathbb Z},\quad
X=v^{-1}\rho^{\mathbb Z}.
\tag{16}
$$

Equation (14) determines the actual order after cancellations; merely listing the poles of \(P\) would give the wrong inventory.

## The physical full-angle shell

Let \(C=\Gamma\cup D\) be the naive closed profile, positively oriented in angle, with

$$
h_C(\theta)=
\begin{cases}
\beta\theta/\gamma,&-\gamma\le\theta\le\gamma,\\
\beta(5-\theta/\gamma)/4,&\gamma\le\theta\le9\gamma.
\end{cases}
\tag{17}
$$

The translated contour \(\rho C\) has height
\(h_C(\theta+\gamma/K)-\beta/K\). It lies inside or coincides with \(C\).
On the cap away from its endpoint wedges,

$$
h_C(\theta)-h_{\rho C}(\theta)=\frac{5\beta}{4K}.
\tag{18}
$$

On the common strip the difference is zero; the two endpoint wedges interpolate linearly between zero and (18).

The primitive \(G\) has torsion poles on these boundaries, so its contour integrals require a common prescription. Replace both contours by \(e^\varepsilon C\) and \(e^\varepsilon\rho C\), with the same sufficiently small nonzero real \(\varepsilon\), apply the ordinary residue theorem, and then let \(\varepsilon\to0\). The source poles have nonzero clearance, so this moves no source pole across a boundary.

For \(\varepsilon>0\), the positive shell \(e^\varepsilon C-e^\varepsilon\rho C\) contains torsion representatives

$$
\{p^{-1},-1,-\sqrt\rho\}.
\tag{19}
$$

For \(\varepsilon<0\), the representatives are

$$
\{p\rho,-\rho,-\sqrt\rho\}.
\tag{20}
$$

The residues agree class by class, by (11). There is one copy of each class, including the positive class whose other representatives lie on the canceled strip. No half-residue convention is needed.

In the additive coordinate \(u=\log z/L\), the remaining cell has vectors \(1/K\) and \(2+2\pi i/L\). Since \(2=2K/K\), these generate exactly the lattice \(\langle1/K,2\pi i/L\rangle\), with index one. The boundary \(\rho C-C\) is clockwise in this coordinate because \(\operatorname{Im}(2\pi i/L)<0\). This agrees with the minus sign obtained directly from (6):

$$
\int_C H(z)\frac{dz}{2\pi iz}
=\int_{\rho C-C}G(z)\frac{dz}{2\pi iz}.
\tag{21}
$$

## The two scalar source residues

Put

$$
q_-=-\frac35-\frac{4\delta}{5\beta},\qquad
m=\left\lfloor Kq_-+\frac12\right\rfloor+1,\qquad
z_s=t\rho^{m-1/2}.
\tag{22}
$$

The half-grid arithmetic makes the defining interval strict:

$$
q_-<\frac{m-1/2}{K}<q_-+\frac1K.
\tag{23}
$$

This is the unique member of the scalar class \(X=t\rho^{\mathbb Z}\) in the open positive shell. The other scalar member is \(\rho/z_s\). Both are separated from the shell boundaries by \(c/K\) for large \(N\).

There are no doubled-flavor source poles in this shell after (14). Indeed, the member of the \(v\)-class would have
\(z=vp^q\), \(q=-6/5+O(K^{-1})\). For every shift \(\rho^\ell z\), \(0\le\ell<K\), its corresponding \(q\) remains negative, so no inward \(v\)-pole of the unlifted \(F\) is reached. In the reciprocal class \(q=6/5+O(K^{-1})\) remains greater than one under all these shifts, excluding every outward \(v\)-pole. This also follows immediately from (15).

At \(z_s\), the terms \(F(\rho^\ell z)\) which are singular have only simple scalar poles. Define

$$
M=m+K-1,\qquad
r_\delta=\lim_{x\to t}(1-t/x)W(x).
\tag{24}
$$

For sufficiently large \(N\), \(0<M<K\). Taking the residue of (14) gives the explicit coefficient

$$
\boxed{
\begin{aligned}
\mathfrak r_s
&=\operatorname*{Res}_{z=z_s}G(z)\frac{dz}{z}\\
&=Q(t)\,r_\delta
\sum_{n=1}^{M}
\prod_{\substack{0\le k<K\\k\ne n-1}}
W(t\rho^{n-1-k}),\\
Q(t)
&=C_\theta^K
\frac{\theta(t;\rho)\theta(b_*t;\rho)\theta(t/b_*;\rho)}
{\theta(t^2;\rho)\theta(w;\rho)^2}.
\end{aligned}}
\tag{25}
$$

The scalar coefficient \(r_\delta\) is the full finite-regulator coefficient given explicitly in [contact completion](finite-beta-binary-core-contact-completion.md). All factors in (25) are finite. The formula allows signed cancellation: if \(\mathfrak r_s=0\), the corresponding possible simple pole is removable.

The exact reflection of the binary source is \(H(1/z)=H(z)\). Combining it with (6) gives

$$
G(1/z)=-G(z)-H(z),\qquad
\boxed{G(\rho/z)=-G(z).}
\tag{26}
$$

Consequently the logarithmic form \(G(z)\,dz/z\) is invariant under \(z\mapsto\rho/z\), and the two scalar residues are equal. They do not cancel by orientation.

Equations (11), (21), and (25) therefore give the finite reduction

$$
\boxed{
\int_C H(z)\frac{dz}{2\pi iz}
=-\mathfrak r_1-\mathfrak r_{-1}
-\mathfrak r_{-\sqrt\rho}-2\mathfrak r_s.}
\tag{27}
$$

The three torsion terms and the possible scalar-source term are all retained. No relative size or nonvanishing of their sum is asserted.

## Scope

Equation (27) concerns the exact midpoint grid and its naive full-angle product contour. The actual physical binary packet additionally has the scalar fusion and core-box boundary terms in [contact completion](finite-beta-binary-core-contact-completion.md). Those terms are not replaced by the residues in (27). Stability of this reduction after the folded core boxes are integrated is also a separate question.

Thus the finite difference equation does not force the full period to vanish, and it does not by itself supply a physical lower bound. It replaces the naive period by an explicit finite signed residue expression whose remaining terms can now be compared without discarding the source poles or the boundary incidence.
