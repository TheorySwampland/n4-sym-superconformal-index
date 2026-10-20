# A physical special mixed boundary and its primitive

Date: 2026-10-20. The actual rank-three scalar base has a resolved mixed boundary on which \(A_1=\infty\) while \(A_2\equiv1\). At the special twist \(\boldsymbol\kappa=\mathbf1\), the complete Bethe form is holomorphic on this boundary, even though the finite denominator \(1-A_2\) vanishes there. An explicit local primitive vanishes on the infinite boundary and remains holomorphic after further modifications centered at the mixed corner.

The same calculation identifies nontrivial relative data. The primitives normalized at the two mixed ends of the exceptional line differ by the nonzero constant \(C_0\) already carried by the physical scalar capture. Thus local removal of the mixed normal residue does not discard the transition between the two relative primitives. All calculations use the full gamma/theta kernel. The deductions await independent review.

## Physical local source

Use rank \(N=3\), with the balanced parameters

$$
\beta=\frac{\pi}{\sqrt{15}},\qquad
p=e^{-\beta-i\pi/5},\qquad
a=e^{-4\pi i/5-\delta/2},\qquad
t=a^2,\qquad v=p/a,\qquad \delta=\frac{\beta}{9}.
\tag{1}
$$

Let

$$
W(x)=
\frac{\Gamma_e(tx;p,p)\Gamma_e(t/x;p,p)
\Gamma_e(vx;p,p)^2\Gamma_e(v/x;p,p)^2}
{\Gamma_e(x;p,p)\Gamma_e(1/x;p,p)}
$$

and

$$
\mathcal R(x)=
-x\frac{\theta(tx;p)\theta(vx;p)^2}
{\theta(t/x;p)\theta(v/x;p)^2}.
\tag{2}
$$

At the actual scalar base, choose

$$
z_0=1,\qquad z_1=te^u,\qquad z_2=ae^w.
\tag{3}
$$

The complete local top form and the two independent multipliers have the exact factorizations established in [the relative-cap calculation](finite-beta-relative-character-cap.md):

$$
\Omega=\frac{H(u,w)}u\,du\wedge dw,\qquad
A_1=a_0(u,w)\frac{(u-w)^2}{u},\qquad
A_2=b_0(u,w)\frac{w^2}{(u-w)^2},
\tag{4}
$$

where

$$
H(0,0)=H_0\ne0,\qquad
a_0(0,0)=c\ne0,\qquad
b_0(0,0)=1,\qquad
\partial_wb_0(0,0)=-2c.
\tag{5}
$$

The final identity uses the actual continuous rank-three Bethe branch. It is not an assumption about a generic rational model.

For an explicit expression in the full physical functions, put \(P_\infty=(p;p)_\infty\). The theta product and its derivative at one give

$$
c=
aP_\infty^2
\frac{\theta(a^4;p)\theta(a;p)}
{\theta(a^3;p)\theta(a^2;p)^2},
\tag{6}
$$

while

$$
H_0=K_tW(a)^2,\qquad
K_t=
\frac{\Gamma_e(t^2;p,p)\Gamma_e(vt;p,p)^2
\Gamma_e(v/t;p,p)^2}
{P_\infty^2\Gamma_e(t;p,p)\Gamma_e(1/t;p,p)}.
\tag{7}
$$

Here \(K_t\) is the coefficient of \(u^{-1}\) in \(W(te^u)\). All displayed factors are finite and nonzero at (1). Define

$$
C_0=\frac{H_0}{2c}\ne0.
\tag{8}
$$

Forms in this note are unnormalized; a two-dimensional residue or period is divided by \((2\pi i)^2\).

## Exact special form near the infinite end

Use the already resolved scalar chart

$$
u=w^2q.
\tag{9}
$$

Define analytic functions

$$
\begin{aligned}
G(q,w)&=H(w^2q,w),\\
P(q,w)&=a_0(w^2q,w)(1-wq)^2,\\
Q(q,w)&=\frac{b_0(w^2q,w)}{(1-wq)^2},\\
D(q,w)&=\frac{1-Q(q,w)}w.
\end{aligned}
\tag{10}
$$

The final quotient is analytic because \(Q(q,0)=1\). Equations (5) give the exact restrictions

$$
G(q,0)=H_0,\qquad
P(q,0)=c,\qquad
D(q,0)=2(c-q).
\tag{11}
$$

Consequently

$$
\boxed{
\Omega=\frac{G}{q}\,dq\wedge dw,\qquad
A_1=\frac Pq,\qquad
A_2=1-wD.
}
\tag{12}
$$

Near \(q=w=0\), both \(P\) and \(D\) are units. The divisor \(q=0\) is the infinite-\(A_1\) boundary. The exceptional line \(w=0\) has \(A_2\equiv1\), and its generic \(A_1\)-value is \(c/q\).

