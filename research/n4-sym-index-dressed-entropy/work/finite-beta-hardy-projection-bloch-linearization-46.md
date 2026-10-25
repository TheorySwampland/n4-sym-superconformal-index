# Hardy projection linearization of the complete Bloch pencil

Date: 2026-10-25. Batch 46, baseline `91b79cd`. The complete quadratic Bloch coefficient pencil has an exact linearization of dimension twice the cell size. The linearized matrix is an integer diagonal matrix plus a scalar multiple of a finite projection. On the positive escaping branch, the harmonic budget is exactly a weighted trace of the difference between that projection and the undeformed Hardy projection.

This is a structural identity, not a proof of the final scalar feedback bound or of a uniform spectral gap. The projection is orthogonal for a specified weighted circle metric, but the degree operator is not self-adjoint for that metric. No common positive metric or positive sign for the projection defect is asserted.

The [entry](../ENTRY.md) was reread in full. Inputs are the [complete coefficient pencil](finite-beta-quasipolynomial-bloch-pencil-38.md), [positive coefficient chart](finite-beta-escape-positive-coefficient-schur-44.md), [annulus and harmonic budget](finite-beta-positive-escape-annulus-45.md), and [exact final Schur scalar](finite-beta-escape-final-schur-scalar-45.md). This is a new analytic derivation without a computation subprocess or a previous-certificate rerun.

## Stationary cell and Laurent split

Let \(A,B\) be monic polynomials of degrees \(n,k\ge1\), let \(l=n+k\), and assume their roots are nonzero and distinct. Suppose the stationary equation is

\[
D^2(AB)-lD(AB)+\lambda\{k(DA)B-nA(DB)\}=0,
\qquad D=z\partial_z.
\tag{1}
\]

Assume a circle separates all roots of \(A\) from all roots of \(B\). For the positive escape chart, this follows from the cited annulus theorem. On that annulus, define

\[
U(z)=\sum_{m\ge1}u_mz^{-m},\qquad
V(z)=\sum_{m\ge1}v_mz^m,
\qquad
u_m=\sum_{A(a)=0}a^m,\quad
v_m=\sum_{B(b)=0}b^{-m}.
\tag{2}
\]

The series converge absolutely on every compact subannulus. With \(C=AB\),

\[
\mathcal C:=\frac{DC}{C}=n+U-V.
\tag{3}
\]

Let \(P_-\) be the negative Laurent projection and \(P_+=I-P_-\), so the constant mode belongs to \(P_+\). If

\[
\deg a<n,\qquad \deg b<k,\qquad
y=\frac aA+\frac bB,
\tag{4}
\]

then

\[
P_-y=\frac aA,
\qquad P_+y=\frac bB.
\tag{5}
\]

The lower-case \(a,b\) in (4) denote variation polynomials, not the positive roots in the annulus estimate. Formula (5) uses both the degree restrictions and the separating circle.

Set

\[
\lambda=1+\delta,
\qquad N=n+k\delta,
\qquad K_*=k+n\delta,
\qquad c=l\lambda=N+K_*.
\tag{6}
\]

The notation \(K_*\) is scalar; the multiplication map remains \(K(a,b)=aB+Ab\).

## First-order Laurent operator

The exact quadratic coefficient pencil is

\[
\begin{aligned}
H_\theta(a,b)
={}&(D+\theta)(D+\theta-l)(aB+Ab)\\
&+\lambda\{kB(D+\theta)a-nA(D+\theta)b
+k(DA)b-n(DB)a\}.
\end{aligned}
\tag{7}
\]

Writing \(h=kP_-y-nP_+y\), dividing by \(C\), and applying (1) gives

\[
\frac{H_\theta(a,b)}C
=(D+\theta)^2y+(2\mathcal C-l)(D+\theta)y
+\lambda(D+\theta)h.
\tag{8}
\]

The cancellation in (8) uses the stationary Riccati identity

