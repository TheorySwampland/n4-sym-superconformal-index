# First massive five-point amplitude and invariant thermal source

This calculation takes a concrete step beyond the coefficient hypothesis in [string-residue-bound.md](string-residue-bound.md). It evaluates the all-$\alpha'$ first-massive-level five-point sphere kernel on a symmetric kinematic slice, and nonzero polarized amplitudes including a pure $SO(9)$ scalar component. Separately, it derives the combination of local source coefficients that controls the classical black-brane one-point response and is unchanged by massive-field redefinitions. The calculated scalar is not the full Konishi superprimary projection, and the thermal invariant has not been determined numerically for type IIB. No finite-rank bound for [problem 117](../input/117-finite-n-thermal-bounce-polynomial-bound.md) is claimed.

The subsequent [Konishi graviton calculation](konishi-graviton-source.md) completes the leading flat-limit primary projection for a different polarization choice with all four gravitons in AdS$_5$. It retains the background-field and thermal-matching limitations explained here.

## Five-point setup

[Guillen–Johansson–Jusinskas–Schlotterer, arXiv:2104.03314v2, equations (15)–(17), (25), and (31)](https://arxiv.org/html/2104.03314v2#S4) expresses the first-massive-level type-II amplitude as

\[
\mathcal M_5=\mathcal A_R^{\mathsf T}G_5(\mathbf s)\mathcal A_L,
\qquad
\mathcal A=\begin{pmatrix}
\mathcal A(1,2,3,4\mid\underline5)\\
\mathcal A(1,3,2,4\mid\underline5)
\end{pmatrix}.
\tag{1}
\]

The two components are the source's Berends–Giele kinematic currents, including their exchange poles. The left and right copies encode the closed-string polarization; the transpose in (1) is an analytic bilinear, not an assumed positive thermal norm. The sphere kernel is the same function of its five independent invariants as in the massless amplitude, while the eliminated invariant obeys the massive on-shell relation.

Write

\[
a=s_{12},\quad b=s_{13},\quad c=s_{23},\quad d=s_{24},\quad e=s_{34},
\qquad A=a+b+c,\quad B=c+d+e.
\]

The first massive mass shell gives

\[
s_{14}=-1-a-b-c-d-e.
\tag{2}
\]

In the same ordering basis on both sides, $S_0=m^{-1}$, with

\[
m_{11}=\frac1{ae}+\frac1{cA}+\frac1{eB}+\frac1{Aa}+\frac1{Bc},
\qquad m_{12}=m_{21}=-\frac1{cA}-\frac1{cB},
\]

and $m_{22}$ obtained by $a\leftrightarrow b$, $d\leftrightarrow e$. The sphere measure is normalized by $\pi^{-2}$ as in Guillen et al.; no extra KLT factor of $\pi^2$ is retained.

## Exact symmetric channel

Take the analytic kinematic slice

\[
a=b=c=d=e=t,\qquad s_{14}=-1-5t.
\tag{3}
\]

These invariants can be realized by complex on-shell momenta. This is not a simultaneous low-energy limit of all six massless pair invariants: $s_{14}$ remains at the string mass scale as $t\to0$.

At (3),

\[
S_0=\frac{t^2}{15}\begin{pmatrix}7&2\\2&7\end{pmatrix}.
\]

Exchange of labels two and three diagonalizes the kernel in the normalized vectors $v_\pm=(1,\pm1)/\sqrt2$. Fixing worldsheet punctures $(z_1,z_4,z_5)=(0,1,\infty)$, the symmetric Parke–Taylor combination is

\[
\frac{{\rm PT}(1234)+{\rm PT}(1324)}{\sqrt2}
=-\frac1{\sqrt2\,z_2z_3(1-z_2)(1-z_3)}.
\]

Its sphere integral is therefore

\[
I_+(t)=\frac1{2\pi^2}\int_{\mathbb C^2}
\prod_{j=2,3}|z_j|^{2t-2}|1-z_j|^{2t-2}
|z_2-z_3|^{2t}\,d^2z_2d^2z_3.
\tag{4}
\]

The integral is absolutely convergent for $0<t<1/3$. Applying the complex Selberg formula with $n=2$, $\sigma=\tau=t$, $\theta=t/2$ gives, with $\gamma(x)=\Gamma(x)/\Gamma(1-x)$,

\[
I_+(t)=\frac{\gamma(t)^3\gamma(3t/2)^2}
{\gamma(t/2)\gamma(5t/2)\gamma(3t)}.
\]

The integral identity and its convergence domain are given in [Neretin, arXiv:2212.09112, equation (1.2) and conditions (1.3)–(1.5)](https://pmc.ncbi.nlm.nih.gov/articles/PMC11579084/). Since the corresponding eigenvalue of $S_0$ is $3t^2/5$, the exact sphere-kernel eigenvalue is

\[
\boxed{
G_+(t)=\frac{9t^4}{25}
\frac{\gamma(t)^3\gamma(3t/2)^2}
{\gamma(t/2)\gamma(5t/2)\gamma(3t)}.}
\tag{5}
\]

This is a basis-specified universal five-point kernel, not by itself a scalar thermal coupling. Equation (1) specifies how to combine it with physical polarization currents.

Let $F_+(t)=G_+(t)/[(3/5)t^2]$. Expanding the Gamma functions gives the convergent series for $|t|<1/3$

\[
\log F_+(t)=2\sum_{\substack{k\geq3\\k\ {m odd}}}
\frac{\zeta(k)}k
\left[2^{-k}+(5/2)^k+3^k-3-2(3/2)^k\right]t^k.
\tag{6}
\]

In particular,

\[
\log F_+(t)=22\zeta(3)t^3+129\zeta(5)t^5+O(t^7).
\]

All coefficients in (6) are positive. Using $\zeta(k)\leq\zeta(3)$ and dropping negative terms in the bracket proves the explicit all-orders bound

\[
\boxed{
e^{22\zeta(3)t^3}\leq F_+(t)
\leq\exp\!\left[\frac{54\zeta(3)t^3}{1-9t^2}\right],
\qquad0<t<\frac13.}
\tag{7}
\]

Thus this first-massive-level interaction channel is uniformly bounded on every closed subinterval below its first positive singularity. No derivative-expansion truncation is used in (5) or (7). This is a bound in the specified analytic on-shell kinematics, not a bound after insertion on the black-brane background.

### Antisymmetric channel

The other Parke–Taylor combination contains the polynomial $P=z_2+z_3-2z_2z_3$ and one extra inverse power of $z_2-z_3$. Its integral is a complex Selberg integral with $\sigma=\tau=t$, $\theta=(t-1)/2$, and insertion $P\overline P$. The resulting second eigenvalue is

\[
\boxed{
G_-(t)=\frac{t^4}{9}
\frac{\gamma(t)^3\gamma(1/2+3t/2)^2}
{\gamma(1/2+t/2)\gamma(1/2+5t/2)\gamma(3t)}.}
\tag{7a}
\]

Here is a way to derive the polynomial moment without assuming a nonexistent common convergence domain. For regularized Selberg periods with parameters $(a,b,c)$, twisted integration by parts gives the cohomology identities

\[
[z_2+z_3]=\frac{2(a+c)}{a+b+2c}[1],
\qquad
[z_2z_3]=\frac{a(a+c)}{(a+b+c)(a+b+2c)}[1].
\]

They follow by differentiating respectively $z_i(1-z_i)$ and $z_i(1-z_i)z_j$, with $i\ne j$, against the holomorphic Selberg weight. Thus $[P]=\mu[1]$, where $\mu=2(a+c)(b+c)/[(a+b+c)(a+b+2c)]$. Pairing the holomorphic and antiholomorphic regularized periods multiplies the meromorphic Selberg expression by $\mu^2$. At the required parameters, $\mu=(3t-1)/(5t-1)$; using $\gamma(x+1)=-x^2\gamma(x)$ yields (7a).

This argument concerns meromorphically continued periods, not an ordinary positive expectation identity. The uninserted Selberg integral at these shifted parameters is divergent; the inserted integral itself is absolutely convergent for $0<t<1/5$. In particular, no claim that the variance of $P$ vanishes in a positive measure is involved.

For $F_-(t)=G_-(t)/(t^2/3)$,

\[
\log F_-(t)=2\sum_{\substack{k\geq3\\k\ {\rm odd}}}\frac{\zeta(k)}k
\left\{3^k-3+(2^k-1)[2^{-k}+(5/2)^k-2(3/2)^k]\right\}t^k.
\]

Its first terms are $58\zeta(3)t^3+1119\zeta(5)t^5$. The same positive-series argument proves

\[
e^{58\zeta(3)t^3}\leq F_-(t)
\leq\exp\!\left[\frac{250\zeta(3)t^3}{1-25t^2}\right],
\qquad0<t<\frac15.
\tag{7b}
\]

Equations (5) and (7a) determine the full $2\times2$ kernel on the slice: its diagonal entries are $(G_++G_-)/2$ and off-diagonal entries are $(G_+-G_-)/2$.

Gamma duplication also gives the compact determinant identity

\[
\boxed{\det G_5(t)=\frac{t^8}{25}\frac{\gamma(t)^5}{\gamma(5t)}.}
\tag{7c}
\]

Its leading term is $t^4/5$, and

\[
\log\frac{\det G_5(t)}{t^4/5}
=80\zeta(3)t^3+1248\zeta(5)t^5+O(t^7).
\]

Indeed, $I_+I_-=\gamma(t)^5/\gamma(5t)$ follows immediately from $\gamma(x)\gamma(x+1/2)=2^{1-4x}\gamma(2x)$.

## Matrix and polarized amplitude datum

The first closed-string correction gives a second way to display the computed five-point information:

\[
G_5(t)=\frac{t^2}{15}\begin{pmatrix}7&2\\2&7\end{pmatrix}
+\frac{2\zeta(3)t^5}{15}\begin{pmatrix}122&-23\\-23&122\end{pmatrix}
+O(t^7).
\tag{8}
\]

Here the open-string cubic-zeta matrix specializes to

\[
M_3=t^3\begin{pmatrix}20&-9\\-9&20\end{pmatrix},
\qquad G_5=S_0[1+2\zeta(3)M_3+\cdots].
\]

The general $M_3$ entries follow from [Schlotterer–Stieberger, arXiv:1205.1516v3, equations (2.19)–(2.20)](https://arxiv.org/abs/1205.1516v3); the same-basis symmetry $S_0M_3=M_3^{\mathsf T}S_0$ is respected. The source's convention-dependent $\pi^2$ factor is removed consistently with (4). The symmetric eigenvalue of (8) agrees with the direct integral (5).

A nonzero full polarized component can also be evaluated. Set $\alpha'=4$, so the first massive mass squared is one and $k_i\cdot k_j=s_{ij}/2$. Choose two orthonormal vectors $E,F$ transverse to all momenta, four traceless graviton polarizations

\[
h_i=\frac{E\otimes F+F\otimes E}{\sqrt2},
\qquad i=1,2,3,4,
\]

and the massive closed-string polarization $T\otimes T$, where $T=(E\otimes E-F\otimes F)/\sqrt2$ is a transverse traceless open-string spin-two polarization. Summing the sixteen left/right assignments of the external gravitons in the Berends–Giele currents gives

\[
\mathcal M_5^{T\otimes T}(t)
=-\frac{16}{3}\left(\frac{1+6t}{1+3t}\right)^2F_+(t),
\tag{9}
\]

in the source's stripped coupling convention. Its first cubic-zeta term is

\[
-\frac{352}{3}\zeta(3)t^3
\left(\frac{1+6t}{1+3t}\right)^2.
\]

Equation (9) includes the field-theory exchange terms present in those currents. It is an on-shell amplitude and is invariant under local field redefinitions. The massive polarization contains several little-group components and has not been projected onto the Konishi superprimary. Consequently (9) must not be read as the value of a Konishi $\Phi(W^2)^2$ coefficient. It is a nontrivial first-massive-level five-point datum and a calculational benchmark for that projection.

The normalized $SO(9)$ scalar in $44\otimes44$ can be isolated with the projector

\[
\frac1{\sqrt{44}}\left[\frac12(P_{mp}P_{nq}+P_{mq}P_{np})-\frac19P_{mn}P_{pq}\right],
\qquad P_{mn}=\eta_{mn}+k_{5m}k_{5n}.
\]

For the same four graviton polarizations, the exact result is

\[
\mathcal M_{44}(t)=B_+(t)G_+(t)+B_-(t)G_-(t),
\tag{9a}
\]

\[
B_+(t)=\frac{2\sqrt{11}(3321t^4+3204t^3+1374t^2+248t+17)}{33t^2(1+3t)^2},
\]

\[
B_-(t)=\frac{2\sqrt{11}(189t^3+75t^2+31t+5)}{11t^2(1+5t)}.
\]

This gives an all-$\alpha'$ scalar component, with $\mathcal M_{44}(0)=152\sqrt{11}/165$ by continuity. The coefficient multiplying $\zeta(3)$ begins with $(5144\sqrt{11}/165)t^3$. On $0<t<1/5$, both $B_\pm$ are positive, and (7), (7b) give an explicit upper bound for this component. This scalar is one component of the first massive closed-string multiplet; identifying the AdS Konishi superprimary also requires its other tensor-product and Ramond–Ramond components. That identification has not been made in this calculation.

## Invariant source on the black brane

The local coefficient $\alpha_p$ alone is not the invariant thermal datum. This can be seen explicitly without choosing a string-field basis. On the fixed classical AdS$_5$ black brane, let $w=(z/z_0)^4$, $h=\Delta/4$, and $H=h(h-1)$. For the minimally coupled scalar, write its homogeneous radial operator as

\[
\mathscr L_h=w^2\partial_w[(1-w)\partial_w]-H.
\]

For a monomial,

\[
\mathscr L_h w^q=[q(q-1)-H]w^q-q^2w^{q+1}.
\tag{10}
\]

Let $\mathscr B_h[J]$ denote the coefficient of $w^h$ in the source-free-boundary, horizon-regular solution of $\mathscr L_h\Phi=J$, defined by analytic subtraction of the local boundary powers as in [Berenstein–Mancilla, arXiv:2211.05144](https://arxiv.org/html/2211.05144). For nonresonant $h$, its monomial response obeys

\[
\frac{\mathscr B_h[w^{q+1}]}{\mathscr B_h[w^q]}
=\frac{(q-h)(q+h-1)}{q^2}
=\frac{q(q-1)-H}{q^2}.
\tag{11}
\]

This follows either from the Gamma expression in [string-residue-bound.md](string-residue-bound.md) or directly from (10): $w^q$ is horizon regular and has no $w^h$ component when $h$ is not an integer. Define the normalized response functional

\[
\mathscr I_h[J]=\frac{\mathscr B_h[J]}{\mathscr B_h[w^2]}.
\]

For a source through degree four, the exact invariant combination is

\[
\boxed{
\mathscr I_h[j_2w^2+j_3w^3+j_4w^4]
=j_2+\frac{2-H}{4}j_3
+\frac{(2-H)(6-H)}{36}j_4.}
\tag{12}
\]

More generally, $\mathscr I_h[w^q]=\prod_{r=2}^{q-1}[r(r-1)-H]/r^2$. This is a response invariant of the full source polynomial; it does not privilege one curvature basis.

A local massive-field redefinition shifts the source by $\mathscr L_h F$ and shifts the solution by $F$. Equation (11) gives

\[
\mathscr I_h[\mathscr L_hF]=0
\tag{13}
\]

for polynomial local $F$ with no $w^h$ component. For example, $F=f_2w^2$ changes $(j_2,j_3)$ by $((2-H)f_2,-4f_2)$; $F=f_3w^3$ changes $(j_3,j_4)$ by $((6-H)f_3,-9f_3)$. Both leave (12) unchanged. Derivatives acting on a whole scalar source are correspondingly redundant in this response: $\mathscr B_h[\Box F]=m^2\mathscr B_h[F]$ when boundary and horizon terms vanish and $m^2L^2=16H$. This removes a class of apparent independent higher-derivative coefficients.

At integer $h$, a local $F$ can itself contain $w^h$. The separated one-point coefficient then has the familiar operator-mixing ambiguity; the exact physical quantity is a consistently transformed resonant packet and boundary dictionary. Equation (13) is not a prescription to ignore that ambiguity at a pole. The [resonant transfer estimate](resonant-transfer.md) addresses the separate gap-free propagation problem once the physical source vectors are known.

## Explicit curvature projection

In a Euclidean orthonormal frame, the black-brane Weyl sectional eigenvalues are $(w/L^2)$ times

\[
3\quad\hbox{once},\qquad -1\quad\hbox{six times},\qquad +1\quad\hbox{three times}.
\]

Consequently,

\[
W^2=\frac{72w^2}{L^4},\qquad
I_3:=W_{ab}{}^{cd}W_{cd}{}^{ef}W_{ef}{}^{ab}
=\frac{192w^3}{L^6},
\]

\[
I_4:=W_{ab}{}^{cd}W_{cd}{}^{ef}W_{ef}{}^{gh}W_{gh}{}^{ab}
=\frac{1440w^4}{L^8},\qquad
(W^2)^2=\frac{5184w^4}{L^8}.
\tag{14}
\]

For the illustrative covariant source

\[
J_{\rm phys}=\alpha_2W^2+\alpha_3 I_3
+\beta_4(W^2)^2+\gamma_4 I_4,
\]

the dimensionless radial source is $J=(L^2/16)J_{\rm phys}$. Its response combination is therefore

\[
\boxed{
\mathscr I_h[J]
=\frac{9\alpha_2}{2L^2}
+\frac{3(2-H)\alpha_3}{L^4}
+\frac{(2-H)(6-H)}{L^6}
\left(9\beta_4+\frac52\gamma_4\right).}
\tag{15}
\]

The displayed curvature basis is illustrative, not a complete type-IIB operator basis. Other quartic Weyl contractions contribute through their value on the same tensor. Derivative and five-form terms, corrections to the scalar kinetic operator, and corrections to the background must be included before (15) can be identified with a physical string answer. Equations (12)–(15) specify which linear combination a matching calculation must ultimately determine in this fixed-background source approximation.

## What the on-shell data fixes

The full five-point amplitude fixes an on-shell interaction class. It does not fix a coefficient called $\Phi(W^2)^2$ independently of the choice of lower-point covariant vertices, derivative basis, and exchange subtraction. Adding a term proportional to the free massive equation can leave a three-point amplitude unchanged while shifting its covariant higher-point completion; the associated changes in contact and exchange diagrams cancel in the full amplitude. The thermal counterpart of that cancellation is (13).

A concrete matching procedure would use the full polarization-dependent three-, four-, and five-point amplitudes, choose a complete covariant basis modulo integrations by parts and equations of motion, subtract the exchange terms in that same basis, and evaluate the resulting source class by (12). A single component such as (9), or a single Mandelstam slice, cannot distinguish all those tensors. Furthermore, the AdS$_5\times S^5$ black brane has a nonzero Ramond–Ramond five-form. Pure flat-space graviton amplitudes do not separate terms involving that field from curvature terms which become equivalent only after using the full type-IIB equations. Their matching requires the corresponding polarization sectors, not just the NS–NS component computed here.

There is also no ordinary all-soft expansion with a fixed first-massive external leg: equation (2) prevents it. An expansion in the five independent small variables is a definite analytic corner with a hard eliminated invariant. Treating its first cubic-zeta coefficient as a standalone low-energy Wilson coefficient would be incorrect.

The new data obtained here is the exact kernel (5), (7a), its bounds (7), (7b), the full polarized amplitudes (9), (9a), and the field-redefinition-invariant thermal source functional (12). The remaining calculation is the full Konishi/supermultiplet and background-field projection into that functional, with its exchange and kinetic corrections. That is a specific dynamical matching problem; it has not been replaced by a bound on an arbitrarily chosen local coefficient.

The [multiplicity extension](string-multiplicity-kernel.md) evaluates and bounds the uniform ordering channel for arbitrarily many punctures as a formal Selberg period. Its positive symmetric kinematics has Gram rank $n+2$ for $n$ integrated punctures and ceases to be realizable in ten dimensions when $n>8$. That formal all-multiplicity bound therefore does not close the all-orders physical source hypothesis.

## Reproduction

Run `uv run research/n4-sym-thermal-bounce-polynomial-bound/work/first-massive-source.py` for the exact matrix, radial recurrence, Weyl-contraction, and Gamma-series algebra. The symbolic calculation verifies the same-basis symmetry of $S_0M_3$ and annihilation of the field-redefinition source for powers two through eight; equation (11) proves the latter for all powers. The separate [component calculation](first-massive-component.py) reproduces (9), (9a) from the bosonic Berends–Giele recursion and checks sixteen chiral Ward tensor replacements exactly. These computations concern the stated tree-level amplitude and fixed-background response, not an exact SYM thermal correlator.
