# An exact inner-lattice inverse in the bounded-primitive norm

Date: 2026-10-25. The uniform infinite seam lattice has a nonlinear inverse for every sufficiently small force with a bounded discrete primitive. Its displacement can grow logarithmically, while its relative strain remains uniformly small. The nonlinear remainder stays in the same force space because its primitive is an absolutely convergent flux across a lattice cut.

This supplies an inverse-compatible inner force component that does not multiply the first few mesh rows by a coarse \(\log^2N\) weight. For physical seam spacing \(s\asymp1/(N\log N)\), the small parameter is \(|Ns|\) times the primitive norm of the physical force, so a fixed bounded inner force primitive becomes perturbative at large rank. The theorem is for the infinite uniform rational model. Transferring it to varying spacing, a finite window, the actual phase catalog, and the complete source remains a separate patching problem.

The linear potential is already established in [the infinite optical join](finite-beta-infinite-optical-join-35.md). The new assertion is its nonlinear closure and exact inverse in the same primitive space, together with explicit localized-force and tail consequences. The deductions await separate independent review.

## Linear potential and the force space

For sequences indexed by \(\mathbb Z\), put

\[
(AV)_j=2\sum_{n\ne0}\frac{V_j-V_{j-n}}{n^2},
\qquad
\Delta R_j=R_{j+1}-R_j.
\tag{1}
\]

The Fourier symbol is

\[
a(\theta)=2\pi|\theta|-\theta^2,
\qquad -\pi\le\theta\le\pi.
\tag{2}
\]

Let \(\mathcal B=\ell^\infty(\mathbb Z;\mathbb C)/\mathbb C\), with quotient norm

\[
\|[R]\|_{\mathcal B}=\inf_{c\in\mathbb C}\|R-c\|_\infty.
\tag{3}
\]

A force belongs to the inner primitive space when \(f=\Delta R\) for some bounded \(R\). Its norm is \(\|f\|_{\mathcal P}=\|[R]\|_{\mathcal B}\). The primitive is unique modulo a constant, so this is a Banach norm. In particular \(\|f\|_\infty\le2\|f\|_{\mathcal P}\). The definition is independent of a finite inner window or its location.

Use the established even potential

\[
G_j=\frac1{2\pi^2}\int_0^{2\pi}
\frac{1-\cos(j\theta)}\theta\,d\theta,
\qquad G_0=0,
\qquad AG=-\delta_0.
\tag{4}
\]

Write \(D=\Delta G\) and \(b_j=D_j-D_{j-1}\). The facts needed here are

\[
\begin{gathered}
G_j=\frac{\log|j|}{2\pi^2}+O(1),
\qquad
\sum_k|D_{k+j}-D_k|=4G_{|j|},\\
\|b\|_1=4G_1=:\mathfrak c<0.494,
\qquad \sum_kb_k=0.
\end{gathered}
\tag{5}
\]

For \([R]\in\mathcal B\), define the anchored potential

\[
\boxed{
(T[R])_j
=-\sum_k[D_{j-k}-D_{-k}]R_k,
\qquad (T[R])_0=0.
}
\tag{6}
\]

Its kernel is absolutely summable and has sum zero, so (6) is independent of the representative. The linear identities and bounds are

\[
\boxed{
AT[R]=\Delta R,
\qquad
\|\Delta T[R]\|_\infty\le\mathfrak c\|[R]\|_{\mathcal B},
\qquad
|(T[R])_i-(T[R])_j|
\le4G_{|i-j|}\|[R]\|_{\mathcal B}.
}
\tag{7}
\]

The force sum in (1) is absolutely convergent for these logarithmically growing potentials. The construction and Fubini justification are those of the optical-join note, with its factor \(2\pi i\) removed. Formula (6) is injective on the quotient because (7) gives \(\Delta R=0\) when \(T[R]=0\).

The natural displacement space in this theorem is the explicit image \(T\mathcal B\), with norm \(\|T[R]\|_X=\|[R]\|_{\mathcal B}\). It is a Banach space and comes with the two concrete geometric bounds in (7). This is not an assumed inverse for an unspecified operator.

## Nonlinear rational force

On the lattice positions \(j+V_j\), define the force relative to the unperturbed lattice by

\[
\mathcal F(V)_i
=2\sum_{j\ne i}
\left[
\frac1{i-j+V_i-V_j}-\frac1{i-j}
\right].
\tag{8}
\]

For \(V=T[R]\), the sum converges absolutely: each difference is bounded by a constant times \(G_{|i-j|}/|i-j|^2\), provided its strain is below one. Its linearization is \(-A\), and the exact remainder is

\[
\mathcal F(V)=-AV+Q(V),
\qquad
Q(V)_i=\sum_{j\ne i}E_{ij}(V),
\tag{9}
\]

where