\[
D\mathcal C+\mathcal C^2-l\mathcal C
+\lambda\left(k\frac{DA}A-n\frac{DB}B\right)=0.
\tag{9}
\]

Since \(D+\theta\) commutes with both Laurent projections, (8) factors exactly as

\[
\boxed{
\frac{H_\theta(a,b)}C
=T_\theta(D+\theta)y,
\qquad
T_\theta=D+\theta+2(U-V)+NP_--K_*P_+.
}
\tag{10}
\]

This identity retains all \(l\) coefficient directions. It is valid for complex \(\theta\) as an algebraic identity on the rational function spaces below.

## Finite projection

Introduce

\[
t(z)=\frac{C(z)^2}{z^{2n}},
\qquad J=\{-2n,-2n+1,\ldots,2k-1\},
\qquad \mathcal V=\operatorname{span}\{z^q:q\in J\}.
\tag{11}
\]

Thus \(\dim\mathcal V=2l\). Because \(D\log t=2(U-V)\), multiplication by \(t\) conjugates (10) to

\[
tT_\theta t^{-1}=D+\theta-K_*+cE,
\qquad E=tP_-t^{-1}.
\tag{12}
\]

The space \(\mathcal V\) is invariant under \(E\). One direct verification is

\[
E-P_-=[t,P_-]t^{-1},
\qquad
\operatorname{ran}[t,P_-]\subset\mathcal V.
\tag{13}
\]

Indeed, the Laurent support of \(t\) is contained in \([-2n,2k]\). A monomial crossing the projection boundary can therefore land only at an exponent in \(J\). Since \(P_-\mathcal V\subset\mathcal V\), (13) proves invariance.

There is also a finite algebraic description. Coprimality gives a unique decomposition

\[
g=z^{-2n}(B^2u+A^2v),
\qquad \deg u<2n,\quad\deg v<2k,
\qquad g\in\mathcal V.
\tag{14}
\]

Then

\[
\frac gt=\frac u{A^2}+\frac v{B^2},
\qquad
Eg=z^{-2n}B^2u.
\tag{15}
\]

Consequently

\[
\boxed{E^2=E,\qquad \operatorname{rank}E=2n.}
\tag{16}
\]

If \(K_2(u,v)=B^2u+A^2v\), the finite matrix is explicitly

\[
E=K_2\begin{pmatrix}I_{2n}&0\\0&0\end{pmatrix}K_2^{-1}
\tag{17}
\]

in the shifted coefficient basis. This uses the squared Sylvester multiplication map; positivity of the unsquared signed multiplication inverse does not automatically imply entrywise positivity in (17).

Let \(Q=\operatorname{diag}(q:q\in J)\). The resulting finite linear pencil is

\[
\boxed{L_\theta=Q+(\theta-K_*)I+cE.}
\tag{18}
\]

For completeness, in the physical strip \(0<\Re\theta<1\) with \(0\le k\delta<1/2\), every analytic-annular kernel of \(T_\theta\) lies in this finite rational reduction. After multiplication by \(t\), its equation is

\[
(D+\theta-K_*+cP_-)g
=-c[t,P_-]t^{-1}g.
\tag{19}
\]

The right side has support in \(J\). Outside \(J\), the diagonal coefficient is \(q+\theta+N\) for negative \(q\), and \(q+\theta-K_*\) for nonnegative \(q\); both are nonzero under the stated bounds. Thus all exterior Laurent coefficients vanish. This strip argument is not needed for the determinant identity below.

## Exact determinant identity

Let \(\mathcal R_1\) be the \(l\)-dimensional space of proper rational functions with at most simple poles at the roots \(w_i\) of \(C\). Let \(\mathcal R_2\) be its \(2l\)-dimensional counterpart allowing double poles. Multiplication by \(t\) identifies \(\mathcal R_2\) with \(\mathcal V\). The map \(T_\theta\) preserves \(\mathcal R_2\): its apparent third-order poles cancel between \(D\) and \(2\mathcal C\).

