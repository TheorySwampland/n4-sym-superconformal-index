# Formal Cardy maximum and torus phase exclusion

The scalar Cardy action has a unique global maximum in its whole central phase cell at sufficiently small symmetric radii. This maximum persists under all four independent radius variations and agrees locally with the geometric canonical pressure. The existing positive Haar bound already excludes every phase outside two fixed small neighborhoods of the dominant Cardy choices. What remains is a cancellation-sensitive upper bound inside those neighborhoods. Analyticity and angular exchange symmetry alone do not provide that bound.

The scalar action is the branch defined in [cardy-phase-localization.md](cardy-phase-localization.md). Statements below concerning this rational function are proved statements about that function; they are not substitutions for an estimate of the exact index.

Subsequent completion: the sharp signed bound inside both phase neighborhoods is now proved in [squashed-closure.md](squashed-closure.md). The fixed-domain coverage and exact local coefficient theorem are in [canonical-neighborhood.md](canonical-neighborhood.md). The counterexamples to weaker analytic implications below remain relevant; the new proof uses a rank-independent normalized bound for the full index.

## Central cell

At the symmetric radii write
\[
\Delta_i=x_i+\frac{2ib}{3},\qquad
\sigma=a+ib,\qquad \tau=c+ib,\qquad b>0,
\]
\[
0\le x_i\le1,\qquad \sum_i x_i-a-c=1,
\qquad
\mathcal F=-\frac{\pi i\Delta_1\Delta_2\Delta_3}{\sigma\tau}.
\tag{1}
\]
There is no restriction on the real angular lifts \(a,c\). In particular, the optimization includes arbitrary angular splitting and scalar imbalance within this cell. Put
\[
A=\frac ab,\qquad C=\frac cb,\qquad
\Phi_b=\frac{b^2}{\pi}\operatorname{Re}\mathcal F.
\tag{2}
\]

For all sufficiently small fixed \(b\), the unique global maximum of \(\operatorname{Re}\mathcal F\) in (1) is
\[
x_1=x_2=x_3=\frac{1+2a_*}{3},\qquad a=c=a_*(b),
\tag{3}
\]
where
\[
a_*=-\frac\xi2,\qquad
b=\frac{\sqrt3\,\xi}{2}\sqrt{\frac{1-\xi}{1+3\xi}},
\qquad 0<\xi<\frac1{\sqrt3}.
\tag{4}
\]
Its value is
\[
P_*(b)=\frac{\pi b}{27}
\left(8-\frac9\xi+\frac1{\xi^3}\right).
\tag{5}
\]
The conjugate cell, with \(x_i\in[-1,0]\) and real balancing constant \(-1\), has the same maximum. The transformation is \((\Delta,\sigma,\tau)\mapsto(-\overline\Delta,-\overline\sigma,-\overline\tau)\), under which \(\mathcal F\mapsto\overline{\mathcal F}\).

### Compact reduction

Directly from (1),
\[
|\Phi_b|\le
\frac{(1+4b^2/9)^{3/2}}
{\sqrt{1+A^2}\sqrt{1+C^2}}.
\tag{6}
\]
The trial point approaching \(x_i=1/3\), \(A=C=-1/\sqrt3\) has a strictly positive limiting value. Hence every maximizing sequence has \(A,C\) in a common bounded set as \(b\downarrow0\). This also proves attainment at every sufficiently small \(b\): escape to infinity has value tending to zero.

On this bounded set, the constraint becomes \(\sum_i x_i=1+b(A+C)\), and
\[
\Phi_b\longrightarrow
\Phi_0=x_1x_2x_3 K(A,C),
\qquad
K(A,C)=-\frac{A+C}{(1+A^2)(1+C^2)},
\tag{7}
\]
uniformly, with \(\sum_i x_i=1\) in the limiting domain. The scalar product is at most \(1/27\), uniquely at the equal triple. The angular maximum is
\[
K(A,C)\le\frac{3\sqrt3}{8},
\tag{8}
\]
uniquely at \(A=C=-1/\sqrt3\). For an elementary proof, write \(t=(A+C)/2\), \(d=(A-C)/2\). The denominator is
\[
(1+t^2)^2+2(1-t^2)d^2+d^4.
\]
For \(-1\le t\le0\), this is minimized at \(d=0\), and \(2|t|/(1+t^2)^2\) is maximized at \(|t|=1/\sqrt3\). For \(t<-1\), minimizing in \(d\) gives the upper bound \(1/(2|t|)<1/2\), which is strictly below (8). Nonnegative \(t\) gives a nonpositive value.

