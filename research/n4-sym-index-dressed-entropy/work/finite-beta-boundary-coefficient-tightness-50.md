# Boundary source and four-charge tightness

Date: 2026-10-27. Batch 50. A lower bound for the full signed index at the original fifth-root source gives a lower bound for an exact four-phase squared-coefficient norm, with only a polynomial loss and an \(O(N^{-2})\) radial displacement. The physical charge cone gives the reproducing kernel explicitly.

The resulting norm is evaluated at radii approaching a boundary of the convergence chamber. Its gravitational pressure is exactly \(\pi\sqrt{15}/10\), and its maximizing charge set is the entire ray \(\{(a,3,3,0):a\ge4\}\). More importantly, scalar charges between \(N^2\) and \(N^4\) can be invisible to every fixed intensive window while remaining visible at this boundary pressure scale. An explicit integer, symmetric perturbation at charge \(N^3\) demonstrates this obstruction, even after preserving scalar principal parts and Schur jets.

These are a quantitative bridge and a limitation on inference, not a physical counterexample. A new source evaluation would decide a four-charge window only with additional information of the type specified below. No local saddle period is extended in this note.

## Exact cone evaluation inequality

Use the original signed coefficients and put

\[
 n=N^2,\qquad
 C=\{a:a_i\ge0,\ a_i+a_4\ge0,\ 1\le i\le3\},
 \qquad h(a)=2(a_1+a_2+a_3)+3a_4.
 \tag{1}
\]

The coefficients vanish outside \(C\cap\mathbb Z^4\), and the strict radius chamber is

\[
 K=\{b:b_i>0,\ b_4>0,\ b_1+b_2+b_3-b_4>0\}.
 \tag{2}
\]

These exact support and convergence statements, including a rank-uniform absolute-letter majorant, are recorded in [the coefficient envelope](envelope.md). Define the actual positive norm

\[
 Z_N(b)=\sum_{a\in C\cap\mathbb Z^4}|c_N(a)|^2e^{-2b\cdot a}
 =\int_{\mathbb T^4}|\mathcal I_N(e^{-b+i\theta})|^2
       \frac{d^4\theta}{(2\pi)^4},
 \qquad F_N(b)=\frac1{2n}\log Z_N(b).
 \tag{3}
\]

The scalar function \(Z_N\) is positive after the signed coefficients have already been formed; it is not an unsigned cohomology count.

The cone lattice has five semigroup generators of physical degrees \(2,2,2,3,3\), with the relation \(e_1+e_2+e_3=e_4+(1,1,1,-1)\). Its exact grading series is

\[
 \sum_{a\in C\cap\mathbb Z^4}t^{h(a)}
 =\frac{1-t^6}{(1-t^2)^3(1-t^3)^2}.
 \tag{4}
\]

One can verify (4) without a presentation theorem. If \(a_4\ge0\), use nonnegative powers of the three scalar generators and \(e_4\). If \(a_4<0\), use a strictly positive power of \((1,1,1,-1)\) and nonnegative powers of the three scalar generators. These two normal forms are unique and disjoint.

Write \(\mathbf h=(2,2,2,3)\). Whenever \(b-\epsilon\mathbf h\in K\), Cauchy–Schwarz applied to the exact series gives

\[
 \boxed{
 |\mathcal I_N(e^{-b+i\theta})|^2
 \le {\cal K}(\epsilon) Z_N(b-\epsilon\mathbf h),\qquad
 {\cal K}(\epsilon)=
 \frac{1-e^{-12\epsilon}}
 {(1-e^{-4\epsilon})^3(1-e^{-6\epsilon})^2}.
 }
 \tag{5}
\]

In particular,

\[
 {\cal K}(\epsilon)=\frac{1+O(\epsilon)}{192\epsilon^4}
 \quad(\epsilon\downarrow0).
 \tag{6}
\]

This inequality uses the four-charge support itself. It does not replace the original index by its one-variable specialization coefficients.

At the physical benchmark, let

\[
 \beta=\frac{\pi}{\sqrt{15}},\quad
 \delta_N=\frac{\beta}{n},\quad
 b_N=(\delta_N,\beta-\delta_N/2,\beta-\delta_N/2,\beta).
 \tag{7}
\]

The source phases are those of
\(x_1=\zeta e^{-\delta_N}\),
\(x_2=x_3=p\zeta^2e^{\delta_N/2}\),
\(y=p=e^{-\beta-\pi i/5}\), with \(\zeta=e^{2\pi i/5}\).
Choose \(\epsilon_N=\delta_N/4\). Then