At a root \(w_i\), write

\[
f(z)=\frac{a_i}{(z-w_i)^2}+\frac{b_i}{z-w_i}+O(1).
\tag{20}
\]

On an \(A\)-root, \(P_-f\) contains the principal part and \(P_+f\) is regular. On a \(B\)-root, the roles are reversed. Equation (1), evaluated at the root, gives

\[
\mathcal C(z)=\frac{w_i}{z-w_i}
+\begin{cases}
(l+1-\lambda k)/2,& A(w_i)=0,\\
(l+1+\lambda n)/2,& B(w_i)=0,
\end{cases}
+O(z-w_i).
\tag{21}
\]

Substituting in (10), the double-pole coefficient of \(T_\theta f\) is exactly

\[
w_i b_i+(\theta-1)a_i.
\tag{22}
\]

Every \(f\in\mathcal R_2\) has a unique decomposition

\[
f=(D+\theta)y+r,
\qquad y,r\in\mathcal R_1.
\tag{23}
\]

Indeed, if \(y\) has residue \(d_i\), then \((D+\theta)y\) has double coefficient \(-w_id_i\) and simple coefficient \((\theta-1)d_i\). Because \(w_i\ne0\), matching the double coefficients determines \(y\), after which the remainder is in \(\mathcal R_1\).

In simple-then-double residue coordinates, the domain change in (23) is

\[
\begin{pmatrix}
(\theta-1)I&I\\
-W&0
\end{pmatrix},
\qquad W=\operatorname{diag}(w_i),
\tag{24}
\]

whose determinant is \(\det W\). By (22), the double-pole output of \(T_\theta f\) is \(W\) times the residue vector of \(r\). By (10), its restriction to the first domain summand is the simple-pole operator \(H_\theta K^{-1}\). The block determinant therefore gives

\[
\det(T_\theta|_{\mathcal R_2})\det W
=\det(H_\theta K^{-1})\det W.
\]

Conjugating by multiplication by \(t\) proves the exact identity

\[
\boxed{
\det L_\theta=\frac{\det H_\theta}{\det K}.
}
\tag{25}
\]

This is an identity of monic polynomials of degree \(2l\) in \(\theta\), including algebraic multiplicities. It is stronger than a correspondence of simple zeros. No optical block has been eliminated, and no acoustic factor has been divided out.

With the established normalization of the physical determinant,

\[
\det L_\theta=(-1)^l\theta(1-\theta)P(\theta(1-\theta),\lambda).
\tag{26}
\]

Thus the two acoustic roots remain at \(\theta=0,1\), and frequency reflection becomes the polynomial symmetry of (25). On the physical interval, the finite projection pencil and the original full Bloch pencil have exactly the same zeros.

## Harmonic budget as projection defect

Write \(t(z)=\sum t_mz^m\), \(t^{-1}(z)=\sum s_mz^m\), and let \(P=P_-|_{\mathcal V}\). Absolute convergence on a separating circle and finite support of \(t\) justify the following trace sums. The diagonal of \(E-P_-\) on all Laurent modes is

\[
(E-P_-)_{qq}
=\sum_m t_ms_{-m}
\bigl(\mathbf1_{q-m<0}-\mathbf1_{q<0}\bigr).
\tag{27}
\]

Only \(q\in J\) contributes. For every integer \(m\),

\[
\begin{aligned}
\sum_q\bigl(\mathbf1_{q-m<0}-\mathbf1_{q<0}\bigr)&=m,\\
\sum_q q\bigl(\mathbf1_{q-m<0}-\mathbf1_{q<0}\bigr)&=\frac{m(m-1)}2.
\end{aligned}
\tag{28}
\]

Consequently, with \([z^0]\) denoting the constant Laurent coefficient,