Consequently
\[
\max\Phi_0=\frac{\sqrt3}{72}
\tag{9}
\]
has a unique maximizer. Every global maximizer for \(b\downarrow0\) converges to it.

### Uniqueness at finite temperature

Use the four local coordinates \((x_1,x_2,A,C)\), eliminating
\(x_3=1+b(A+C)-x_1-x_2\). On a fixed small convex neighborhood of the limiting maximizer, \(\Phi_b\to\Phi_0\) in \(C^2\). The two nonzero Hessian blocks at \(b=0\) are positive multiples of
\[
\begin{pmatrix}-2/3&-1/3\\-1/3&-2/3\end{pmatrix},
\qquad
\begin{pmatrix}-9\sqrt3/16&-9\sqrt3/32\\
-9\sqrt3/32&-9\sqrt3/16\end{pmatrix},
\tag{10}
\]
respectively; the mixed block vanishes. Both blocks are negative definite. Thus \(\Phi_b\) is strictly concave on that neighborhood for small \(b\).

The symmetric stationary point (3)–(4), already derived in [cardy-phase-localization.md](cardy-phase-localization.md), lies in this neighborhood. Electric permutation symmetry and angular exchange make it stationary in all four directions. Every global maximum lies there by the preceding compactness argument. Strict concavity therefore proves both its global optimality and uniqueness.

This proof also gives a quantitative local gap: for a fixed sufficiently small neighborhood and constants independent of small \(b\),
\[
P_*-\operatorname{Re}\mathcal F
\ge\frac{c_1}{b^2}
\left[
\sum_{i=1}^2|x_i-x_*|^2
+\frac{|a-a_*|^2+|c-a_*|^2}{b^2}
\right].
\tag{11}
\]
Outside any fixed neighborhood of the limiting maximizer in these scaled coordinates, compactness gives a gap \(c_2/b^2\). Equation (11) explains why an independently proved correction of size \(O(|(a-c)/b|^2)\) could be absorbed at sufficiently small \(b\). It does not prove that the exact-index correction has this size.

## Four-radius continuation

Write the four logarithmic radii as
\[
\boldsymbol\beta=(\beta_1,\beta_2,\beta_3,\beta_4)\in K,
\]
\[
\operatorname{Im}\Delta_i=\frac{\beta_i}{2\pi},\qquad
\operatorname{Im}\sigma=\frac{\beta_4}{2\pi},\qquad
\operatorname{Im}\tau=\frac{\beta_1+\beta_2+\beta_3-\beta_4}{2\pi}.
\tag{12}
\]
Fix one sufficiently small symmetric radius
\(\boldsymbol\beta_0=(2\beta/3,2\beta/3,2\beta/3,\beta)\), where \(\beta=2\pi b\). There is a genuine open neighborhood \(V\subset K\) of \(\boldsymbol\beta_0\) on which the following hold:

* The full central-cell maximum of \(\operatorname{Re}\mathcal F\) is unique, interior, and real analytic in \(\boldsymbol\beta\).
* Its projected scalar gradient \(\alpha(\boldsymbol\beta)\) is real, and the map \(\boldsymbol\beta\mapsto\alpha\) is locally invertible.
* Its pressure \(P(\boldsymbol\beta)\) equals the geometric canonical pressure \(\mathcal G_{\mathrm{geom}}(\boldsymbol\beta)\), with a unique undressed geometric maximizing core.

The neighborhood is at a fixed positive temperature; no uniform size as \(\beta\downarrow0\) is claimed.

### Persistence and derivative

The real central-cell domain remains \(x_i\in[0,1]\), \(\sum x_i-a-c=1\). The action tends to zero as \(|a|+|c|\to\infty\), uniformly for radii near \(\boldsymbol\beta_0\). Its positive unique maximum therefore remains in a fixed compact set. The strict gap off a neighborhood of (3), followed by the implicit function theorem and negative phase Hessian, proves the first assertion.

