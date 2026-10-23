# Conditional period algebra and its determinant growth

Date: 2026-10-23. Batch 30. The complete first conditional trace has an exact finite-dimensional period system when another spectator is shifted by \(p\). Its multiplication determinant is a closed product of the actual physical theta multipliers. A sequence of legal spectator configurations on the common graph makes this determinant grow at a positive quadratic rate and forces the spectral radius of the period operator to grow exponentially in rank.

This gives both a precise recursive source object and an obstruction to bounding period transport on the full conditional Bethe algebra by a polynomial source base. It is not a lower bound for the complete signed index. The weighted trace can cancel the growing eigendirections. An independent algebra and geometry check found no sign or domain error in the determinant and growth calculation; the full signed trace remains unresolved.

## Physical conditional algebra

Keep \(\beta=\pi/\sqrt{15}\), \(\gamma=\pi/5\), \(\zeta=e^{2\pi i/5}\), \(p=e^{-\beta-i\gamma}\), \(t=e^{-\delta_N}\zeta\), \(v=pe^{\delta_N/2}\zeta^2\), \(\delta_N=\beta/N^2\), and the complete \(W,R\) of [the common-graph conditional theorem](finite-beta-common-graph-conditional-trace-29.md). Thus

\[
W(px)=R(x)W(x),\qquad R(px)=R(x),\qquad R(x^{-1})=R(x)^{-1}.
\tag{1}
\]

Use a common graph satisfying \(\beta-B_h>2\delta_N\). There are two coordinates \(x,y\) and \(M-1\) further distinct spectators \(z_a\), so the physical rank is \(N=M+1\). Fix all spectator points on this graph and put

\[
r_y(x)=R(x/y),\qquad
A(x)=\prod_{a=1}^{M-1}R(x/z_a),\qquad
B(y)=\prod_{a=1}^{M-1}R(y/z_a).
\tag{2}
\]

The two full-coordinate multipliers are

\[
Q_x(x,y)=r_y(x)A(x),\qquad
Q_y(x,y)=B(y)/r_y(x).
\tag{3}
\]

The complete conditional theorem identifies the first integrated coordinate with the degree-\(D\) divisor

\[
D_y=\{Q_x=1\}\subset E=\mathbb C^\times/p^{\mathbb Z},
\qquad D=3M,
\tag{4}
\]

counting multiplicity. The strict layer ordering there ensures that the poles and zeros of \(r_y,A\) are disjoint for distinct spectators. In particular \(r_y\) is a unit on \(D_y\). Let

\[
\mathcal A_y=H^0(D_y,\mathcal O_{D_y}),\qquad
\mathsf T_y=m_{Q_y}\in\operatorname{End}(\mathcal A_y).
\tag{5}
\]

This finite algebra includes colliding Bethe roots with their multiplicity. The operator is multiplication by the complete physical multiplier, not by a truncated source. Its eigenvalues are \(Q_y(q,y)\) at the roots in (4), counted with their local lengths.

## The actual source recurrence

Retain all pairs involving \(x,y\):

\[
F(x,y)=W(x/y)\prod_aW(x/z_a)\prod_aW(y/z_a).
\tag{6}
\]

For an elliptic mark \(h\), define the grouped residue covector

\[
\ell_y(h)=\sum_{q\in D_y}
\operatorname{Res}_{x=q}
\frac{F(x,y)h(x,y)}{1-Q_x(x,y)}\frac{dx}{x}.
\tag{7}
\]

The sum means complete local residues, including higher residues at multiple roots. As usual a sufficiently small representative annulus displacement avoids roots on its boundary. Since \(F(px,y)=Q_xF(x,y)\), the class of \(F\) modulo \(1-Q_x\) descends to the divisor; normal changes under a period affect only a holomorphic term in (7). Thus (7) is a well-defined covector on \(\mathcal A_y\).

The function \(Q_x\) is unchanged under \(y\mapsto py\). Hence \(\mathcal A_{py}=\mathcal A_y\) canonically, while

\[
F(x,py)=Q_y(x,y)F(x,y),\qquad Q_y(x,py)=Q_y(x,y).
\tag{8}
\]