Set \(\kappa_2=1\), and keep \(\kappa_1\) in a fixed small neighborhood of one. The full twisted form is exactly

$$
\boxed{
\Psi_{\kappa_1,1}
=F_{\kappa_1}(q,w)\frac{dq\wedge dw}{w},
\qquad
F_{\kappa_1}
=\frac{G}{(q-\kappa_1P)D}.
}
\tag{13}
$$

The coefficient \(F_{\kappa_1}\) is holomorphic near the mixed corner. At the physical twist,

$$
F_1(0,0)=-\frac{H_0}{2c^2}\ne0.
\tag{14}
$$

Thus the zero of \(1-A_2\) does not create a pole in the \(q\)-direction. The simple \(w\)-pole is the actual finite Bethe component \(A_2=1\), not a new infinite-boundary pole.

## Actual mixed exceptional divisor

Blow up the corner \(q=w=0\) in the chart

$$
q=wr,\qquad u=w^3r.
\tag{15}
$$

At a generic point of its exceptional divisor \(E_{\mathrm{mix}}=\{w=0\}\), with \(r\ne0,\infty\),

$$
A_1=\frac{P(wr,w)}{wr}\longrightarrow\infty,
\qquad
A_2=1-wD(wr,w)\longrightarrow1.
\tag{16}
$$

The second limiting value is identically one along \(E_{\mathrm{mix}}\). This is precisely a special target excluded by generic-twist transversality.

The complete physical form nevertheless becomes

$$
\boxed{
\pi^*\Psi_{\kappa_1,1}
=F_{\kappa_1}(wr,w)\,dr\wedge dw,
}
\tag{17}
$$

which is holomorphic and nonzero at a generic point of \(E_{\mathrm{mix}}\). For example, at \(\kappa_1=1\) its leading coefficient is the nonzero number (14).

The cancellation can also be read as a valuation calculation in the original variables:

$$
\nu(u)=3,\quad \nu(w)=1,\quad
\nu(A_1)=-1,\quad
\nu(1-A_2)=1,\quad
\nu(\pi^*\Omega)=0.
\tag{18}
$$

The inverse power from \(1-A_1\) compensates exactly for the special zero of \(1-A_2\). The coordinate Jacobian has already been included in \(\nu(\pi^*\Omega)\).

These germs lie in the actual physical one-period cell. The center has \(|z_1|=e^{-\delta}\), \(|z_2|=e^{-\delta/2}\), and both are strictly between \(|p|\) and one. A sufficiently small neighborhood of (3), and hence the local linking cycles used below, remains in that cell.

## Relative primitive

There is an exact primitive that retains the infinite boundary:

$$
L_{\kappa_1}(q,w)=
\int_0^qF_{\kappa_1}(\xi,w)\,d\xi,\qquad
\alpha_0=L_{\kappa_1}(q,w)\frac{dw}{w}.
\tag{19}
$$

The integral is taken inside a sufficiently small simply connected \(q\)-disk. Then

$$
\boxed{
d\alpha_0=\Psi_{\kappa_1,1},\qquad
L_{\kappa_1}(0,w)=0.
}
\tag{20}
$$

The second identity is a relative normalization on the infinite boundary \(q=0\). Since \(L_{\kappa_1}=q\,\widetilde L_{\kappa_1}\) with \(\widetilde L_{\kappa_1}\) holomorphic, the pullback to (15) is

$$
\pi^*\alpha_0=
r\,\widetilde L_{\kappa_1}(wr,w)\,dw,
\tag{21}
$$

which is holomorphic.

This conclusion covers every further divisor centered at \(q=w=0\), not only the first blowup. For such a divisorial valuation, \(\nu(q)=m\ge1\). The pullback of \(dw/w\) has at most a logarithmic normal pole, while the factor \(q\) has order \(m\). Hence the pullback of \(\alpha_0\) has no pole along that divisor, and neither does its differential. This is a divisorial statement at the mixed boundary; the strict transform of the remaining finite Bethe divisor is retained. It supplies a concrete primitive without a generic-target hypothesis.

The statement is local near \(q=0\). It does not remove the finite-target locus near \(q=c\), where \(A_1=A_2=1\).

## The other mixed end

The other chart of the blowup (9) is

$$
u=s^2r,\qquad w=sr,\qquad q=1/r.
\tag{22}
$$

It covers \(q=\infty\). Directly from (4),

$$
\Omega=\widehat H(s,r)\,ds\wedge dr,\qquad
A_1=r\widehat P(s,r),\qquad
1-A_2=s\widehat D(s,r),
\tag{23}
$$

where

$$
\widehat H(0,r)=H_0,\qquad
\widehat P(0,r)=c,\qquad
\widehat D(0,r)=2(cr-1).
\tag{24}
$$

The divisor \(r=0\) has \(A_1=0\), while the exceptional line \(s=0\) again has \(A_2\equiv1\). At the physical twist,

