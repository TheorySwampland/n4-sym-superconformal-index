# Chiral-wall residue and fusion

Date: 2026-10-16. This note gives exact residue identities for the wall obstructing the compact-contour argument in [contour-tail.md](contour-tail.md). A first residue produces an ordinary lower-rank core with an explicit fused insertion. Vandermonde zeros bound the number of eigenvalues that can be captured at a fixed pole. The complete one-coordinate pole ladder has an exact local resummation in terms of moving Bethe poles. These statements preserve the remaining signed core integral.

They do not give a uniform bound for the entire wall ladder or an actual-index canonical lower bound. In particular, the Chern–Simons Gaussian has modulus one at the wall poles. Decay on a displaced completion ray cannot be assigned to the residues on the imaginary axis.

## Pair kernel

Use the equal-angular slice \(p=q\), with \(|p|<1\). Write

\[
a=x_1,\qquad b=x_2,\qquad c=x_3,\qquad abc=p^2,
\]

and abbreviate \(\Gamma(z)=\Gamma(z;p,p)\), \(\theta(z)=\theta(z;p)\), and \(K=(p;p)_\infty\). The full unordered-pair kernel is

\[
F(z)=\frac{\Gamma(az)\Gamma(a/z)\Gamma(bz)\Gamma(b/z)
\Gamma(cz)\Gamma(c/z)}{\Gamma(z)\Gamma(1/z)}.
\tag{1}
\]

The vector factor is \(-z^{-1}\theta(z)^2\), so it introduces no additive-holonomy poles. The elementary identities used below are

\[
\Gamma(pz)=\theta(z)\Gamma(z),\qquad
\Gamma(z)\Gamma(p^2/z)=1,\qquad
\theta(pz)=-z^{-1}\theta(z).
\tag{2}
\]