Use \(z=(\Delta_1,\Delta_2,\Delta_3,\sigma)\), with \(\tau=\sum\Delta_i-\sigma-1\), and put
\[
\alpha=\frac1{2\pi i}\partial_z\mathcal F.
\tag{13}
\]
Phase stationarity means \(\operatorname{Re}\partial_z\mathcal F=0\), so \(\alpha\) is real. If
\[
\partial_z^2\mathcal F=A+iB,
\qquad A,B\text{ real symmetric},\qquad A<0,
\]
the differentiated stationarity equation, with \(t=\boldsymbol\beta/(2\pi)\), is
\[
A\,d(\operatorname{Re}z)-B\,dt=0.
\]
It follows that
\[
\boxed{
\frac{d\alpha}{d\boldsymbol\beta}
=\frac1{4\pi^2}(A+BA^{-1}B)<0,
\qquad
\nabla_{\boldsymbol\beta}P=-\alpha.
}
\tag{14}
\]
The matrix is negative definite because both \(A\) and \(A^{-1}\) are negative definite. Thus the gradient map is locally invertible, and \(P\) is strictly convex on a smaller neighborhood.

### Physical charge and sheet

Set
\[
T=\frac{\Delta_1\Delta_2\Delta_3}{2\sigma\tau},\qquad
R_i=-\frac T{\Delta_i},\qquad
J_1=\frac T\sigma,\qquad J_2=\frac T\tau.
\tag{15}
\]
Then \(\mathcal F=-2\pi iT\), and the real quotient gradient is
\[
\alpha_i=R_i+J_2,\qquad \alpha_4=J_1-J_2.
\]
Consequently \(\operatorname{Im}J_1=\operatorname{Im}J_2=\kappa\) and \(\operatorname{Im}R_i=-\kappa\). Put
\[
\Lambda=i\kappa,\qquad
q_i=R_i+\Lambda,\qquad j_a=J_a-\Lambda.
\tag{16}
\]
These physical charges are real and have projection \(\alpha\). Their exact algebraic identity is
\[
\prod_i(q_i-\Lambda)
+\frac12(j_1+\Lambda)(j_2+\Lambda)=0.
\]
In the notation of the specified black-hole sheet, this is
\[
P_{\mathrm{BH}}-A_{\mathrm{BH}}\Lambda
+\left(Q+\frac12\right)\Lambda^2-\Lambda^3=0.
\tag{17}
\]
The real and imaginary parts, for \(\kappa\ne0\), give
\[
A_{\mathrm{BH}}=\kappa^2,
\qquad P_{\mathrm{BH}}=\left(Q+\frac12\right)A_{\mathrm{BH}}.
\tag{18}
\]
At the symmetric point all five charges and \(\kappa\) are positive, by the explicit formulas in [cardy-phase-localization.md](cardy-phase-localization.md). These strict inequalities persist nearby, so the charges lie on the full regular sheet prescribed by the question.

Homogeneity of \(\mathcal F\), together with \(\sum\Delta_i-\sigma-\tau=1\), gives
\[
\mathcal F-2\pi i\left(\sum_i\Delta_iq_i+\sigma j_1+\tau j_2\right)
=-2\pi i\Lambda=2\pi\kappa=S_{\mathrm{BH}}.
\tag{19}
\]
The four-coordinate complex Legendre value differs by \(-2\pi i j_2\), a pure phase. Its real part is therefore
\[
\boxed{P(\boldsymbol\beta)+\boldsymbol\beta\cdot\alpha
=S_{\mathrm{BH}}(q,j).}
\tag{20}
\]

### Identification with the geometric maximum

For every \(\boldsymbol\beta\in K\), each nonzero nonnegative physical dressing has strictly positive canonical cost. Hence
\[
\mathcal G_{\mathrm{geom}}(\boldsymbol\beta)
=\sup_{b\in\overline B}
\left[S_{\mathrm{BH}}(b)-\boldsymbol\beta\cdot\pi(b)\right].
\tag{21}
\]
The grading estimate in [entropy-bound.md](entropy-bound.md) gives \(S_{\mathrm{BH}}=O(h^{2/3})\), whereas \(\boldsymbol\beta\cdot\pi(b)\ge c h\) uniformly on compact subsets of \(K\). The component bounds in [geometry.md](geometry.md) then confine the maximizing cores to a common compact set. The unique global geometric maximizer at \(\boldsymbol\beta_0\) is the symmetric core from (4), so every maximizing core at nearby radii approaches that core.

