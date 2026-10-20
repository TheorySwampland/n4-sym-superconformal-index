# Exact rank-two inverse sheet incidence

Date: 2026-10-20. The full physical rank-two Bethe map is an explicit degree-three elliptic map. Its inverse is a cubic determined by a tangent line on the Weierstrass curve. The three inverse points at multiplier one are the three nonzero two-torsion points, and the global inverse monodromy group is exactly \(S_3\). At this target the physical density loses its lift ambiguity, so the monodromy acts by actual permutations of the three physical residue weights.

The compact physical cycle retains all three residues with the same coefficient, as proved by the cut trace in [the rank-two twisted trace](finite-beta-rank-two-twisted-trace.md). The basic completion selects one of these residues. Thus global monodromy invariance cannot isolate the basic completion: its invariant coefficient space is the span of the all-sheet vector. This is an exact finite-rank obstruction, not an estimate on the complementary contribution at growing rank. The new deductions await independent review.

## Physical map

Use

$$
\beta=\frac{\pi}{\sqrt{15}},\qquad
L=-\beta-\frac{\pi i}{5},\qquad
p=e^L,\qquad
\omega=\frac{2\pi i}{L}
=-\frac{15}{4}-\frac{5\sqrt{15}}4i,
\tag{1}
$$
$$
t=e^{2\pi i/5-\delta},\qquad
v=pe^{4\pi i/5+\delta/2},\qquad
0\le\delta\le\frac{\beta}{4}.
\tag{2}
$$

The balanced physical rank-two value is \(\delta=\beta/4\); the smaller values in this interval also permit a direct comparison with the uniform modular collar.

The complete pair weight and its exact period multiplier are

$$
\begin{aligned}
W(z)
&=\frac{\Gamma_e(tz;p,p)\Gamma_e(t/z;p,p)
\Gamma_e(vz;p,p)^2\Gamma_e(v/z;p,p)^2}
{\Gamma_e(z;p,p)\Gamma_e(z^{-1};p,p)},\\
R(z)
&=-z\frac{\theta(tz;p)\theta(vz;p)^2}
{\theta(t/z;p)\theta(v/z;p)^2},
\end{aligned}
\tag{3}
$$
$$
W(pz)=R(z)W(z),\qquad
R(pz)=R(z),\qquad
R(z^{-1})=R(z)^{-1}.
\tag{4}
$$

Thus \(R\) is a meromorphic function on

$$
E=\mathbb C/(\mathbb Z+\omega\mathbb Z)
\simeq\mathbb C^*/p^{\mathbb Z},
\qquad z=p^u.
\tag{5}
$$

Put

$$
a=\frac pv=e^{-\delta/2-4\pi i/5},
\qquad t=a^2,\qquad
A=\frac{-\delta/2-4\pi i/5}{L}\pmod{\mathbb Z+\omega\mathbb Z}.
\tag{6}
$$

The theta divisor gives

$$
\boxed{\operatorname{div}R
=2[A]+[-2A]-2[-A]-[2A].}
\tag{7}
$$

These four points are distinct throughout (2). Indeed, a coincidence would imply \(a^k=p^m\) for some \(1\le k\le4\) and \(m\in\mathbb Z\). For positive \(\delta\), comparison of moduli requires \(m=k\delta/(2\beta)\in(0,1/2]\), which is impossible. At zero regulator, \(a\) is a primitive fifth root of unity, so the same coincidence remains impossible. In particular, (7) has total zero and pole order three with no cancellation.

## Tangent-line representation

Let \(\wp\) be the Weierstrass function of the lattice in (5), and write

$$
X=\wp(u),\qquad Y=\wp'(u),\qquad
Y^2=F(X):=4X^3-g_2X-g_3.
\tag{8}
$$