They are the same exact elliptic identities used in [cardy-lower.md](cardy-lower.md); a primary-source convention is [González Lezcano–Hong–Liu–Pando Zayas, Appendix A](https://arxiv.org/html/2007.12604v3#A1).

## First-pole fusion

Mark an external eigenvalue \(z_e=Z\). At the first \(a\)-pole, an integrated eigenvalue satisfies \(z_i=Z/a\). For another eigenvalue \(z_j\), put \(z=Z/z_j\). Four cancellations from (2) give the exact identity

\[
\boxed{
F(z)F(z/a)=G_a(z)
:={\Gamma(az)\Gamma(bz/a)\Gamma(cz/a)
\Gamma(a^2/z)\Gamma(b/z)\Gamma(c/z)
\over\Gamma(z/a)\Gamma(1/z)}.
}
\tag{3}
\]

Equivalently, with \(z=\sqrt a\,w\),

\[
G_a(\sqrt a\,w)
=\frac{\Gamma(a^{3/2}w^{\pm})
\Gamma((b/\sqrt a)w^{\pm})
\Gamma((c/\sqrt a)w^{\pm})}
{\Gamma(a^{-1/2}w^{\pm})}.
\tag{4}
\]

Here a superscript \(\pm\) denotes the product at the two reciprocal arguments. Thus the remaining integrand has an ordinary rank-\(N-2\) core, coupled to a fused pair through \(G_a\), with the fused center still an integration variable if the marked external eigenvalue is integrated. It does not generically become an ordinary rank-\(N-1\) index: the denominator in (4) has the shifted parameter \(a^{-1/2}\).

For generic split flavors the first pole is simple. In the additive coordinate \(h=u_i-u_e+\Delta_1\),

\[
F(a^{-1}e^{2\pi ih})=\frac{C_a}{h}+O(1),
\qquad
C_a=-\frac{\Gamma(a^2)\Gamma(b/a)\Gamma(c/a)}
{2\pi iK^2\Gamma(a^{-1})\Gamma(a)\Gamma(b)\Gamma(c)}.
\tag{5}
\]

The factors in (5) are generically nonzero. Relative to the usual rank-\(N-1\) Cartan/Weyl normalization, the marked-pair scalar multiplying (3) is

\[
-\frac1N\frac{\Gamma(a^2)\Gamma(b/a)\Gamma(c/a)}{\Gamma(a^{-1})}.
\tag{6}
\]

The displayed sign corresponds to \(2\pi i\) times the additive residue; the orientation of an actual crossing can reverse it.

At equal flavors \(a=b=c\), \(a^3=p^2\). The first pair of gamma functions in (4) cancels by reflection, leaving

\[
G_a(\sqrt a\,w)
=\frac{\Gamma(\sqrt a\,w^{\pm})^2}
{\Gamma(a^{-1/2}w^{\pm})}.
\tag{7}
\]

This simplification is exact, but (7) still has a chiral pole ladder. Fusion does not turn it into a holomorphic insertion on the entire imaginary root torus.

## Exact pole ladder

Define the elliptic multiplier

\[
B(z)=-z^{-1}\frac{\theta(a/z)\theta(b/z)\theta(c/z)}
{\theta(az)\theta(bz)\theta(cz)}.
\tag{8}
\]

Balancing in (2) gives

\[
\boxed{B(pz)=B(z),\qquad F(p^{-m}z)=B(z)^mF(z),\quad m\in\mathbb Z.}
\tag{9}
\]

For example, the three chiral shift factors in \(F(p^{-1}z)/F(z)\) give \(-p/z^3\) times the theta ratio in (8), and the vector shift supplies \(z^2/p\). Their product is precisely (8).

For the eliminated coordinate write \(z_i/Z=p^{-m}y\), and set \(R_j=Z/z_j\) for all other core eigenvalues. Its entire coordinate-dependent integrand is

\[
f(y)H(y)^m,
\qquad
f(y)=F(y)\prod_jF(yR_j),\qquad
H(y)=B(y)\prod_jB(yR_j).
\tag{10}
\]

Factors independent of \(y\), including \(\prod_jF(R_j)\), remain outside. In particular the fused interaction at the \(m\)-th pole is

\[
G_{a,m}(z)=G_a(z)B(z/a)^m.
\tag{11}
\]

The multiplier in (10) is the explicit Bethe multiplier for this coordinate. Equation (9) is an identity of the original meromorphic integrand, without a Cardy approximation.

At a generic split-flavor first pole, \(B(a^{-1}e^{2\pi ih})=D_a/h+O(1)\), with

\[
D_a=\frac{\theta(a^2)\theta(b)\theta(c)}
{2\pi iK^2\theta(b/a)\theta(c/a)}.
\tag{12}
\]

Consequently the \(m\)-th pole has order \(m+1\), even for split flavors: the two angular nomes coincide. At equal flavors, both \(F\) and \(B\) have order three at the first pole, and the \(m\)-th pole has order \(3(m+1)\).

These orders assume the remaining coordinates avoid additional divisors. The residue identities extend meromorphically in those remaining coordinates; intersecting divisors must be handled together rather than silently declared regular.

## A finite pole packet

There is an exact bound on the number of eigenvalues that can be captured at the same pole. Suppose that the one-body wall factor has a pole of order \(d\) at an additive coordinate \(h=0\). Near a packet of \(k\) captured eigenvalues, the full integrand, including the pair interactions among the captured particles, has the form

\[
\prod_{i=1}^{k}h_i^{-d}\,
\Delta(h)^2\,\mathcal H(h_1,\ldots,h_k),
\qquad
\Delta(h)=\prod_{i<j}(h_i-h_j),
\tag{13}
\]

where \(\mathcal H\) is holomorphic at the packet. The quadratic zero of each pair follows from the theta vector factor in (1); all its other factors are regular at coincident core eigenvalues.

The product residue in (13) extracts total Taylor degree

\[
k(d-1)-k(k-1)=k(d-k)
\tag{14}
\]

from \(\mathcal H\). Therefore

\[
\boxed{\operatorname{Res}_{h_1=\cdots=h_k=0}(13)=0\quad(k>d).}
\tag{15}
\]

At maximal occupancy \(k=d\), no derivative of \(\mathcal H\) remains:

\[
\boxed{
\operatorname{Res}_{h_1=\cdots=h_d=0}(13)
=(-1)^{d(d-1)/2}d!\,\mathcal H(0).
}
\tag{16}
\]

The coefficient in (16) is the coefficient of \(\prod_i h_i^{d-1}\) in \(\Delta(h)^2\). Expanding the two Vandermonde determinants gives the stated \(d!\) and sign.

For the first equal-flavor wall pole, \(d=3\). Thus at most three core eigenvalues can be captured there; the triple packet is an exact evaluation rather than a high derivative. The remaining insertion in this maximal packet is proportional to

\[
\prod_j F(R_j)F(R_j/a)^3
\tag{17}
\]

times the ordinary pair kernel of the untouched core. The one- and two-particle packets involve total derivative order two, as (14) shows. These are lower-rank signed integrals with explicit insertions, not positive measures.

For a Cauchy radius \(r\) inside the holomorphy domain of \(\mathcal H\), (13) also gives

\[
\left|\operatorname{Res}(13)\right|
\le 2^{k(k-1)}r^{-k(d-k)}
\sup_{|h_1|=\cdots=|h_k|=r}|\mathcal H(h)|.
\tag{18}
\]

The remaining core may be integrated **before** defining \(\mathcal H\), provided its contour is fixed and the integrated function is holomorphic on this polydisk. Thus (18) can retain all cancellation in that signed core. At a fixed finite set of ladder poles, the orders \(d\), allowable \(k\), and Cauchy powers are independent of \(N\); the choices of captured labels contribute at most \(N^k\). This gives only a polynomial-in-rank overhead to a bound on the reduced signed core. It does not supply that bound when the fused insertion still has unhandled poles.

There is an additional selection rule across different poles of the same ladder. From (8), \(B(1)=-1\), so (9) preserves the order-two zero of \(F\) at every \(p^\ell\). If \(k\) captured particles are at ladder positions \(m_1,\ldots,m_k\), the pair zeros still provide the full \(\Delta(h)^2\). A necessary condition for a nonzero joint residue is consequently

\[
\sum_{i=1}^k d_{m_i}\ge k^2.
\tag{19}
\]

At equal flavors this becomes

\[
\sum_{i=1}^k m_i\ge\frac{k^2}{3}-k.
\tag{20}
\]

Thus a macroscopic capture cannot be assembled from a fixed initial segment of the pole ladder. Equation (20) is a vanishing criterion, not an estimate of the surviving high-ladder contribution.

Finite fusion also does not terminate the ladder. After \(k\) particles have been fused at the first pole, the remaining one-body pole at level \(m\) has order

\[
3(m+1)-2k
\tag{21}
\]

when this number is positive; a negative value indicates a zero. For \(k=3\), the first two levels are removed, but level two already has a pole of order three.

The exact signed Chern–Simons level after fusion can nevertheless be determined on a strict modular cell. Let the original external particle have bracket \(L(t)=1/3+s\), where \(s>0\) is small. A captured particle at any ladder height has

\[
L(t-\Delta-m\tau)=s.
\]

Take the remaining core sufficiently narrow compared with \(s\). The original external particle then contributes level \(-2\), while every captured particle is still near the core and contributes \(+1\), using the exact finite-potential level calculation in [contour-tail.md](contour-tail.md). After \(k\) captures the remaining rank is \(n=N-1-k\), and its signed level is

\[
K_{\mathrm{signed}}=n+k-2=N-3.
\]

For the first packet, \(k=0,1\) therefore have rank above the positive level, \(k=2\) is saturated, and \(k=3\) has one hole. The analytic periodic completions of the first two cases vanish by the finite Gauss quadrature; the latter two are within its contraction regime. This is a statement on the strict cell where its holomorphy assumptions hold. The necessary core width is less than \(s\), so the analytic domain collapses as \(s\downarrow0\). The higher poles in (21) prevent extending this observation into a uniform estimate at the actual wall without further work.

## Local resummation of one ladder

Fix generic remaining coordinates. Let \(d\) be the first-pole order, and write the germs in (10) as

\[
f(h)=C(h)/h^d,\qquad H(h)=D(h)/h^d,
\tag{22}
\]

where \(C,D\) are holomorphic and \(D(0)\ne0\). The additive coordinate at the actual \(m\)-th pole is \(u_i=u_e-\Delta_1-m\tau+h\). Its residue is

\[
R_m=\operatorname{Res}_{h=0}
\frac{C(h)D(h)^m}{h^{d(m+1)}}\,dh.
\tag{23}
\]

Choose a small circle \(|h|=r\) enclosing no other divisor. For

\[
|s|\max_{|h|=r}|D(h)/h^d|<1,
\]

the ladder series converges and sums exactly:

\[
\boxed{
\sum_{m\ge0}s^mR_m
=\frac1{2\pi i}\oint_{|h|=r}
\frac{C(h)}{h^d-sD(h)}\,dh.
}
\tag{24}
\]

For sufficiently small nonzero \(s\), the denominator has \(d\) local roots, counted with multiplicity. If they are simple, the right side is

\[
\sum_{h_\nu^d=sD(h_\nu)}
\frac{C(h_\nu)}{d h_\nu^{d-1}-sD'(h_\nu)}.
\tag{25}
\]

The symmetric sum is analytic in \(s\), even though the separate roots generally have Puiseux expansions. For a split simple pole, (25) reduces to

\[
\frac{C(h_s)}{1-sD'(h_s)},\qquad h_s=sD(h_s),\quad h_0=0.
\tag{26}
\]

The moving poles satisfy \(H(h_\nu)=1/s\). This gives an exact local connection between the residue ladder and Bethe poles, including their Jacobian. It also specifies what must be proved before setting \(s=1\): continuation of the required collection of roots and its contour, a nondegenerate or correctly resolved Jacobian, and control of all divisors crossed along that continuation. The small-\(s\) identity alone proves none of these global statements.

The elementary bound behind (24) is

\[
|R_m|\le r^{1-d}\sup_{|h|=r}|C(h)|
\left[\sup_{|h|=r}|D(h)|/r^d\right]^m.
\tag{27}
\]

The bracket in (27) is not known to be below one, uniformly in rank or otherwise, at the physical parameter. In particular, the complete product over the remaining core in (10) cannot be discarded when judging ladder convergence.

## A pole-free external rectangle

There is a useful exact deformation before completing the core. It relocates the wall difficulty but does not remove it.

Use the parameters of [contour-tail.md](contour-tail.md):

\[
\tau=b\left(-\frac1{\sqrt3}+i\right),\qquad
\Delta=\frac{1+2\tau}{3},\qquad b>0,
\]

and define the real modular bracket functional

\[
L(t)=\operatorname{Re}t+\frac{\operatorname{Im}t}{\sqrt3}.
\tag{28}
\]

Keep the core coordinates real in \([-\delta,\delta]\). For an external coordinate near the positive wall, consider the rectangle

\[
\operatorname{Re}t\in[1/3-\rho,1/3+\rho],
\qquad \operatorname{Im}t\in[-H,0],
\qquad \delta+\rho+H/\sqrt3<1/3.
\tag{29}
\]

No core–external pair has a pole in this rectangle. Indeed one chiral family is

\[
t=u+\Delta+m\tau+\ell,\qquad m\ge0,
\]

which lies above the real axis. The other family has \(L(t-u)=-1/3+\ell\), while (29) keeps \(L(t-u)\) strictly between zero and \(2/3\). The vector factor is entire. Hence the upper real segment equals the lower horizontal segment plus its two vertical connecting segments, as integration chains. The same identity holds after integrating the compact real core, because the deformation is uniformly pole-free there. Other external–external interactions require their own check; they are not included in this assertion.

The lower horizontal segment can be placed a fixed bracket distance below the positive wall by taking \(H/\sqrt3>\rho+2\delta\). The subsequent core completion is then pole-free with respect to that segment. At the negative wall the reflected construction moves the external coordinate upward.

A connector returning to an undeformed endpoint can still cross \(L(t)=1/3\). If this happens at

\[
t=\frac13+\frac{H_0}{\sqrt3}-iH_0,
\]

then the first core pole and its ladder are relocated to

\[
\boxed{
\lambda_m=\frac{i(t-\Delta-m\tau)}{\tau}
=-i\left(m+\frac23+\frac{H_0}{\operatorname{Im}\tau}\right),
\quad m\ge0.
}
\tag{30}
\]

The wall can therefore be moved to large imaginary \(\lambda\) while keeping the original external deformation pole-free against the compact core. Nevertheless every pole in (30) still has \(\operatorname{Re}\lambda=0\), and

\[
\left|e^{-\pi iN\lambda_m^2}\right|=1.
\tag{31}
\]

The suppression on a bent ray with \(\operatorname{Re}\lambda\ne0\) does not imply the same bound for a residue on (30). A horizontal connector toward the pole axis can lose that suppression. Any use of the routing must retain the original external polynomial action deficit, or group the residues with the connecting contour so that their cancellation is still controlled.

Moving positive- and negative-wall groups in opposite imaginary directions can also meet their mutual chiral divisors. The rectangle argument is therefore not a global simultaneous contour prescription for all external particles.

## Consequence for the lower-bound route

The exact finite-pole calculation is now reduced to lower-rank signed cores with explicit fused insertions and finite derivatives. For a fixed finite ladder, (15)–(18) show that residue extraction itself adds only polynomial rank costs, once an appropriate bound for those lower-rank signed cores is available. The selection rule (20) constrains any macroscopic residue packet. These results avoid replacing the remaining core by its exponentially larger continuous total variation.

The required uniform estimate is still missing. The fused insertion retains infinitely many wall poles, the local ladder resummation (24) has not been continued to its physical value with controlled remainder, and the connector in (30) cannot be bounded term by term from the Gaussian. Thus neither a complete wall contribution estimate nor a positive canonical pressure for the exact index follows from the present identities.