\[
\begin{aligned}
\operatorname{Tr}(E-P)
&=[z^0]\frac{Dt}{t}=0,\\
\operatorname{Tr}\bigl(Q(E-P)\bigr)
&=\frac12[z^0]\frac{(D^2-D)t}{t}\\
&=\frac12[z^0](D\log t)^2
=-4\sum_{m\ge1}u_mv_m.
\end{aligned}
\tag{29}
\]

On the actual positive stationary branch, \(u_m,v_m\ge0\), and the exact harmonic budget is

\[
\varepsilon=\sum_{m\ge1}u_mv_m=\frac{nk\delta}{2}.
\tag{30}
\]

Thus

\[
\boxed{
\operatorname{Tr}\bigl(Q(E-P)\bigr)=-4\varepsilon=-2nk\delta.
}
\tag{31}
\]

At \(\delta=\tau/l^2\), its magnitude is at most \(\tau/2\), uniformly in the color fraction. This is a weighted trace bound; it is not an operator norm bound for \(E-P\).

The same calculation gives two universal spectral moment identities. With \(L_0=Q-K_*I+cE\),

\[
\boxed{
\operatorname{Tr}L_0=-l,
\qquad
\operatorname{Tr}\left(L_0+\frac12I\right)^2
=\frac{l(4l^2-1)}6-2nkl\lambda^2.
}
\tag{32}
\]

For the second identity, replacing \(E\) by \(P\) gives centered diagonal values
\(n+k\delta+\tfrac12-r\), \(1\le r\le2n\), and
\(j+\tfrac12-k-n\delta\), \(0\le j<2k\). The projection defect contributes
\(2c\operatorname{Tr}(Q(E-P))=-8c\varepsilon\). Summing the half-integer squares and using (30) gives (32).

## Stationary moment constraint and positive kernel

The Laurent reformulation records which additional information is supplied by stationarity. Expanding (9) gives

\[
nk\delta+NU+K_*V+U^2+V^2-2UV
-\sum_{m\ge1}m\bigl(u_mz^{-m}+v_mz^m\bigr)=0.
\tag{33}
\]

Besides the constant identity (30), every \(m\ge1\) therefore satisfies

\[
\begin{aligned}
(m-N)u_m
&=\sum_{i=1}^{m-1}u_iu_{m-i}
-2\sum_{j\ge1}u_{m+j}v_j,\\
(m-K_*)v_m
&=\sum_{j=1}^{m-1}v_jv_{m-j}
-2\sum_{i\ge1}u_iv_{m+i}.
\end{aligned}
\tag{34}
\]

These identities are required by the actual stationary cell. A pair of radially separated positive polynomials can satisfy a small harmonic-trace budget without satisfying (34); such a pair cannot be substituted for the stationary branch in a spectral conclusion.

Stationarity also controls two weighted harmonic moments. Put

\[
M_j=\sum_{m\ge1}m^ju_mv_m,\qquad
\mathcal S=\sum_{i,j\ge1}
\bigl(u_iu_jv_{i+j}+v_iv_ju_{i+j}\bigr)\ge0.
\tag{34a}
\]

All these sums converge: each monomial contains equal total positive and negative harmonic degree, and radial separation provides an exponential factor. Multiply the two equations (34) by \(v_m\) and \(u_m\), respectively, and sum. The convolution terms with output index \(i+j\) have coefficient \(+1\); the two cross sums, after symmetric reindexing, have coefficient \(-2\). Thus

\[
2M_1-cM_0=-\mathcal S.
\tag{34b}
\]

If the equations are instead multiplied by \(m v_m\) and \(m u_m\), the convolution coefficient is \((i+j)-i-j=0\). Therefore

\[
\boxed{
2M_2=cM_1,\qquad
0<M_1\le\frac c2\varepsilon,\qquad
0<M_2\le\frac{c^2}{4}\varepsilon
}
\tag{34c}
\]

for \(\delta>0\). The equality in (34c), unlike the upper bounds, does not require the coefficient signs once the convergent sums are defined.

More generally, whenever the sums converge, a scalar weight \(\phi\) gives