For a mark invariant under this spectator period,

\[
\boxed{\ell_{py}(h)=\ell_y(\mathsf T_y h),\qquad
\ell_{p^k y}(1)=\ell_y(\mathsf T_y^k1).}
\tag{9}
\]

These are meromorphic continuation identities, with grouped root representatives transported coherently. They do not assert that all intermediate spectator positions remain on the original contour.

If \(\det(sI-\mathsf T_y)=\sum_{j=0}^D c_j(y)s^j\), Cayley–Hamilton gives the exact scalar recurrence

\[
\boxed{\sum_{j=0}^D c_j(y)\ell_{p^{k+j}y}(1)=0.}
\tag{10}
\]

The coefficients are elliptic in \(y\) on regular parameter charts. This explains precisely why the first scalar conditional integral cannot simply be replaced by a lower-rank bare index: it is one component of a degree-\(3M\) period system with its actual source covector.

Away from \(\det(I-\mathsf T_y)=0\), the next difference equation also has the exact inverse-free expression

\[
H(y)=
\frac{\ell_y(\operatorname{adj}(I-\mathsf T_y)1)}
{\det(I-\mathsf T_y)},\qquad
H(y)-H(py)=\ell_y(1).
\tag{11}
\]

A contour formula for (11) must retain every pole of this meromorphic source, including parameter contacts of its algebra and source frames. Equation (11) alone does not authorize keeping only simple joint Bethe roots.

## Exact multiplication determinant

Define the physical pair function

\[
\mathcal E(u)=
\frac{R(t/u)R(v/u)^2}{R(tu)R(vu)^2}.
\tag{12}
\]

Then

\[
\boxed{
\det\mathsf T_y=
\frac{B(y)^{3M}}
{\displaystyle\prod_{a=1}^{M-1}\mathcal E(y/z_a)}.}
\tag{13}
\]

This identity holds intrinsically on the finite algebra, including nonreduced fibers by continuation.