\[
 \widetilde b_N=b_N-\epsilon_N\mathbf h
 =(\delta_N/2,\beta-\delta_N,\beta-\delta_N,
                  \beta-3\delta_N/4)\in K.
 \tag{8}
\]

The two angular decay rates at (8) are equal and positive. Equations (5)–(6) show that

\[
 \boxed{
 \frac1n\log|\mathcal I_N(e^{-b_N+i\theta_N})|
 \le F_N(\widetilde b_N)+O_\beta(\log N/N^2).
 }
 \tag{9}
\]

Thus one full signed source lower bound at the original regulator already produces a four-phase \(L^2\) lower bound at the same quadratic rate. No local nonvanishing neighborhood is needed for this implication. The shifted radii in (8) evaluate the same exact coefficient series; they do not change the observable or reinterpret a local saddle contribution as the full index.

For comparison, a phase set of measure \(e^{-o(n)}\) on which the full index has modulus at least \(e^{nP-o(n)}\) gives \(F_N\ge P-o(1)\) at the same radii directly. A full four-complex-variable neighborhood with logarithmic radii at least \(e^{-o(n)}\), a source value of that size, and a supremum-to-source ratio \(e^{o(n)}\), supplies such a phase set by Cauchy's derivative estimate. A one-complex-dimensional one-nome neighborhood alone is not that four-dimensional datum. Inequality (9) is a more economical lower-bound route, at the cost of the stated radial displacement.

## Exact gravitational boundary pressure

Both (7) and (8) tend to

\[
 b_0=(0,\beta,\beta,\beta),\qquad
 k(\alpha)=\alpha_2+\alpha_3+\alpha_4.
 \tag{10}
\]

Let \(S(\alpha)=\widehat s_{\rm dress}(\alpha)\), with its continuous zero extension to the boundary of \(C\). The complete relaxed optimization in [the projected dressed cap](projected-dressed-cap-30.md) proves

\[
 S(\alpha)\le {\cal S}(k(\alpha)),
 \quad
 k=s^3-s,\quad
 {\cal S}(k)=\frac\pi2(s-1)\sqrt{(s+1)(3s-1)},\quad s\ge1.
 \tag{11}
\]

This bound includes all unequal electric charges and spins. Direct differentiation gives the particularly simple identities

\[
 \frac{d{\cal S}}{dk}
 =\frac{\pi}{\sqrt{(s+1)(3s-1)}},
 \qquad
 \frac{d^2{\cal S}}{dk^2}
 =-\frac{\pi(3s+1)}
 {(3s^2-1)[(s+1)(3s-1)]^{3/2}}<0.
 \tag{12}
\]

At \(\beta=\pi/\sqrt{15}\), the unique maximizer of
\({\cal S}(k)-\beta k\) is \(s=2\), or \(k=6\). Its value is

\[
 P_*={\cal S}(6)-6\beta
 =\frac{\pi\sqrt{15}}2-\frac{6\pi}{\sqrt{15}}
 =\frac{\pi\sqrt{15}}{10}.
 \tag{13}
\]

Uniqueness in the relaxed cap identifies the core as
\((7/4,3/4,3/4,9/4,9/4)\), whose index charge is
\(\alpha_*=(4,3,3,0)\). Every nonnegative dressing generator except the first scalar has strictly positive \(b_0\)-cost. Therefore the full equality set is exact:

\[
 \boxed{
 \sup_{\alpha\in C}\{S(\alpha)-b_0\cdot\alpha\}=P_*,
 \qquad
 \operatorname*{argmax}_{\alpha\in C}
       \{S(\alpha)-b_0\cdot\alpha\}
 =\{(a,3,3,0):a\ge4\}.
 }
 \tag{14}
\]

The vacuum is not an additional maximizer, since \(P_*>0\). On every compact set disjoint from this ray there is a strict gap, by continuity. In particular the compact grading cutoff \(h(\alpha)\le R<20\) has a strict gap, since \(h(\alpha_*)=20\) and the grading increases along the ray.

The finite-beta value \(P_*\) is consequently compatible with the specified gravitational entropy. Even exact boundary canonical equality would not distinguish the different scalar-dressed points on the ray. The known ordinary-core and high-density dressed results do not create a contradiction with (14); their coefficient asymptotics concern fixed intensive charges.