\[
\boxed{
E_{ij}(V)
=\frac{2(V_i-V_j)^2}
{(i-j)^2[i-j+V_i-V_j]},
\qquad E_{ji}(V)=-E_{ij}(V).
}
\tag{10}
\]

This antisymmetry is retained exactly. There is no absolute summation of the original reciprocal lattice force in (8).

For \(P=\|[R]\|_{\mathcal B}\) and \(\mathfrak cP\le\eta<1\), (7) protects every denominator by

\[
|i-j+V_i-V_j|\ge(1-\eta)|i-j|.
\tag{11}
\]

Define the finite constant

\[
S_G=\sum_{k\ge1}\frac{G_k^2}{k^2}<\infty.
\tag{12}
\]

Its finiteness follows directly from logarithmic growth in (5). No rank or inner cutoff enters (12).

## The primitive is a cut flux

Define

\[
\boxed{
\mathcal R_Q(V)_a
=\sum_{i<a\le j}E_{ij}(V).
}
\tag{13}
\]

For a fixed edge length \(k=j-i\ge1\), exactly \(k\) edges cross the cut at \(a\). By (7), (10), and (11), each has magnitude at most
\(32P^2G_k^2/[(1-\eta)k^3]\). Hence (13) converges absolutely and

\[
\boxed{
\|\mathcal R_Q(V)\|_\infty
\le \frac{32S_G}{1-\eta}P^2.
}
\tag{14}
\]

Moving the cut one site to the right adds the edges from \(a\) to its right and removes the edges from its left to \(a\). Antisymmetry and absolute convergence therefore give

\[
\boxed{
\mathcal R_Q(V)_{a+1}-\mathcal R_Q(V)_a=Q(V)_a.
}
\tag{15}
\]

Thus \(Q(V)\) has a bounded primitive. A merely rowwise maximum estimate would not imply (15) with a bounded primitive; the crossing-edge count is the additional ingredient.