Here is a derivation retaining the shared-pole signs. Set \(f=1-r_yA\), and apply the product formula for the tame symbol
\(\{f,r_y\}_q=(-1)^{\operatorname{ord}_qf\,\operatorname{ord}_qr_y}
f^{\operatorname{ord}_qr_y}/r_y^{\operatorname{ord}_qf}\)
on the compact elliptic curve. This is the form of Weil reciprocity allowing common divisors; see [Enge, section 2.3](https://arxiv.org/pdf/1301.5520).

At a zero of \(f\), the symbol is \(r_y(q)^{-\operatorname{ord}_qf}\). At a zero of \(r_y\), one has \(f=1\), so the symbol is one. If \(b\) is a pole of \(r_y\) of order \(k\), then \(f\sim-r_yA\), and the symbol is
\((-1)^{k^2}(r_y/f)^k=A(b)^{-k}\).
At a pole \(a\) of \(A\) of order \(k\), it is \(r_y(a)^k\). No other point contributes. Thus

\[
\prod_{q\in D_y}r_y(q)
=
\frac{\displaystyle\prod_{a\in\operatorname{Pole}(A)}
r_y(a)^{-\operatorname{ord}_aA}}
{\displaystyle\prod_{b\in\operatorname{Pole}(r_y)}
A(b)^{-\operatorname{ord}_br_y}}.
\tag{14}
\]

The poles of \(r_y\) are \(ty\), of order one, and \(vy\), of order two, on the elliptic curve. Those of \(A\) are the corresponding \(tz_a,vz_a\). Substituting them into (14) yields

\[
\prod_{q\in D_y}r_y(q)
=\prod_{a=1}^{M-1}
\frac{R(tz_a/y)R(vz_a/y)^2}
{R(ty/z_a)R(vy/z_a)^2}
=\prod_a\mathcal E(y/z_a).
\tag{15}
\]

Finally \(Q_y=B/r_y\), and multiplication determinants multiply function values with local multiplicity. This proves (13). In particular no inverse Bethe derivative or separation between Bethe roots enters this determinant.

## A legal growing-rank obstruction

The full physical multiplier has a strictly positive modulus on a fixed point of the limiting triangular arc. Write

\[
u_*=p^{1/4},\qquad
\epsilon=e^{-\pi\sqrt{15}/2},\qquad
\kappa=\log|R_0(u_*)|.
\tag{16}
\]

The exact odd Fourier coefficients in [the folded Hessian calculation](finite-beta-triangular-folded-hessian.md), evaluated at \(s=1/4\), give

\[
\boxed{
\kappa=
2\sum_{\substack{m\ge1\\m\ {\rm odd}}}
\frac{\epsilon^m(1-\epsilon^{4m})(1+\epsilon^{2m})^2}
{m(1+\epsilon^{10m})}>0.}
\tag{17}
\]

Every term is positive: the alternating sign of the physical coefficient cancels the sign of \(\sin(\pi m/2)\). This is the complete multiplier, not a first-mode approximation. For example the first term alone is a strict positive lower bound; the series converges geometrically.

At physical rank \(N=M+1\), use the simple tilt
\(\eta_N=\gamma/(2\beta\sqrt N)\) of the common-graph construction and choose

\[
y_N=p^{e^{i\eta_N}/4},\qquad
z_{a,N}=p^{e^{i\eta_N}s_{a,N}},\qquad
s_{a,N}=\frac{a-M/2}{N^4},\quad 1\le a<M.
\tag{18}
\]

For large \(N\), these are distinct points in the unchanged linear part of the same complete common graph. The original regulator remains \(\delta_N\). All ratios \(y_N/z_{a,N}\) tend uniformly to \(u_*\).

The zero-regulator functions \(R_0,\mathcal E_0\) are finite and nonzero at \(u_*\). Indeed the divisor of \(R_0\) lies at \(\zeta^j p^n\). The arguments \(u_*,t_0u_*,t_0/u_*,v_0u_*,v_0/u_*\) have noninteger quarter-period radial exponents and therefore avoid those divisors. Uniform convergence in a fixed neighborhood consequently gives

\[
\sum_{a=1}^{M-1}\log|R_{\delta_N}(y_N/z_{a,N})|
=(M-1)(\kappa+o(1)),
\]
\[
\sum_{a=1}^{M-1}\log|\mathcal E_{\delta_N}(y_N/z_{a,N})|
=O(M).
\tag{19}
\]

Equation (13) proves the quadratic determinant limit

\[
\boxed{
\lim_{N\to\infty}\frac1{N^2}\log|\det\mathsf T_{y_N}|
=3\kappa>0.}
\tag{20}
\]

The algebra dimension is only \(3M\). Hence its spectral radius obeys

\[
\boxed{
\liminf_{N\to\infty}\frac1N
\log\rho(\mathsf T_{y_N})\ge\kappa>0.}
\tag{21}
\]

Every operator norm dominates the spectral radius. No change of basis or positive definite metric can therefore turn these actual period operators into a uniformly polynomially bounded family. This is stronger than identifying an ill-conditioned choice of Bethe eigenvectors.

## Scope of the obstruction

The points (18) are legal spectator data for the full conditional identity. They are not a claimed saddle or a typical configuration. The pair factor among the clustered spectators and the physical residue covector in (7) remain essential; neither is bounded below here. Large period eigenvalues need not produce a large signed conditional integral.

The result rules out one concrete shortcut: retaining the full conditional Bethe algebra and requiring its next period operation to have only polynomial operator norm cost, uniformly over the remaining physical graph. Its exact period system already has exponentially large spectral radius on admissible data. A smaller quotient generated and detected by the actual source could remove invisible growing modes; whether that happens is not decided here.

The original \(SU(N)\) prefactor \(I_{1,\delta_N}^{N-1}/N!\), the untouched spectator pair density, and the same \(\delta_N\) multiply (7) in the full index. They were not recomputed at a reduced rank. Equations (9)--(15) retain the complete signed source algebra; an effective next step would estimate its actual covector on the growing eigendirections, or a complete signed resolvent trace, rather than its transport norm alone. No pressure or entropy conclusion follows from (20)--(21).