\[
\begin{aligned}
&\sum_{m\ge1}(2m-c)\phi(m)u_mv_m\\
&\quad=\sum_{i,j\ge1}
\bigl(u_iu_jv_{i+j}+v_iv_ju_{i+j}\bigr)
\bigl[\phi(i+j)-\phi(i)-\phi(j)\bigr].
\end{aligned}
\tag{34d}
\]

Thus every nonnegative subadditive weight gives a nonpositive right side. Equations (34b) and (34c) are the cases \(\phi=1\) and \(\phi(m)=m\). In a Hardy split, the product of the bare Hankel matrices
\((H_U)_{rj}=u_{r+j}\), \((H_V)_{jr}=v_{r+j}\), with \(r\ge1,j\ge0\), has trace \(M_1\). Equation (34c) bounds that trace by \(l\lambda\varepsilon/2\); it does not bound the internal resolvents that appear when those Hankel maps are used in an optical Schur complement.

The positive polynomial chart sharpens both sides. In a positive formal variable \(\zeta\), set

\[
F_A(\zeta)=\sum_{p=1}^n\alpha_p\zeta^p,\qquad
F_B(\zeta)=\zeta^k+\sum_{q=1}^{k-1}\beta_q\zeta^{k-q}.
\tag{34e}
\]

Writing \(\mathscr D=\zeta\partial_\zeta\), the positive generating series
\(\mathscr U=\sum u_m\zeta^m\) and
\(\mathscr V=\sum v_m\zeta^m\) obey

\[
\mathscr U=\frac{\mathscr D F_A}{1-F_A},\qquad
\mathscr D\mathscr U-\mathscr U^2
=\frac{\mathscr D^2F_A}{1-F_A},
\tag{34f}
\]

and the corresponding identities for \(F_B,\mathscr V\). Since every nonzero exponent of \(F_A\) lies between \(1\) and \(n\), coefficientwise positivity gives

\[
\mathscr U\ \le\ \mathscr D\mathscr U-\mathscr U^2
\ \le\ n\mathscr U,\qquad
\mathscr V\ \le\ \mathscr D\mathscr V-\mathscr V^2
\ \le\ k\mathscr V.
\tag{34g}
\]

Pair the first coefficient inequality with \(v_m\), the second with \(u_m\), and sum. This yields

\[
2M_1-l\varepsilon\le\mathcal S
\le2M_1-2\varepsilon.
\tag{34h}
\]

Combining with \(\mathcal S=c\varepsilon-2M_1\) gives, for \(\lambda\ge1\),

\[
\boxed{
\frac{c+2}{4}\varepsilon
\ \le\ M_1\ \le\
\frac{c+l}{4}\varepsilon,\qquad
\frac{c(c+2)}8\varepsilon
\ \le\ M_2\ \le\
\frac{c(c+l)}8\varepsilon.
}
\tag{34i}
\]

The upper bound improves \(M_1\le c\varepsilon/2\) because \(c\ge l\). The lower bound shows that the probability weights \(u_mv_m/\varepsilon\) on the actual stationary cell have mean harmonic index of order \(l\). Thus a fixed-low-harmonic example with a small raw budget cannot represent this stationary family as \(l\) grows. The estimate still concerns moments, rather than a lower bound for the final Schur feedback.

There is also a useful cone condition at a putative physical zero. Assume the optical M-matrix hypothesis in the cited Schur note. A zero at \(0<\theta\le1/2\) then has a coefficient kernel with signed coordinates \(x\ge0\), and the original variation is \(a=-x_A\), \(b=x_B\). In the positive chart,

\[
-y=\frac{x_A}{A}-\frac{x_B}{B}
\tag{35}
\]

has nonnegative Laurent coefficients: the first summand has negative modes, and the second has nonnegative modes. Consequently \(f=(D+\theta)y\) has nonnegative negative-mode coefficients and nonpositive nonnegative-mode coefficients. This cone condition is additional structure of a Perron-type zero; it is not shared by an arbitrary eigenvector of \(L_\theta\).