## What the window proposition would force

For any radius sequence \(b_N'\in K\) tending to \(b_0\), put

\[
 Z_N^{\le R}(b_N')
 =\sum_{\substack{a\in C\cap\mathbb Z^4\\h(a)\le Rn}}
       |c_N(a)|^2e^{-2b_N'\cdot a}.
 \tag{15}
\]

Suppose first that the proposed upper local rate \(s_+\le S\) holds throughout the interior, together with the already established zero boundary-window rate. A finite cover of the compact section \(C\cap\{h\le R\}\), using the prescribed rank-then-window order, gives

\[
 \boxed{
 \limsup_{N\to\infty}\frac1{2n}
       \log Z_N^{\le R}(b_N')
 \le
 \max_{\substack{\alpha\in C\\h(\alpha)\le R}}
       \{S(\alpha)-b_0\cdot\alpha\}
 \le P_*.
 }
 \tag{16}
\]

Indeed each fixed window has only polynomially many coefficients; replacing its absolute sum by the square-root squared norm costs \(o(n)\). The weight varies by \(o(n)\) on a sufficiently small intensive window, uniformly on this compact section. The boundary input is used explicitly; exact data only on the facet itself would not replace it.

Conversely, the proposed lower local rate at the single point \(\alpha_*\) gives

\[
 \boxed{\liminf_{N\to\infty}F_N(b_N')\ge P_*.}
 \tag{17}
\]

This follows by retaining a small fixed window about \(\alpha_*\) in the positive norm and then shrinking that window. No tail assumption is needed for (17). Thus a strict upper bound below \(P_*\) for the complete four-phase norm at these radii would contradict the proposition at the onset. An upper bound for one signed source value would not.

A source lower bound above \(P_*\) is different. Equations (9) and (16) show that it can force a contradiction only after a cutoff captures its quadratic pressure. A sufficient condition, weaker than ordinary probability tightness, is

\[
 \boxed{
 \forall\eta>0\ \exists R<\infty:\quad
 \liminf_{N\to\infty}\frac1{2n}
 \log\frac{Z_N^{\le R}(b_N')}{Z_N(b_N')}
 \ge-\eta.
 }
 \tag{18}
\]

The cutoff is fixed before taking \(N\to\infty\). Under (18), the complete window proposition forces \(F_N(b_N')\to P_*\) by (16)–(17). In particular an actual full-source lower rate \(P_*+\eta_0\), transferred by (9), would refute the proposition if (18) were established at the shifted radii.

Without (18), a high norm has an exact alternative interpretation. If
\(\liminf F_N(b_N')\ge P_*+\eta_0\) while the upper window assertion holds, then for every fixed \(R\),

\[
 \limsup_{N\to\infty}\frac1{2n}
 \log\frac{Z_N^{\le R}(b_N')}{Z_N(b_N')}
 \le-\eta_0.
 \tag{19}
\]

The proposed finite-charge formula would then force exponential escape from every bounded intensive grading section. This is compatible with the order of limits in the original question.

The scalar issue can be separated from transverse tightness. On \(C\),

\[
 0\le\alpha_2,\alpha_3\le k,\qquad
 |\alpha_4|\le k,\qquad
 2\alpha_1+k\le h(\alpha)\le2\alpha_1+3k.
 \tag{20}
\]

If a complete norm upper bound \(F_N(b_N'-u(0,1,1,1))\le U_u+o(1)\) is available for one fixed \(u>0\), Chernoff's inequality suppresses the region \(k(a)>Rn\) by the exponent \(U_u-uR\). This controls the three transverse coordinates. There is no corresponding fixed negative first-radius tilt inside the chamber, because \(b_{N,1}'\to0\). After transverse control, the remaining required projection is concretely \(a_1\le R N^2\), before the rank limit.

## Scalar escape invisible to every fixed window

Here is a quantitative obstruction to inferring that projection from the currently elementary structural data. It concerns surrogate series, not alternative solutions of the physical matrix integral.

Let \(\mathcal I_N\) be the original series, let \(P>0\) be arbitrary, and set

\[
 A_N=(N^3,3n,3n,0),\qquad
 Q_N^{(0)}(X)=\sum_{g\in G/G_{A_N}}X^{gA_N},
 \qquad G=S_3\times S_2.
 \tag{21}
\]

For large \(N\) this is the sum of three distinct monomials. The spin interchange fixes \(A_N\); the scalar permutations place the \(N^3\) charge in each scalar coordinate. Every monomial lies strictly inside the physical cone.

If exact Schur restrictions and growing jets are to be retained, use

\[
 R_{\rm Schur}=\prod_{i=1}^3(x_i-p)(x_i-q),
 \qquad
 Q_N=R_{\rm Schur}^{\,2m_N}Q_N^{(0)},
 \qquad m_N=o(n),
 \tag{22}
\]

where \(2m_N\) exceeds the requested jet order. Taking \(m_N\to\infty\) retains every fixed jet eventually. The polynomial belongs to the physical semigroup algebra
\(\mathbb Z[x_1,x_2,x_3,p,q]/(pq-x_1x_2x_3)\). It is invariant under \(G\), has integer coefficients, and is nonnegative on the entire positive real chamber. The additional support displacement is \(o(n)\), and its coefficient norm is \(e^{o(n)}\). Unlike the earlier specialization construction, (22) deliberately contains no factor \(p-q\), since the source being tested lies on \(p=q\).

At the physical source of (7), the monomial with first coordinate \(N^3\) has modulus

\[
 \exp[-6\beta n-\beta N+3\beta].
 \tag{23}
\]

The other two monomials are smaller by \(e^{-\beta N^3+O(n)}\). Moreover \(R_{\rm Schur}\) tends to a nonzero constant there, since neither \(x_1\) nor \(x_2=x_3=p\zeta^2\) equals \(p=q\). Consequently

\[
 \frac1n\log|Q_N(e^{-b_N+i\theta_N})|
 =-6\beta+o(1).
 \tag{24}
\]

Choose the positive integer
\(M_N=\lceil e^{(P+6\beta)n}\rceil\), and define

\[
 \widetilde{\mathcal I}_N=\mathcal I_N+t_NM_NQ_N,
 \qquad t_N\in\{1,2,3\}.
 \tag{25}
\]

The multiplier \(t_N\) can be chosen so that both the signed source value and one weighted coefficient in the first orbit cluster have lower rate at least \(P\). For the source value, at most one of the three choices can have modulus less than \(|M_NQ_N(z_N)|/3\), because consecutive choices differ by the fixed nonzero number \(M_NQ_N(z_N)\). For the coefficient, select any nonzero integer coefficient of the first cluster of \(Q_N\). Its weighted magnitude after multiplication by \(M_N\) has lower rate at least \(P\), by its support and (23); at most one of the three choices can cancel it to below one third of that magnitude. One choice therefore satisfies both requirements.

This gives, through all sufficiently large ranks,

\[
 \liminf_N\frac1n\log
       |\widetilde{\mathcal I}_N(e^{-b_N+i\theta_N})|\ge P,
 \qquad
 \liminf_N\widetilde F_N(b_N)\ge P.
 \tag{26}
\]

No arbitrary exact signed pressure is asserted when the background is unbounded or larger. If its source upper rate is finite and strictly smaller than \(P\), the added source has rate exactly \(P\) and dominates it. The unconditional content of (26) is the arbitrarily prescribed lower rate.

At the same time all of the following properties are retained.

* Every fixed intensive coefficient window is eventually **exactly unchanged**. On each orbit cluster one scalar coordinate divided by \(n\) tends to infinity, and the \(o(n)\) displacement in (22) cannot change this.
* The vacuum, stable finite-charge data, and every \(o(N^2)\)-thick facet slab are eventually unchanged. The added monomials have all six facet coordinates at least a fixed positive multiple of \(n\).
* On every compact subset of the strict chamber, uniformly over all source phases, the added function and every fixed derivative are \(e^{-\Omega(N^3)}\). The same is true of its weighted coefficient norm. Thus all finite-\(p\) coefficient-norm pressures and complete-torus norm or maximum pressures there are unchanged. Their vacuum lower bound is one. In particular every retained ordinary-core or high-density fixed-charge result remains unchanged.
* Every fixed-transverse scalar coefficient receives only a polynomial in \(x_1\). Its principal part at every scalar root of unity is therefore exactly unchanged. Multiplication by the scalar denominator gives degree \(O(N^3)\) at transverse labels \(O(n)\), preserving that existing degree scale. No claim about a sharper degree constant is made.
* With (22), all six Schur restrictions and the specified jets are unchanged exactly. Positivity of the original index on the positive real chamber is preserved, since the added polynomial is nonnegative there.

The strict-radius growth assertion is explicit: on a compact set in \(K\), let \(\kappa>0\) be a lower bound for the three scalar costs. The added weighted coefficient norm is at most
\(\exp[-\kappa N^3+O_P(n)+o(n)]\). Hence it preserves the existing leading rank-uniform growth ceilings on every such compact set. It is not asserted to preserve an exact finite-\(N\) majorant without any multiplicative slack.

The full window proposition could therefore be true for the original coefficients and remain true for all these surrogate families, while their boundary source and norm lower pressures are arbitrarily large. This proves an inference obstruction, not a counterexample to the proposition. The perturbations are not claimed to obey the defining SU(\(N\)) integral.

The scale responsible for this phenomenon is concrete:

\[
 \boxed{
 N^2\ll a_1\ll N^4
 \quad\Longrightarrow\quad
 \frac{a_1}{N^2}\to\infty,\qquad
 \frac{\delta_Na_1}{N^2}\to0.
 }
 \tag{27}
\]

Fixed intensive windows do not see this range, while the original regulator imposes no quadratic exponential penalty on it.

## Scalar normalization does not supply the cutoff

Let

\[
 E_N(x_1)=\prod_{j=2}^N(1-x_1^j),\qquad
 \deg E_N=\frac{N(N+1)}2-1.
 \tag{28}
\]

On \(|x_1|=e^{-\delta_N}\), uniformly in its phase,

\[
 (\delta_N/2)^{N-1}N!
 \le |E_N(x_1)|\le2^{N-1}
 \quad\text{for sufficiently large }N.
 \tag{29}
\]

Indeed \(1-e^{-\delta_Nj}\ge\delta_Nj/2\) for \(j\le N\), and
\(|1-x_1^j|\ge1-|x_1|^j\). Thus the logarithms of both the factor and its inverse are \(O(N\log N)=o(n)\). Scalar normalization preserves the boundary point and complete-torus \(L^2\) pressure up to \(o(1)\), whenever those quantities are considered.

It does not force their coefficient mass into \(a_1=O(n)\). The finite shifts in (28) are only \(O(n)\), so the perturbation at \(a_1=N^3+o(n)\) remains outside every bounded intensive section after multiplication by \(E_N\), or by all three scalar denominators.

The [cumulative normalization theorem](cumulative-coefficient-normalization-39.md) proves a useful but different fact. On a fixed scalar prefix \(0\le a_1\le Rn\), with the transverse labels retained, multiplication by \(E_N\) costs at most \(2^{N-1}\), and inversion costs at most the partition bound \(\exp[\pi\sqrt{2Rn/3}]\). Therefore the original and normalized prefix norms have the same quadratic rate. This comparison presupposes the prefix; it does not show that some fixed prefix captures a boundary norm. An \(O(N^3)\) bound for the scalar polynomial quotient also permits the explicit escape above.

## Concrete source target

The current finite-beta and one-nome work can use (9) as an exact route from a full signed source lower bound to the original four-charge norm. The remaining analytic target must then retain a cutoff before the rank limit:

\[
 \sum_{\substack{a_1\le R N^2\\
                  a_2+a_3+a_4\le R N^2}}
 |c_N(a)|^2e^{-2b_N'\cdot a}.
 \tag{30}
\]

Controlling (30) at the same pressure as the complete norm is sufficient for (18), after adjusting \(R\) using (20). It is also unchanged at quadratic rate by the scalar-prefix normalization just described. A phase-space formulation is the \(L^2\) norm of the finite Fourier projection onto these **original coefficient labels**. A specialization coefficient, a local critical period, or the full unprojected boundary norm is a different object.

If the captured pressure exceeded \(P_*\), equation (16) would yield an interior counterexample after using the established boundary-window theorem. If it equaled \(P_*\) and the local upper bound \(s_+\le S\) were also known, geometry would restrict any maximizing compact accumulation to the ray in (14), but would not select one prescribed scalar-dressed point or provide its all-rank lower window rate. Resolving that latter question still requires a scalar-window projection or a relative transport estimate, of the kind isolated in [the signed scalar transport theorem](scalar-transport.md).

The strategic conclusion is precise: a complete finite-beta source evaluation is valuable, but at the original \(N^{-2}\) regulator it does not by itself decide the original four-charge proposition. The cone inequality makes the lower-bound transfer inexpensive; the missing ingredient is the quadratic-scale coefficient localization which excludes the explicit superextensive scalar escape.