The sheet is a smooth four-dimensional hypersurface there. For its defining polynomial \(H=P_{\mathrm{BH}}-(Q+1/2)A_{\mathrm{BH}}\),
\[
\partial_{j_1}H=\frac{j_2+Q+1/2}{2}>0.
\]
The formal branch \(b(\boldsymbol\beta)\) has rank four because its projection is the locally invertible map (14). It therefore covers a neighborhood of the symmetric core in this sheet. Differentiating (20) and using \(dP=-\alpha\cdot d\boldsymbol\beta\) gives
\[
dS_{\mathrm{BH}}=\boldsymbol\beta\cdot d\alpha.
\tag{22}
\]
For a fixed nearby radius \(\boldsymbol\beta\), write any nearby core as \(b(\boldsymbol\beta')\). The derivative of its canonical objective is
\[
\left(D_{\boldsymbol\beta'}\alpha\right)^T
(\boldsymbol\beta'-\boldsymbol\beta).
\tag{23}
\]
Invertibility forces every local stationary core to have \(\boldsymbol\beta'=\boldsymbol\beta\). Its Hessian there is \(D_{\boldsymbol\beta}\alpha<0\), so it is a strict local maximum. Every global geometric maximizing core has already been confined to this neighborhood. It follows that
\[
\boxed{
\mathcal G_{\mathrm{geom}}(\boldsymbol\beta)=P(\boldsymbol\beta),
\qquad
\nabla\mathcal G_{\mathrm{geom}}=-\alpha(\boldsymbol\beta)
}
\tag{24}
\]
throughout a genuine four-radius neighborhood. Thus the formal target for the eight tilted upper estimates in [local-wkb-window.md](local-wkb-window.md) is fixed without assuming the index conjecture.

## Exact-index exclusion outside two phase neighborhoods

This step concerns the exact index, through the already proved positive Haar upper bound. Let \(\beta=2\pi b\), and use the symmetric radii from (12). Write \(\theta_p,\theta_q\in(-\pi,\pi]\) for principal angular phases. For a fixed sufficiently small \(\epsilon>0\), let \(V_-(\beta,\epsilon)\) consist of phases satisfying
\[
\left|\frac{\theta_p}{\beta}+\frac1{\sqrt3}\right|<\epsilon,
\qquad
\left|\frac{\theta_q}{\beta}+\frac1{\sqrt3}\right|<\epsilon,
\qquad
d_{\mathbb T}(\theta_{x_i},2\pi/3)<\epsilon
\tag{25}
\]
for all three scalars. Let \(V_+\) be its conjugate. On the closed complement \(E_{\beta,\epsilon}\), the canonical energy from [canonical-bound.md](canonical-bound.md) satisfies
\[
\sup_{\theta\in E_{\beta,\epsilon},\rho}
\mathcal E_{\beta,\theta}(\rho)
\le\frac{C_0-\eta_\epsilon}{\beta^2},
\qquad C_0=\frac{\pi^3}{6\sqrt3},
\tag{26}
\]
for some \(\eta_\epsilon>0\) and all sufficiently small \(\beta\).

To prove this, suppose a sequence outside those neighborhoods approached the leading value \(C_0\). The uniform Fourier tail and complete phase classification in [cardy-bound.md](cardy-bound.md) reduce every nonzero subsequential leading value to
\[
\frac1{k^3}
\left[-\frac{2(u+v)}{(1+u^2)(1+v^2)}\right]
\mathcal F(\delta,\widetilde\rho).
\tag{27}
\]
Equality with \(C_0\) forces joint angular root order \(k=1\), \(u=v=\pm1/\sqrt3\), and a sharp scalar value with the matching sign. The proof in [cardy-phase.md](cardy-phase.md) shows that the opposite scalar chamber has a strict gap, while equality in the favorable chamber requires \(3\delta_1\delta_2\delta_3=1/9\). Thus the scalar phases must all be \(1/3\), or all \(2/3\) after conjugation. These necessary equality conditions put the sequence eventually inside (25), a contradiction. Compactness and the uniform tail make the resulting gap uniform, proving (26).

The exact-integral upper proof in [canonical-bound.md](canonical-bound.md) applies unchanged when the phase maximum is restricted to any closed set. Consequently
\[
\limsup_{N\to\infty}\frac1{N^2}
\log\sup_{\theta\in E_{\beta,\epsilon}}|\mathcal I_N|
\le\frac{C_0-\eta_\epsilon}{\beta^2}
<P_*(\beta)
\tag{28}
\]
for sufficiently small fixed \(\beta\), since
\(P_*=C_0/\beta^2-\pi^2/(3\beta)+O(1)\).

At such a fixed radius, the strict gap persists under a small independent variation of all four radii, keeping the phase neighborhoods fixed. Indeed the restricted canonical upper function is the decreasing infimum of continuous finite Fourier maxima on a compact phase-measure space, and is therefore upper semicontinuous. The formal pressure (24) is continuous. Thus the still missing sharp torus estimate is confined to two fixed phase neighborhoods even for the eight small tilts required by coefficient localization.

The rational-action theorem (3) bounds the formal action everywhere inside these neighborhoods, but does not bound the signed integral there. This distinction remains essential: the positive Haar pressure can exceed \(P_*\) by a fixed positive amount, as quantified in [cardy-torus.md](cardy-torus.md).

## Analyticity does not give a quadratic correction

Let \(n=N^2\), and suppose a normalized index correction \(g_N(s)\) is holomorphic and even in an angular-splitting coordinate \(s\), has \(g_N(0)=e^{o(n)}\), and obeys a uniform bound \(|g_N(s)|\le e^{Cn+o(n)}\) on a fixed disk. These assumptions do not imply
\[
\limsup_N\frac1n\log|g_N(s)|\le C'|s|^2.
\tag{29}
\]
The entire even family
\[
g_N(s)=1+e^{Cn}s^2
\tag{30}
\]
has \(g_N(0)=1\), but its limiting pressure is \(C\) at every fixed \(s\ne0\). Its zeros are \(\pm i e^{-Cn/2}\). Even continuity of the limiting pressure at zero would not be enough: \(g_N(s)=\cosh(ns)\) has pressure \(|\operatorname{Re}s|\) away from its exceptional zero subsequences, and on the real axis this is exactly linear.

A stronger example retains uniform subexponential control on an entire real interval:
\[
g_N(s)=\frac{2+\cos(ns)}3.
\tag{31}
\]
For real \(s\), \(1/3\le g_N(s)\le1\), but for every fixed \(\operatorname{Im}s\ne0\),
\[
\lim_N\frac1n\log|g_N(s)|=|\operatorname{Im}s|.
\]
Thus even a uniform real-splitting theorem, combined with holomorphy and exchange symmetry, need not continue with a quadratic defect into complex splitting. The nearby zeros occur at distance \(O(1/n)\) from the real axis. These are counterexamples to the proposed analytic implication, not counterexamples to the index conjecture.

### A sufficient zero-free hypothesis

There is a useful precise replacement. Suppose each \(g_N\) is zero-free and even on \(|s|<R\), with
\[
\sup_{|s|<R}\frac1n\log|g_N(s)|\le C+o(1),
\qquad \frac1n\log|g_N(0)|=o(1),
\tag{32}
\]
uniformly in any additional parameters. A holomorphic logarithm exists on the disk, and
\[
k_N(s)=\frac{\log g_N(s)-\log g_N(0)}n
\]
is even, vanishes at zero, and has real part at most \(C+o(1)\). The coefficient bound for a holomorphic function with bounded real part gives
\(|[s^m]k_N|\le2(C+o(1))R^{-m}\). Summing only the even coefficients yields, for each \(r<R\),
\[
\boxed{
\frac1n\log|g_N(s)|
\le \frac{2C|s|^2}{R^2-|s|^2}+o(1),
\qquad |s|\le r.
}
\tag{33}
\]
For completeness, the coefficient bound follows by applying the positive-real-part Fourier coefficient estimate to \(C+o(1)-k_N\) on circles of radius \(r'<R\), and then sending \(r'\uparrow R\). It uses no lower modulus bound beyond the existence of the logarithm and the normalization at zero.

To absorb (33) into (11), its coefficient must be smaller than the classical negative curvature in the chosen normalized splitting coordinate. A zero-free disk with uncontrolled radius or an uncontrolled \(C\) is insufficient. Neither the fixed-radius zero-free condition nor the needed quantitative constants follow from analyticity of the exact index alone.

## Finite truncation retaining phases

Two finite reductions make different demands on the remaining signed estimate. Neither evaluates it.

### Adams-mode cutoff

Let \(\mathcal I_N^{[M]}\) be the exact Haar integral with the letter sum truncated at mode \(M\), and set
\[
\delta_M(\boldsymbol\beta)
=\sum_{m>M}\frac{\sup_\theta|f_m(\boldsymbol\beta,\theta)|}{m}.
\]
At the symmetric radii,
\[
\delta_M\le C_\beta
\frac{e^{-\kappa_\beta M}}{M+1},
\qquad \kappa_\beta=\frac{2\beta}{3}.
\tag{34}
\]
This follows directly from the exact rational letter expression: its numerator decays at least as \(e^{-2\beta m/3}\), and its denominator is uniformly bounded away from zero at fixed \(\beta\).

Write \(Z_{N,\mathrm{abs}}^{[M]}\) for the positive Haar integral obtained by taking the modulus of the truncated integrand. Since \(|\chi_{\mathrm{adj}}(U^m)|\le n-1\), the exact error obeys
\[
|\mathcal I_N-\mathcal I_N^{[M]}|
\le \left(e^{(n-1)\delta_M}-1\right)
Z_{N,\mathrm{abs}}^{[M]}.
\tag{35}
\]
If \(M=M_N\to\infty\), the latter positive integral has the same available pressure bound \(\mathcal C(\boldsymbol\beta)\) as the untruncated positive model, because their integrands differ by at most \(e^{(n-1)\delta_M}\). For \(M_N/n\to\lambda>0\), equations (34)–(35) imply
\[
\limsup_N\frac1n\log|\mathcal I_N-\mathcal I_N^{[M_N]}|
\le \mathcal C(\boldsymbol\beta)-\kappa_\beta\lambda.
\tag{36}
\]
Thus this particular estimate makes the truncation error smaller than \(e^{nP_*}\) by choosing
\(\lambda>(\mathcal C-P_*)/\kappa_\beta\), with a strict margin. A larger known upper bound on \(\mathcal C\) can be used for a concrete sufficient cutoff. When \(M_N=o(n)\), this estimate contributes no fixed negative pressure correction to the positive Haar bound. The positive Haar gap therefore cannot be overcome by a fixed or logarithmic mode cutoff through (35) alone. This is a limitation of the bound, not a lower bound on the actual signed truncation error.

### Physical-grade cutoff and torus sampling

The coefficient majorant in [envelope.md](envelope.md) gives a different finite reduction that preserves the signed values. Fix \(\boldsymbol\beta\in K\), \(\Gamma=(2,2,2,3)\), and choose \(\delta>0\) such that \(\boldsymbol\beta'=\boldsymbol\beta-\delta\Gamma\in K\). Define
\[
Q_N(z)=\sum_{h(a)\le Kn}c_N(a)z^a,
\qquad h(a)=\Gamma\cdot a.
\]
On the full radius torus,
\[
\sup_\theta|\mathcal I_N-Q_N|
\le\exp\left(n[H(\boldsymbol\beta')-\delta K]\right).
\tag{37}
\]
For any prescribed \(D>0\), a fixed \(K\) therefore makes this error at most \(e^{-Dn}\).

The exact support cone implies, whenever \(h(a)\le Kn\),
\[
0\le a_i\le\frac{Kn}{2}\quad(i=1,2,3),
\qquad |a_4|\le\frac{Kn}{3}.
\tag{38}
\]
For example, when \(a_4=-t<0\), write \(a_i=t+b_i\), \(b_i\ge0\), so \(h=3t+2\sum b_i\); this proves both bounds. There are consequently \(L_N=O(n^4)\) possible frequencies.

Take a uniform grid with \(Q>Kn\) points in each of the four phases. No difference of two supported frequencies is a nonzero multiple of \(Q\) in every coordinate. Discrete Parseval is therefore exact. Applying Cauchy–Schwarz to the Fourier coefficients gives
\[
\sup_\theta|Q_N(e^{-\boldsymbol\beta+i\theta})|
\le\sqrt{L_N}\,
\max_{\theta\text{ on grid}}|Q_N(e^{-\boldsymbol\beta+i\theta})|.
\]
Combining this with (37),
\[
\boxed{
\sup_\theta|\mathcal I_N|
\le O(n^2)\max_{\theta\text{ on grid}}|\mathcal I_N|
+O(n^2e^{-Dn}).
}
\tag{39}
\]
The number of samples is \(Q^4=O(n^4)=O(N^8)\). The vacuum coefficient is one, so the torus supremum is at least one; consequently the grid maximum and the full torus maximum have identical lower and upper \(n\)-scale logarithmic rates. The grid may also be translated by any fixed phase offset.

Equation (39) reduces the sharp torus bound to polynomially many exact signed values. It does not provide those values or their uniform large-rank estimate. Evaluating a modulus majorant at those points would restore the same positive Haar gap. The unresolved input remains a cancellation-sensitive estimate inside the two phase neighborhoods of (25).