The same computation is stable under differences. Suppose \(V=T[R]\), \(W=T[S]\), \(P=\|[R]\|_{\mathcal B}\), \(P'=\|[S]\|_{\mathcal B}\), and both strains are at most \(\eta\). Since

\[
\frac{d}{dz}\frac{z^2}{1+z}
=\frac{z(2+z)}{(1+z)^2},
\]

the line segment between the two edge strains remains in \(|z|\le\eta\). Using (7) on the difference potential gives

\[
\boxed{
\|\mathcal R_Q(V)-\mathcal R_Q(W)\|_\infty
\le K_\eta(P+P')\|[R]-[S]\|_{\mathcal B},
\qquad
K_\eta=\frac{32(2+\eta)}{(1-\eta)^2}S_G.
}
\tag{16}
\]

The constant in (16) is deliberately not optimized. Equations (14)–(16) prove a quadratic and difference bound in the same primitive force space. They also apply to complex displacements: the proof uses the holomorphic reciprocal identity and a modulus lower bound, not an ordering of the perturbed positions.

## Exact nonlinear inverse

Let \(f=\Delta R_f\), and set \(\varepsilon=\|f\|_{\mathcal P}\). Choose

\[
\varepsilon_0
=\min\left\{\frac1{4\mathfrak c},
\frac1{8K_{1/2}}\right\}>0.
\tag{17}
\]

If \(\varepsilon\le\varepsilon_0\), solve on the quotient Banach space

\[
\boxed{
[R]=-[R_f]+[\mathcal R_Q(T[R])].
}
\tag{18}
\]

On the ball \(\|[R]\|_{\mathcal B}\le2\varepsilon\), the strain is at most \(1/2\). Equation (14) maps the ball into itself, and (16) gives a contraction factor at most \(4K_{1/2}\varepsilon\le1/2\). The Banach fixed-point theorem therefore gives a unique solution in that ball. Applying \(\Delta\) to (18) and using (7), (9), and (15) proves the exact nonlinear equation

\[
\boxed{
\mathcal F(V)=f,
\qquad V=T[R],\qquad V_0=0.
}
\tag{19}
\]

The solution obeys

\[
\boxed{
\|V\|_X\le2\varepsilon,
\qquad
\|\Delta V\|_\infty\le2\mathfrak c\varepsilon,
\qquad
|V_i-V_j|\le8\varepsilon G_{|i-j|}.
}
\tag{20}
\]

Uniqueness is asserted in the displayed potential ball, with the anchor fixing translation. It is not a claim about every possible infinite configuration with small pointwise strain. The iteration (18) is a frozen-linear-inverse contraction; no finite-dimensional limit or unproved convergence of growing Dirichlet sections is used.

## Physical seam normalization

For a uniform complex physical spacing \(s\ne0\), write the positions as

\[
r_j=s(j+V_j),\qquad h_j=sV_j.
\]

The normalized physical rational force is

\[
f^{\rm phys}(h)=\frac1{Ns}\mathcal F(V).
\tag{21}
\]

Thus the smallness requirement for a prescribed physical force \(g\) is

\[
\boxed{
|Ns|\,\|g\|_{\mathcal P}\le\varepsilon_0.
}
\tag{22}
\]

The exact solution satisfies

\[
\sup_{i\ne j}\frac{|h_i-h_j|}{|s(i-j)|}
\le2\mathfrak c|Ns|\|g\|_{\mathcal P},
\qquad
|h_i-h_j|
\le8N|s|^2\|g\|_{\mathcal P}G_{|i-j|}.
\tag{23}
\]

At the seam scale \(s=C/(N\Lambda)\), with \(|\Lambda|\asymp\log N\), this becomes

\[
\text{relative strain}=O_M(\|g\|_{\mathcal P}/\log N),
\qquad
|h_i-h_j|
\le\frac{C_M\|g\|_{\mathcal P}}{N\log^2N}
\log(2+|i-j|).
\tag{24}
\]

This is the scale of the established inner optical correction, now with an exact nonlinear infinite-lattice solution. It is compatible with a primitive force component of order one on the first mesh rows. It does not estimate the error caused by replacing the actual nonuniform seam coordinates by the single spacing \(s\).

## Localized force and its unavoidable tail

A localized force \(f\in\ell^1\) has a bounded primitive, so the nonlinear theorem applies when that primitive is small. There is also a sharper linear estimate directly from the potential:

\[
V_j=-\sum_k[G_{j-k}-G_{-k}]f_k,
\qquad AV=f,
\tag{25}
\]

and

\[
\boxed{
\|\Delta V\|_\infty\le G_1\|f\|_1,
\qquad |V_j|\le G_{|j|}\|f\|_1.
}
\tag{26}
\]

Indeed, \(D_n>0\) decreases for \(n\ge0\), \(D_{-n-1}=-D_n\), and \(\max_n|D_n|=D_0=G_1\). These same facts imply \(|G_{j-k}-G_{-k}|\le G_{|j|}\). The first constant in (26) is sharp, attained by a single-site force.

For a force supported in \([-R,R]\), put \(F_0=\sum_k f_k\) and \(F_1=\sum_k kf_k\). The explicit potential gives, for \(|j|\ge2R+2\),

\[
\begin{aligned}
V_j&=-\frac{F_0}{2\pi^2}\log|j|+C_f
+\frac{F_1}{2\pi^2j}
+O\!\left(\frac{\sum_k(1+k^2)|f_k|}{j^2}\right),\\
\Delta V_j
&=-\frac{F_0}{2\pi^2(j+1/2)}
-\frac{F_1}{2\pi^2(j+1/2)^2}
+O\!\left(\frac{\sum_k(1+k^2)|f_k|}{|j|^3}\right).
\end{aligned}
\tag{27}
\]

To obtain the second line, use
\(D_j=[2\pi^2(j+1/2)]^{-1}+O(|j|^{-3})\), which follows by expanding the integral formula for \(D_j\) from the optical-join note. Thus a nonzero localized total force produces a logarithmic displacement channel. Zero total force removes that channel and improves the strain tail to inverse square. This distinction is relevant when matching an inner corrector to a coarse displacement.

The logarithmic channel cannot be removed by selecting a different bounded solution. In fact, if \(V\) is bounded and \(AV=f\in\ell^1\), then necessarily \(\sum f=0\). To prove this without a recurrence theorem, set

\[
\eta_R(j)=\max\{1-G_j/G_R,0\}.
\tag{28}
\]

The potential is increasing in \(|j|\), so \(\eta_R\) has finite support and tends pointwise to one. Since \(AG=-\delta_0\), truncating the negative part of \(1-G/G_R\) can only decrease its \(A\)-value at an interior nonzero site. Hence \(A\eta_R\le0\) away from zero, while \((A\eta_R)_0\le G_R^{-1}\). Also \(\sum_jA\eta_R(j)=0\). Therefore \(\|A\eta_R\|_1\le2/G_R\to0\), and symmetry gives
\(\sum_j\eta_R(j)f_j=\sum_jV_j(A\eta_R)_j\to0\).
Dominated convergence proves the claim.

Finally, bounded force alone is insufficient even for compact, zero-sum data. Define

\[
f_k=\begin{cases}
1,&-R+1\le k\le0,\\
-1,&1\le k\le R,\\
0,&\text{otherwise}.
\end{cases}
\tag{29}
\]

It has maximum norm one and total sum zero. Its canonical linear solution (25) satisfies the exact identity

\[
\boxed{|\Delta V_0|=2G_R
=\frac1{\pi^2}\log R+O(1).}
\tag{30}
\]

Thus an unweighted maximum norm cannot replace the primitive norm uniformly over growing inner windows. The bounded primitive, the localized total-force channel, and the coarse logarithmic force component carry different information. The theorem above controls the first of these exactly on the uniform infinite model; their finite nonuniform matching remains open here.
