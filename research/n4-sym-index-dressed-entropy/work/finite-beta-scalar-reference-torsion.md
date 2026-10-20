# A torsion formula for the scalar reference trace

Date: 2026-10-20. The scalar reference trace in [the period and first jet formula](finite-beta-continuous-period-jet.md) equals the negative sum of eight ordinary three-torsion residues:

$$
\boxed{
\mathfrak T_{\mathrm{ref}}
=-\frac13\sum_{q\in E[3]\setminus\{0\}}
\frac{G(\mathcal R(q))}
{\bigl(\partial_q\log\mathcal R(q)\bigr)^2}.
}
\tag{1}
$$

Inversion reduces this to four terms. The formula retains the actual degree-three multiplier and the source normalization \(G(\lambda)=(2\pi i)^2C_0(\lambda+1)^2/\lambda\). In particular, it is an algebraic evaluation of the fixed reference contribution, rather than a new choice of reference or an assumption that its trace vanishes.

The proof uses the exceptional target direction \(f_2=0\), with its resolved base contributions included, followed by the ordinary global residue theorem on the elliptic curve. It does not require a claim that the scalar trace of the whole elliptic surface vanishes. As in the period and first jet note, the compact component is assumed reduced, isolated, and of rank one in its normal direction. The calculation below assumes simple ordinary branching and no collision of a nonzero three-torsion point with a critical point or a physical divisor. Grouped residues give the appropriate continuation when such a collision is admissible. These new deductions await independent review.

## Reference and special direction

Use the additive elliptic curve \(E=\mathbb C/(\mathbb Z+\tau\mathbb Z)\), and write

$$
\begin{aligned}
A_1(P,Q)&=\mathcal R(P)\mathcal R(P-Q),\\
A_2(P,Q)&=\frac{\mathcal R(Q)}{\mathcal R(P-Q)},\\
f_i&=1-A_i,\\
\Omega_{\mathrm{ref}}&=G(\mathcal R(Q))\,dP\wedge dQ,\\
G(\lambda)&=c_0\frac{(\lambda+1)^2}{\lambda},
\qquad c_0=(2\pi i)^2C_0.
\end{aligned}
\tag{2}
$$

Put

$$
d(q)=\partial_q\log\mathcal R(q),\qquad
g(q)=1-\mathcal R(2q)\mathcal R(q).
\tag{3}
$$

The degree-three fiber of \(\mathcal R\) has group sum zero. Therefore the ordinary part of \(f_2=0\) splits into the continuous branch and the diagonal \(P=2Q\): if \(\mathcal R(P-Q)=\mathcal R(Q)\) and \(P-Q\ne Q\), the third point in that fiber is \(-P\), which implies \(f_1=0\). Away from the special fiber, the ordinary roots at target

$$
f_1=h,\qquad f_2=0,\qquad h\ne0
\tag{4}
$$

thus satisfy \(P=2Q\) and \(g(Q)=h\).

On that diagonal, direct differentiation gives

$$
\det\frac{\partial(f_1,f_2)}{\partial(P,Q)}
=-d(Q)g'(Q).
\tag{5}
$$

An ordinary root consequently contributes