$$
\Psi_{\mathbf1}
=\widehat F(s,r)\frac{ds\wedge dr}{s},
\qquad
\widehat F=
\frac{\widehat H}{(1-r\widehat P)\widehat D},
\qquad
\widehat F(0,r)=-\frac{H_0}{2(1-cr)^2}.
\tag{25}
$$

A primitive normalized at this zero boundary is

$$
M(s,r)=-\int_0^r\widehat F(s,\xi)\,d\xi,\qquad
\alpha_\infty=M(s,r)\frac{ds}{s}.
\tag{26}
$$

It satisfies \(d\alpha_\infty=\Psi_{\mathbf1}\) and \(M(s,0)=0\). The same argument as for (21) makes it holomorphic on every further mixed divisor centered at \(s=r=0\). Thus both special mixed ends have an explicit local primitive with the required relative normalization.

## Nonzero transition along the exceptional line

The exceptional line of (9)–(22) is a projective \(q\)-line. With the convention that the normal logarithmic differential is written last, its normal residue differential at the physical twist is

$$
\boxed{
\rho=
F_1(q,0)\,dq
=-\frac{H_0}{2}\frac{dq}{(q-c)^2}.
}
\tag{27}
$$

This is a meromorphic differential on the whole exceptional line. It has a double pole at the finite-target point \(q=c\), zero residue there, and is regular at both \(q=0\) and \(q=\infty\).

Its two endpoint-normalized primitives are explicit:

$$
L_0(q)=L_1(q,0)
=\frac{H_0q}{2c(q-c)},
\qquad L_0(0)=0,
$$

$$
L_\infty(r)=M(0,r)
=\frac{H_0r}{2(1-cr)},
\qquad L_\infty(0)=0,\qquad r=1/q.
\tag{28}
$$

Both differentiate to the same \(\rho\), after the coordinate change. Their difference is

$$
\boxed{
L_0(1/r)-L_\infty(r)=\frac{H_0}{2c}=C_0\ne0.
}
\tag{29}
$$

Thus the two local relative primitives do not agree with both endpoint normalizations preserved. Continue them along chosen neighborhoods of the exceptional line avoiding \(q=c\). On an overlap, the closed one-form \(\alpha_0-\alpha_\infty\) has normal logarithmic residue \(C_0\). The value is fixed already by (27)–(29), independently of these chosen continuation corridors. This is a concrete transition datum. It does not assert that a global completed current has a nonzero obstruction: other overlap terms and the finite-target component can compensate it. It does show what a gluing argument must retain.

## Local period and scalar compensation

The same constant has a direct current interpretation. Remove only the first Bethe denominator:

$$
\Phi_1=\frac{\Omega}{1-A_2}
=\frac{G(q,w)}{D(q,w)}
\frac{dq\wedge dw}{qw}.
\tag{30}
$$

For sufficiently small product circles around \(q=w=0\), with the \(q\)-then-\(w\) orientation, the exact normalized periods are

$$
\boxed{
\frac1{(2\pi i)^2}\int\Psi_{\mathbf1}=0,\qquad
\frac1{(2\pi i)^2}\int\Phi_1=C_0.
}
\tag{31}
$$

The first equality follows from holomorphy in \(q\) in (13); the second is the constant coefficient \(G(0,0)/D(0,0)\). Equivalently one may use the local torus in (15), \(w=\epsilon e^{i\theta}\), \(r=R e^{i\phi}\), so \(u=w^3r\). Its logarithmic angular change has determinant one, and the same orientation and values result.

Under the actual period shift \(T_1:z_1\mapsto pz_1\), the full source obeys \(T_1^*\Omega=A_1\Omega\), while all Bethe multipliers remain invariant. Hence at the special twist

$$
T_1^*\Psi_{\mathbf1}-\Psi_{\mathbf1}=-\Phi_1.
\tag{32}
$$

The shifted representative therefore has the nonzero local period

$$
\boxed{
\frac1{(2\pi i)^2}\int T_1^*\Psi_{\mathbf1}=-C_0.
}
\tag{33}
$$

In the mixed chart (15), its leading term is
\(-C_0\,dr\wedge dw/(rw)\). This does not contradict regularity of the original physical-cell representative in (17): the shifted scalar point has first coordinate \(pt\), outside that same open period cell.

The [relative-cap note](finite-beta-relative-character-cap.md) assigns the scalar-first capture its physical unit incidence for an explicit cut crossing. Equations (30)–(33) retain that same capture at the special target. The new mixed-boundary primitive gives the complementary local statement: the unshifted complete form has zero mixed normal period, while the representative change carries the finite transition \(C_0\).

This calculation resolves the indicated rank-three mixed boundary and its two endpoint normalizations. It does not classify all higher-rank special boundary strata, construct the global current, or bound the resulting signed trace as rank grows.