Set \(X_A=\wp(A)\), \(Y_A=\wp'(A)\), and define the tangent line at \(A\) by

$$
T(X)=mX+b,\qquad
m=\frac{6X_A^2-g_2/2}{Y_A},\qquad
b=Y_A-mX_A.
\tag{9}
$$

The denominator \(Y_A\) is nonzero because \(2A\ne0\). The elliptic function \(T(X)-Y\) has a double zero at \(A\), a simple zero at \(-2A\), and a triple pole at the origin. Similarly, \(T(X)+Y\) has zero divisor \(2[-A]+[2A]\). Consequently its quotient has exactly the divisor (7). At the origin this quotient tends to \(-1\), and the theta expression gives \(R(1)=-1\). Equality of divisors and this normalization prove the exact identity

$$
\boxed{
R(p^u)=\frac{m\wp(u)+b-\wp'(u)}
{m\wp(u)+b+\wp'(u)}.
}
\tag{10}
$$

No approximation to the elliptic nome or the higher Fourier modes is used.

For a target \(k\ne-1\), put \(c=(1-k)/(1+k)\). The inverse equation becomes

$$
Y=c(mX+b),\qquad
\boxed{
4X^3-g_2X-g_3-c^2(mX+b)^2=0.
}
\tag{11}
$$

For a regular target other than \(0,\infty,-1\), its three cubic roots, together with the prescribed value of \(Y\), are precisely the three inverse points. The point at infinity and the chart \(k=-1\) are treated on the projective curve; the apparent exceptional denominator in \(c\) is a coordinate issue.

For completeness, differentiating (10) gives the critical-point polynomial

$$
2mX^3+6bX^2+\frac{mg_2}{2}X
+mg_3-\frac{bg_2}{2}=0.
\tag{12}
$$

Its known factor \(X-X_A\) accounts for the ramification over zero and infinity. The remaining quadratic is

$$
2mX^2+(6b+2mX_A)X
+\frac{mg_2}{2}+6bX_A+2mX_A^2.
\tag{13}
$$

Whenever its two roots and the associated charts are ordinary, the choices \(Y=\pm\sqrt{F(X)}\) give the remaining four critical values in two reciprocal pairs. The monodromy proof below does not require locating these values or assuming their distinctness.

## Actual fiber at multiplier one

At \(k=1\), equation (11) says \(Y=0\). Therefore the inverse points are exactly

$$
\begin{array}{c|c|c}
\text{label}&u\pmod{\mathbb Z+\omega\mathbb Z}&z\pmod{p^{\mathbb Z}}\\ \hline
B&1/2&\sqrt p\\
A&\omega/2&-1\\
A+B&(1+\omega)/2&-\sqrt p
\end{array}
\tag{14}
$$

The square root here is \(e^{L/2}\). They are distinct, and none is a point of (7). Since the map has degree three, each has multiplicity one. Thus, with

$$
D(z)=\frac{d\log R(z)}{d\log z},
\tag{15}
$$

all three values \(D(\sqrt p)\), \(D(-1)\), and \(D(-\sqrt p)\) are nonzero. This simplicity is exact throughout (2), including its zero-regulator endpoint.

The local Gaussian completion in [the Bethe Gaussian normal form](finite-beta-bethe-gaussian-normal-form.md) uses the sheet \(B\). The other two points are actual inverse solutions of the same full map, rather than extra choices of a representative for that sheet.

## Exact global monodromy

Delete all branch values from the target sphere, and delete their preimages from \(E\). The resulting unramified degree-three covering is connected, since removing finitely many points from \(E\) does not disconnect it. Its monodromy action on a regular three-point fiber is therefore transitive.

The fiber over zero consists of the double zero \(A\) and the simple zero \(-2A\). A small positive loop around target zero exchanges the two local inverse branches meeting at \(A\) and fixes the third branch. After transport to the regular base point \(k=1\), it is a transposition. A transitive subgroup of \(S_3\) containing a transposition is \(S_3\). Hence

$$
\boxed{\operatorname{Mon}(R)=S_3.}
\tag{16}
$$

This proof applies without numerically locating any other branch value. In particular, no one of the three inverse sheets over \(k=1\) extends as a global single-valued inverse on the complement of the branch values.

At a general target \(k\), changing an inverse representative by \(z\mapsto p^nz\) changes its physical residue weight by

$$
\frac{W(p^nz)}{D(p^nz)}
=k^n\frac{W(z)}{D(z)}.
\tag{17}
$$

At the base point \(k=1\), this additional lift factor is identically one. Consequently analytic continuation around a target loop acts on the three physical residue weights at this base point by the genuine permutation matrix of (16), independently of the final choices of elliptic representatives.

Order the coefficient space as \((B,A,A+B)\). Its common invariant subspace is

$$
\boxed{
\bigcap_{\gamma}\ker(M_\gamma-I)
=\operatorname{span}\{(1,1,1)\},
\qquad
\frac1{6}\sum_{\sigma\in S_3}M_\sigma
=\frac13
\begin{pmatrix}1&1&1\\1&1&1\\1&1&1\end{pmatrix}.
}
\tag{18}
$$

The basic coefficient vector \((1,0,0)\) is not invariant. Averaging sheet monodromy thus preserves the complete trace and cannot project onto the basic sheet. This statement concerns the exact permutation representation at multiplier one; it does not assert a contraction estimate for the twisted physical density at other targets.

## Compact-cycle incidence

For \(0<\delta\le\beta/4\), choose a period cut

$$
\Gamma_\delta=e^{-\eta}\mathbb T,\qquad 0<\eta<\delta/2.
\tag{19}
$$

The annulus between \(p\Gamma_\delta\) and \(\Gamma_\delta\) contains exactly one representative of each point in (14), namely \(\sqrt p,-p,-\sqrt p\). The exact residue calculation in [the rank-two twisted trace, equations (8)–(15)](finite-beta-rank-two-twisted-trace.md) fixes their common coefficient from the original compact cycle:

$$
\boxed{
\mathcal I_2
=-\frac{I_1}{2}
\left[
\frac{W(\sqrt p)}{D(\sqrt p)}
+\frac{W(-1)}{D(-1)}
+\frac{W(-\sqrt p)}{D(-\sqrt p)}
\right],
\qquad
I_1=(p;p)_\infty^2\Gamma_e(t;p,p)\Gamma_e(v;p,p)^2.
}
\tag{20}
$$

Thus the actual compact-cycle coefficient vector is precisely the invariant direction \((1,1,1)\), with its normalization and orientation fixed. The basic residue and exact complement are

$$
\mathcal B_2=-\frac{I_1}{2}\frac{W(\sqrt p)}{D(\sqrt p)},
\qquad
\mathcal I_2-\mathcal B_2
=-\frac{I_1}{2}
\left[
\frac{W(-1)}{D(-1)}
+\frac{W(-\sqrt p)}{D(-\sqrt p)}
\right].
\tag{21}
$$

All terms retain their complex phases. Neither (16) nor (20) bounds the size of the complement or prevents cancellation within it. The bridge supplied here is its finite-sheet geometry and its exact physical incidence.

## Exploratory physical-loop check

The companion [Python calculation](finite_beta_rank_two_sheet_transport.py) and [recorded output](finite-beta-rank-two-sheet-transport.json) evaluate (10)–(13) with 70-digit arithmetic at \(\delta=0.01\). This is an initial numerical observation, not an interval-certified continuation and not an input to any boxed result above.

The prescribed curve is the radially displaced physical circle

$$
u(s)=-\frac{\delta}{8L}
+\omega\left(\frac12+s\right),
\qquad 0\le s\le1.
\tag{22}
$$

Its known inverse sheet returns to itself. Factoring its known \(X=\wp(u(s))\) out of (11) leaves a quadratic for the other two sheets. For 4096 equal steps, the computed winding of that quadratic's discriminant is \(-1\), suggesting an exchange of those two sheets. The computed winding of \(R(p^{u(s)})\) about zero is \(1\).

The largest sampled argument increments are \(1.775\) radians for the discriminant and \(0.812\) radians for the multiplier. No rigorous bound between sample points was established, and no homotopy of this image loop to a chosen unit multiplier circle was claimed. The exact global conclusion (16) and the physical coefficients (20) remain independent of this check.