$$
-\frac{G(\mathcal R(Q))}{d(Q)g'(Q)}.
\tag{6}
$$

The target frame in (5) is \(df_1\wedge df_2\). The frame \(d\log A_1\wedge d\log A_2\) differs by the common analytic factor \((1-h)^{-1}\) on (4). Their grouped finite limits agree, since the complete group has no surviving \(h^{-1}\) coefficient.

## Ordinary critical contribution

Introduce the meromorphic elliptic differentials

$$
\eta_h=-\frac{G(\mathcal R(q))}
{d(q)(g(q)-h)}\,dq,
\qquad
\eta=\eta_0.
\tag{7}
$$

At a simple root of \(g(q)=h\), the residue of \(\eta_h\) is exactly (6). Let \(r\) be one of the four critical points of \(\mathcal R\) with finite nonzero critical value. The fiber at \(r\) is \((r,r,-2r)\), so \(g(r)=d(r)=0\). Simple branching and a distinct companion imply \(g'(r)\ne0\).

For \(h\ne0\), the fixed pole at \(r\) has residue

$$
\operatorname{Res}_r\eta_h
=\frac{G(\mathcal R(r))}{h\,d'(r)}.
\tag{8}
$$

Integrating around a fixed small circle containing \(r\) and the moving root of \(g=h\) shows that the moving root trace has finite coefficient \(\operatorname{Res}_r\eta\), after subtracting (8). The divergent coefficients cancel when the four critical points are grouped: inversion gives

$$
G(\mathcal R(-r))=G(\mathcal R(r)),
\qquad d'(-r)=-d'(r).
\tag{9}
$$

Thus the finite contribution of these ordinary roots is

$$
\sum_{\text{ordinary critical }r}\operatorname{Res}_r\eta.
\tag{10}
$$

The exceptional base points cannot be omitted from this special-direction calculation.

## Exceptional base contribution

Let \(\alpha\) be the physical double zero of \(\mathcal R\), so \(2\alpha\) is its simple pole. In additive local coordinates, write

$$
\mathcal R(\alpha+w)
=c_a w^2(1+r_a w+O(w^2)),
\qquad
\mathcal R(2\alpha+u)
=\frac{c_t}{u}(1+O(u)),
\qquad c=c_ac_t.
\tag{11}
$$

The fiber group-sum identity fixes the cubic coefficient:

$$
r_a=-c.
\tag{12}
$$

Indeed the second root near \(\alpha\) is \(\alpha-w-r_aw^2+O(w^3)\). Its companion is \(-2\alpha+r_aw^2+O(w^3)\), where inversion gives multiplier \(-r_aw^2/c_t+O(w^3)\). Equality with \(c_aw^2+O(w^3)\) proves (12).

At the positive base use the resolved chart

$$
P=2\alpha+w^2s,\qquad Q=\alpha+w.
\tag{13}
$$

The restrictions to \(w=0\), including the transverse derivative needed for the Jacobian, are exact:

$$
A_1=\frac cs,\qquad
A_2=1,\qquad
\partial_w A_2=2(s-c),\qquad
\Omega_{\mathrm{ref}}=\frac{c_0}{c_a}\,ds\wedge dw.
\tag{14}
$$

The source identity in (14) means restriction of its coefficient to the exceptional divisor: \(dP\wedge dQ=w^2ds\wedge dw\) cancels the double pole of \(G(\mathcal R(Q))\). At target (4), the exceptional root is \(s=c/(1-h)\), and its Jacobian coefficient is \(-2h(1-h)\). Its trace is therefore

$$
-\frac{c_0}{2c_a h(1-h)}.
\tag{15}
$$

At the negative base use

$$
P=-2\alpha+w^2s,\qquad Q=-\alpha+w.
\tag{16}
$$

Inversion gives, on \(w=0\),

$$
A_1=-\frac sc,\qquad
A_2=1,\qquad
\partial_w A_2=-2(s+c),\qquad
\Omega_{\mathrm{ref}}=\frac{c_0}{c_a}\,ds\wedge dw.
\tag{17}
$$

Here \(s=-c(1-h)\), the Jacobian is \(2h\), and the trace is

$$
\frac{c_0}{2c_a h}.
\tag{18}
$$

All higher local coefficients vanish from (14) and (17) on the exceptional divisor. Thus (15) and (18) are exact for these exceptional roots, rather than approximations retaining an uncontrolled first jet. Their sum has finite limit

$$
-\frac{c_0}{2c_a}.
\tag{19}
$$

This equals a residue of (7). Near \(q=\alpha\), one has \(g(q)\to1\) and \(G(\mathcal R(q))/d(q)\sim c_0/[2c_a(q-\alpha)]\), hence

$$
\operatorname{Res}_{\alpha}\eta=-\frac{c_0}{2c_a}.
\tag{20}
$$

Near \(-\alpha\), the simple pole of \(g\) cancels the simple pole of \(G/d\), so \(\eta\) is regular there. The complete reference trace is consequently

$$
\mathfrak T_{\mathrm{ref}}
=\sum_{\text{ordinary critical }r}\operatorname{Res}_r\eta
+\operatorname{Res}_{\alpha}\eta.
\tag{21}
$$

## Elliptic residue completion

Away from the physical divisor, the zeros of \(g\) are exactly the ordinary critical points and the three-torsion points. To see this, write \(g(q)=0\) as \(\mathcal R(q)=\mathcal R(-2q)\). If \(q\ne-2q\), the third point of the degree-three fiber must be \(q\) by its group sum, so \(q\) is critical. The other possibility is \(3q=0\).

At a nonzero three-torsion point, \(d(2q)=d(-q)=d(q)\), so

$$
g'(q)=-3d(q),
\qquad
\operatorname{Res}_q\eta
=\frac{G(\mathcal R(q))}{3d(q)^2}.
\tag{22}
$$

At the origin, \(G(\mathcal R(q))=O(q^2)\), \(g(q)=O(q)\), and \(d(q)\) is a nonzero unit; \(\eta\) is therefore removable. At the simple zero and pole \(\mp2\alpha\), the quotient \(G/d\) is regular and \(1/g\) adds no pole. Poles of \(\mathcal R(2q)\) away from this set instead give zeros of \(1/g\). Thus the poles listed in (21) and (22) exhaust \(\eta\).

The global residue theorem on \(E\) applied to (21) proves (1). This argument includes the special-direction exceptional roots explicitly and leaves no unassigned base residue.

## Four-term algebraic evaluation

The result can be evaluated using the cubic realization in [continuous-branch grouping](finite-beta-continuous-branch-grouping.md). Put

$$
F(x)=4x^3-g_2x-g_3,\qquad
y^2=F(x),\qquad L(x)=\mu x+b,
\qquad
\mathcal R=-\frac{y-L}{y+L}.
\tag{23}
$$

Here \(L\) is the tangent at \(\alpha\), and \(dq=dx/y\). Define

$$
H(x)=\mu F(x)-L(x)\left(6x^2-\frac{g_2}{2}\right).
\tag{24}
$$

Direct differentiation gives

$$
d(q)=\frac{2H(x)}{L(x)^2-F(x)},
\qquad
\frac{G(\mathcal R(q))}{d(q)^2}
=c_0\frac{L(x)^2\bigl(L(x)^2-F(x)\bigr)}{H(x)^2}.
\tag{25}
$$

The four \(x\)-coordinates of the nonzero three-torsion pairs are the roots of

$$
\Psi_3(x)
=3x^4-\frac{3g_2}{2}x^2-3g_3x-\frac{g_2^2}{16}.
\tag{26}
$$

Therefore

$$
\boxed{
\mathfrak T_{\mathrm{ref}}
=-\frac{2c_0}{3}
\sum_{\Psi_3(x)=0}
\frac{L(x)^2\bigl(L(x)^2-F(x)\bigr)}{H(x)^2}.
}
\tag{27}
$$

This is a field trace in the quartic algebra. It requires no inverse elliptic branches, numerical limiting twist, or normal-coordinate differentiation. For an entirely coefficient-based evaluation, reduce

$$
L^2(L^2-F)\,(H^2)^{-1}
\equiv r_0+r_1x+r_2x^2+r_3x^3
\pmod{\Psi_3}.
\tag{28}
$$

The inverse exists under the stated noncollision assumption. Newton's identities give the sum in (27) as

$$
4r_0+g_2r_2+3g_3r_3.
\tag{29}
$$

Equations (27)--(29) are a closed finite coefficient calculation for the actual scalar reference. The period term and the physical first-jet residues remain the separate terms specified in the period and first jet formula.