## Individual-walk lower comparison obstruction

The positive-walk expansion of the final Schur feedback does not admit a frequency lower bound for every individual walk that is independent of walk length. This obstruction already occurs on small positive branches in the coprime odd catalog.

Use ascending optical coefficient indices and the two-edge cycle \(A_1\leftrightarrow B_1\), with \(n,k\ge3\). Its coefficient product is \(\eta B_n\), where \(B_n=[z^n]B\). After dividing each optical column by its positive diagonal entry, the cycle weight is \(\eta B_n C_\theta(\delta)\). The factor \(C_\theta(\delta)\) is independent of the stationary coefficients and is continuous at \(\delta=0\). The exact weights of the complete pencil give

\[
C_\theta(0)=
\frac{n(l-1)-1-(n+2)\theta-\theta^2}
{(1+\theta)(n-1-\theta)}
\frac{k+2n-1-\theta}{k-1-\theta}.
\tag{35a}
\]

Its logarithmic derivative at zero frequency is

\[
\left.\partial_\theta\log C_\theta(0)\right|_{\theta=0}
=-\frac{n+2}{n(l-1)-1}
-1+\frac1{n-1}
-\frac1{k+2n-1}+\frac1{k-1}<0.
\tag{35b}
\]

Indeed, \(1/(n-1)+1/(k-1)\le1\), and the two remaining displayed negative terms are strict. The inequality persists at sufficiently small positive \(\delta\). On the positive local branch for coprime \(n,k\), the coefficient recursion makes \(\eta B_n>0\), and the cycle is connected to both the retained source and the retained output by positive edges. The vanishing cycle coefficient at the degenerate boundary is therefore not being treated as a nonzero actual-cell weight.

Choose such a positive stationary cell and a small positive frequency with \(C_\theta(\delta)<C_0(\delta)\). Repeating this cycle \(m\) times inside a source-to-output walk produces the frequency ratio

\[
\left(\frac{C_\theta(\delta)}{C_0(\delta)}\right)^m
\longrightarrow0.
\tag{35c}
\]

A positive diagonal Gamma scaling leaves every closed-cycle product unchanged. Thus it cannot supply a positive lower bound for all individual walk ratios independent of their length. This does not disprove a lower bound for the summed feedback \(\Gamma_\theta\): repeated cycles have decreasing absolute weights, and stationarity may control their total contribution. A comparison of the complete resolvents, or a summation that controls the number of repeated cycles, remains possible and unproved.

## Metric and remaining estimate

On a fixed separating circle, multiplication by \(t\) carries the ordinary \(L^2\) metric to

\[
\langle g,h\rangle_t
=\oint g\overline h\,|t|^{-2}\,\frac{|dz|}{2\pi|z|}.
\tag{36}
\]

Because \(P_-\) is orthogonal in the ordinary circle metric, \(E=tP_-t^{-1}\) is orthogonal for (36). Its invariant finite restriction is therefore an orthogonal projection for the restricted positive metric. The degree operator \(Q\) generally fails to be self-adjoint for that same metric. In particular, (36) does not imply that \(L_\theta\) is Hermitian or that its eigenvalues are real.

Equations (25), (31), (34), (34c), and (35) give a finite formulation of the remaining task: use the stationary moment constraints and the positive-kernel condition to exclude an eigenvalue \(-\theta\) of \(L_0\) throughout the physical interval when \(l^2\delta\) lies beyond the real crossing threshold. The weighted trace alone does not control a spectral gap, projection angles, or the optical resolvent. No inequality \(\mathfrak F_\theta\le\theta(1-\theta)-l^2\delta\) has been established here.

Even a real-axis exclusion theorem would leave the selected analytic branch and a quantitative neighborhood of the actual complex coarse path to control. The linearization preserves that distinction and makes no growing-catalog complex-path clearance claim.
