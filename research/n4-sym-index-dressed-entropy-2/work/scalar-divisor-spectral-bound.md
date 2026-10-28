# Finite scalar-divisor spectral bound

Date: 2026-10-28. Eighth analytic batch. Status: exact full-complex homotopy, finite first-order torsion theorem, and evaluated derived scalar-divisor channels, awaiting independent review. The entry, current report, parity-module and parity-pressure notes were read in full. No quantum-survival assumption, numerical study, report edit, commit, or delegation was used.

The proposed contraction does close on the full gauge-invariant complex, including every derivative and normal order. Its homogenized cohomology is annihilated by the Rees parameter at first order in the relevant unequal-electric sector. Nevertheless, this actual first-order torsion has the full inherited positive signed entropy. Complete derived quotients by the physical scalars \(g=\operatorname{Tr}X_1^2\) and \(E=\operatorname{Tr}(X_1^2X_2)\) have that same evaluated entropy, with their annihilator terms retained.

These results give an actual entropy obstruction to discarding the special fibre or replacing a derived divisor quotient by its generic contraction. They do not individually evaluate the three saturated residuals \(\operatorname{Tor}_S\mathcal J_N\), \(K/EK\), and \(C\) from the previous note. The exact relation between those residuals and the evaluated derived channels is recorded below, including the required torsion corrections.

## Original space and positive sector

Let \(C_N\), \(H_N\), and \(M_N=\mathcal J_N\) be the complete relative CE complex, its cohomology, and the actual collision/normal ideal of [collision-parity-module.md](collision-parity-module.md). The cutoffs are unchanged:

\[
M_{\rm coll}=\max\{1,\lfloor N/14\rfloor\},\qquad
\mathcal P_N=\{\pi:\dim\mathfrak l_\pi\le N^2/24\},\qquad
R_N=\lfloor N^2/10\rfloor.
\tag{1}
\]

The notation \(M_N\) below denotes the cohomology ideal, not the collision cutoff. All physical characters use \(pq=x_1x_2x_3\).

Write \(X=X_1\), \(Y=X_2\), \(Z=X_3\), and \(Y_0=Y(0,0)\). Keep the odd differential \(\delta=-\iota_2\) from the previous note:

\[
\delta\Psi_{12}=X,\qquad
\delta\Psi_{23}=-Z,\qquad
\delta F=2\Psi_{13},
\tag{2}
\]

with zero action on the other generating fields. It shifts the physical charge by \(-e_2\), preserves both derivative orders, and supercommutes with \(Q\).

For a fine degree \((n_1,n_2,n_3;r,s)\), define

\[
\nu=n_1+n_3.
\tag{3}
\]

Both \(Q\) and \(\delta\) preserve \(\nu\). If \(a_i=n_i+s\), then

\[
\nu=a_1+a_3-2s\ge |a_1-a_3|.
\tag{4}
\]

Thus every fine component at an original charge with \(a_1\ne a_3\) has \(\nu>0\). Let \(M_N^+\) denote the direct sum of the \(\nu>0\) pieces, and set

\[
\mathcal K_N=\ker(\delta:M_N^+\to M_N^+).
\tag{5}
\]

This is the unsaturated kernel inside the actual retained ideal. It is distinguished from the previous note's \(K=\ker\delta\) after removing \(S\)-torsion.

## Full odd homotopy

Define a second odd derivation \(\mathsf h\) on the complete generating fields by

\[
\begin{aligned}
\mathsf h\lambda(z)&=Y_0-Y(z),\\
\mathsf hX(z)&=\Psi_{12}(z),&
\mathsf hZ(z)&=-\Psi_{23}(z),\\
\mathsf h\Psi_{13}(z)&=F(z),
\end{aligned}
\qquad
\mathsf hY=\mathsf h\Psi_{12}
=\mathsf h\Psi_{23}=\mathsf hF=0.
\tag{6}
\]

The constant coefficient of \(Y_0-Y(z)\) is zero, so (6) respects the absence of the constant current ghost. All formulas are gauge equivariant and preserve traceless matrices.

With the convention \(Q\lambda=-\lambda^2\) and gauge terms \(-[\lambda,\cdot]_{\rm s}\), the exact identities are

\[
\boxed{\mathsf h^2=0,\qquad
Q\mathsf h+\mathsf hQ=-\mathcal L_{Y_0},\qquad
\delta\mathsf h+\mathsf h\delta=\nu.}
\tag{7}
\]

Here \(\mathcal L_{Y_0}\) is infinitesimal conjugation by the matrix \(Y_0\). It is a polynomial linear combination of constant-gauge generators and therefore vanishes on gauge-invariant cochains.

A direct check explains why the positive-current term in (6) is necessary. Ignoring the gauge terms, \(\{Q,\mathsf h\}\) sends every contracted field to \(-[Y(z),\cdot]\). On \(\Psi_{13}\), for example, the terms \([X,\Psi_{23}]\) and \([Z,\Psi_{12}]\) cancel between \(QF\) and \(\mathsf h[X,Z]\), leaving \(-[Y,\Psi_{13}]\). The gauge contribution is \(-[Y_0-Y,\cdot]\), so the sum is \(-[Y_0,\cdot]\). On the current itself,

\[
Q(Y_0-Y)+\mathsf h(-\lambda^2)
=[\lambda,Y]+[\lambda,Y_0-Y]
=-[Y_0,\lambda].
\]

The other generator checks are immediate. The last identity in (7) counts \(X,Z,\Psi_{12},\Psi_{23}\) once and \(\Psi_{13},F\) twice, exactly as in (3). These are generating-field identities, not finite-jet truncations.

Both odd operators preserve every Levi restriction kernel. They also preserve every off-block ideal power in (1): they keep the color indices and replace a coefficient by one coefficient of another species. Hence (7), with its middle term zero, holds on the actual ideal \(M_N\).

For each \(\nu>0\), the two natural projections

\[
P_\nu=\frac{\delta\mathsf h}{\nu},\qquad
1-P_\nu=\frac{\mathsf h\delta}{\nu}
\tag{8}
\]

give a direct decomposition. The first has image \(\ker\delta\), while \(\mathsf h\) injects that kernel into the second summand. Its charge shift is \(+e_2\) and its parity is odd. Consequently

\[
\boxed{M_N^+\cong\mathcal K_N\oplus\mathsf h\mathcal K_N,\qquad
\operatorname{sch}M_N^+=(1-x_2)\operatorname{sch}\mathcal K_N.}
\tag{9}
\]

Equation (9) is an actual decomposition of finite physical charge spaces with a bounded shift. It is not obtained by discarding a spectral-sequence remainder.

## Finite homogenized complex

Introduce an even auxiliary parameter \(t_{\rm R}\) of original weight \(x_2\). It is a homogenizing parameter, not the gauge-theory coupling. On \(C_N[t_{\rm R}]\), use

\[
D_{\rm R}=Q+t_{\rm R}\delta.
\tag{10}
\]

To give both summands cohomological degree one, regrade the complex by \(\ell-(n_1+n_2+n_3)\). This has the same parity as the physical complex; \(t_{\rm R}\) has degree zero. The differential preserves the original four charges, and each charge piece remains finite because \(t_{\rm R}\) has positive physical grade two.

On the positive-\(\nu\) sector, (7) gives

\[
\boxed{D_{\rm R}\mathsf h+\mathsf hD_{\rm R}=t_{\rm R}\nu.}
\tag{11}
\]

Thus multiplication by \(t_{\rm R}\) is null-homotopic there:

\[
\boxed{t_{\rm R}H(C_N[t_{\rm R}],D_{\rm R})_{\nu>0}=0.}
\tag{12}
\]

There are no higher-order \(t_{\rm R}\)-torsion strings. Inverting \(t_{\rm R}\) kills this cohomology completely. The remaining \(\nu=0\) part is exactly the one-scalar double-current complex on \(Y(z)\) and \(\lambda(z)\), with every mode retained.

Reduction at \(t_{\rm R}=0\) identifies the positive-sector cohomology more precisely:

\[
\boxed{
H(C_N[t_{\rm R}],D_{\rm R})_{\nu>0}
\cong\ker(\delta:H_N^{\nu>0}\to H_N^{\nu>0}).}
\tag{13}
\]

For proof, the exact sequence for multiplication by \(t_{\rm R}\), together with (12), makes reduction on cohomology injective. Its image is the kernel of the connecting map. The first coefficient equation for a \(D_{\rm R}\)-closed polynomial shows that this connecting map reduces to \(\delta\). Conversely, if \(Qc=0\) and \(\delta c=Qb\), then
\(\delta\mathsf h c/\nu=c+Q(\mathsf h b/\nu)\)
is both \(Q\)-closed and \(\delta\)-closed. It is a constant-polynomial lift. This proves (13) without a completed \(t_{\rm R}\)-series.

The identification is natural for all maps commuting with \(\delta,\mathsf h,\nu\). The projector (8) shows that taking \(\ker\delta\) is exact on this positive sector and commutes with the actual images and kernel intersections defining \(M_N\). Hence the same construction on the full collision/normal diagram identifies its Rees cohomology with the actual \(\mathcal K_N\) in (5). All normal orders and gauge images are retained.

The generic contraction therefore leaves a first-order special-fibre module. Its multiplicity is not bounded by (12); the theorem below evaluates its positive signed entropy.

## Complete physical divisor channel

The closed scalar multipliers

\[
g=\operatorname{Tr}X^2,\qquad
E=\operatorname{Tr}(X^2Y)
\tag{14}
\]

are annihilated by \(\delta\), so they preserve \(\mathcal K_N\). Their original weights are
\(\mu_g=(2,0,0,0)\) and \(\mu_E=(2,1,0,0)\).
For \(w=g,E\), form the complete two-term Koszul complex

\[
\mathbf D_w(\mathcal K_N)
=\bigl(\mathcal K_N\otimes\Lambda(\varepsilon_w),
\quad d(\varepsilon_w k)=wk\bigr),
\qquad \operatorname{wt}(\varepsilon_w)=X^{\mu_w}.
\tag{15}
\]

Its total parity includes the odd Koszul variable. Its homology retains both endpoints:

\[
H_0=\mathcal K_N/w\mathcal K_N,\qquad
H_1=\varepsilon_w\operatorname{Ann}_{\mathcal K_N}(w).
\tag{16}
\]

Each is annihilated by \(w\) at first order. No injectivity of \(g\) or \(E\) on the unsaturated kernel is assumed.

Let \(k_N(a)\), \(d_{g,N}(a)\), and \(d_{E,N}(a)\) be the signed coefficients of \(\mathcal K_N\) and these two complete derived complexes. Equation (9) gives

\[
\begin{aligned}
\operatorname{sch}\mathcal K_N
&=\frac{\operatorname{sch}M_N^+}{1-x_2},\\
\operatorname{sch}\mathbf D_g(\mathcal K_N)
&=\frac{1-x_1^2}{1-x_2}\operatorname{sch}M_N^+,\\
\operatorname{sch}\mathbf D_E(\mathcal K_N)
&=\frac{1-x_1^2x_2}{1-x_2}\operatorname{sch}M_N^+.
\end{aligned}
\tag{17}
\]

All three are original positive-graded series. The auxiliary divisor signs in the last two lines are exactly the quotient-minus-annihilator signs of (16). In particular,

\[
\boxed{
\operatorname{sch}\mathbf D_E(\mathcal K_N)
-x_2\operatorname{sch}\mathbf D_g(\mathcal K_N)
=\operatorname{sch}M_N^+.}
\tag{18}
\]

The omitted \(\nu=0\) part is supported on \(a_1=a_3\). After multiplication by the two numerators in (17), its support lies on \(a_1-a_3\in\{0,2\}\). Thus, in every fixed intensive window with \(\alpha_1\ne\alpha_3\), the three characters in (17) agree for sufficiently large rank with the respective analytic multipliers

\[
A_0=\frac1{1-x_2},\qquad
A_g=\frac{1-x_1^2}{1-x_2},\qquad
A_E=\frac{1-x_1^2x_2}{1-x_2}
\tag{19}
\]

applied to the complete character of \(M_N\).

## Evaluated unequal onset

Use the explicit inherited unequal onset from [unequal-flavor-signed-asymptotic.md](unequal-flavor-signed-asymptotic.md). For sufficiently large fixed \(s>1\), put

\[
a_0=\frac{s^3}{2},\qquad
B=\frac{s^3-s}{2},\qquad
\beta=\frac{\pi}{\sqrt{(s+1)(3s-1)}},
\]
\[
S_s=\frac{\pi}{2}(s-1)\sqrt{(s+1)(3s-1)},\qquad
\alpha_{s,a}=(a_0+a,B,B,0).
\tag{20}
\]

The inherited comparison and full-index result have entropy \(S_s\) for \(a\ge0\). No previously uncontrolled index region is invoked below.

The full source contour theorem is stated before the flavor Weyl insertion in that note. On its two surviving charts,

\[
I_N(e^{-b_N+i\theta})
=N e^{L\mathcal F(\theta;b_N)}(1+r_N(\theta)),
\qquad L=N^2-1,
\tag{21}
\]

with a fixed complementary phase gap, pointwise error
\(|r_N|\le\varepsilon_\beta+C_s e^{-c_sN}\),
and a nondegenerate four-dimensional complex Gaussian Hessian \(H_N\). It includes the complete gauge integral, source, and SU factor.

Every multiplier in (19) is uniformly bounded on that entire contour and on the contour domains used in the inherited scalar-root filter. Its only denominator is \(1-x_2\), with \(|x_2|=e^{-\beta}<1\). At the selected onset phase,

\[
x_{1,*}\longrightarrow
\zeta=\exp\!\left(\frac{2\pi i(s-1)}{3s-1}\right),
\qquad |x_{2,*}|=e^{-\beta}.
\tag{22}
\]

Thus all three values \(A_j(X_*)\) are nonzero:
\(1-\zeta^2\ne0\) for \(s>1\), and
\(|\zeta^2x_{2,*}|<1\).
The scalar modulus approaching one does not set this phase equal to one.

Insert \(A_j\) into the original four-charge Cauchy integral. On the Gaussian scale, \(A_j=A_j(X_*)+O_s(N^{-1}|u|)\). The complete coefficient formula becomes

\[
\begin{aligned}
[X^{a_{N,q}}]A_j I_N
={}&\frac{2NL^{-2}}{(2\pi)^2}
e^{LP(b_N)+b_N\cdot a_{N,q}}
\left|A_j(X_{*,N})(\det H_N)^{-1/2}\right|\\
&\times\left[
\cos\Phi_{j,N,q}
+O_s(\varepsilon_\beta/\kappa_4)+o_s(1)
\right],
\end{aligned}
\tag{23}
\]

where \(a_{N,q}=(A_N+q,k_N,k_N,0)\),
\(A_N\) is nearest \(La_0\), and \(k_N\) is nearest \(LB\).
The uninserted Gaussian phase margin \(\kappa_4\) tends to \(3/4\) at small temperature. No derivative of \(r_N\) is used: its contribution is bounded by its pointwise norm times the real Gaussian integral, while derivatives are taken only of the explicit analytic multiplier.

The two offsets \(q=0,1\) change the phase by
\(-\theta_{1,*}\), which stays near \(-2\pi/3\).
The elementary two-cosine inequality therefore supplies a uniform nonzero margin for each \(j=0,g,E\). For sufficiently large fixed \(s\),

\[
\max_{q=0,1}|[X^{a_{N,q}}]A_j I_N|
\ge c_{s,j}N^{-3}e^{LS_s}
\tag{24}
\]

through all sufficiently large integer ranks. The same calculation bounds both candidates above by \(C_{s,j}N^{-3}e^{LS_s}\).

## Actual image error

It remains necessary to transfer (24) from the complete index to the actual retained space \(M_N\), rather than declare an ambient amplitude to be a residual amplitude.

Write \(I_N=\operatorname{sch}M_N+\mathcal E_N\). The existing ordinary quotient bounds in [macroscopic-collision-geometry.md](macroscopic-collision-geometry.md), with \(A=8\zeta(3)/9\), give

\[
\sum_a |[\mathcal E_N]_a|e^{-\eta j(a)}
\le e^{o(N^2)}
\left[
e^{N^2 A/(14\eta^2)}
+
e^{N^2\{A(1/24+1/400)/\eta^2+(1/10)\log400\}}
\right].
\tag{25}
\]

These are complete tail bounds for the actual common quotient. Multiplication by each \(A_j\) in (19) costs a rank-independent weighted coefficient norm at these radii. For example,

\[
\|A_0\|_\eta=\frac1{1-e^{-2\eta}},
\qquad
\|A_g\|_\eta\le\frac{1+e^{-4\eta}}{1-e^{-2\eta}},
\qquad
\|A_E\|_\eta\le\frac{1+e^{-6\eta}}{1-e^{-2\eta}}.
\tag{26}
\]

For the conservative range \(0\le a\le s^3/2\), use \(\eta=1/(4s)\).
Since \(j(\alpha_{s,a})=3s^3-2s+2a\), \(\zeta(3)<5/4\), and \(\log400<6\), the two local error caps are bounded by

\[
E_{\rm coll}\le \frac{143}{63}s^2-\frac12,\qquad
E_{\rm norm}\le \frac{241}{135}s^2+\frac1{10}.
\tag{27}
\]

Meanwhile \(S_s/s^2\to\pi\sqrt3/2>5/2\). Thus, for sufficiently large fixed \(s\), both errors have a fixed strict gap below \(S_s\), uniformly in this whole displacement range. Small original windows preserve that gap. This estimate uses every coefficient in the error, not only a local scalar or derivative truncation.

The complete scalar separation in [scalar-divisor-quotient-pressure.md](scalar-divisor-quotient-pressure.md) removes the restriction on the displacement. It bounds the same actual quotient at \(|x_1|=r_N\to1\), \(|x_2|=|x_3|=|p|=e^{-1/s}\), retaining all harmonic scalar degrees and the zero-transverse off-block scalar generators. Its bounds are

\[
E_{\rm coll}^{\rm unif}<\frac{12}{7}s^2-1,
\qquad
E_{\rm norm}^{\rm unif}<\frac{173}{120}s^2-1
+\frac1{399}+\frac35<S_s
\tag{27a}
\]

for every sufficiently large fixed \(s\), independently of every fixed finite \(a\ge0\). The multiplier norms at these radii are at most \((1-e^{-1/s})^{-1}\), \((1+r_N^2)/(1-e^{-1/s})\), and \((1+r_N^2e^{-1/s})/(1-e^{-1/s})\). They are bounded independently of rank. Thus the complete quotient error for all three channels has a strict subentropy cap along the whole inherited plateau. No quadratic bound on harmonic scalar degree is used.

The onset windows are separated from the exceptional planes following (19), because
\(\alpha_{s,a,1}-\alpha_{s,a,3}=s/2+a>0\).
Combining (17), (24), and (25)–(27) therefore proves the actual residual-channel lower

\[
\boxed{
\max_{q=0,1}|k_N(a_{N,q})|,
\quad
\max_{q=0,1}|d_{g,N}(a_{N,q})|,
\quad
\max_{q=0,1}|d_{E,N}(a_{N,q})|
\ \ge c_s N^{-3}e^{LS_s},
}
\tag{28}
\]

with a possibly different successful offset for each channel and a common smaller positive constant. Their matching local upper rate is \(S_s\), by the same full-contour bound and the strict quotient gap.

Thus the actual first-order Rees torsion, and each complete first-order physical divisor complex, already has positive quadratic signed entropy at the unequal onset. First-order annihilation is not a smallness criterion for these actual objects.

## Completed dressed continuation

For a fixed integer \(s\) sufficiently large, the selected phase (22) has finite order

\[
d=\frac{3s-1}{\gcd(s-1,2)}.
\tag{29}
\]

The inherited complete scalar-root filter applies to \(A_j I_N\) for all three multipliers in (19). Here are the required checks.

* The only new denominator is transverse and stays bounded on every original contour. No new scalar unit-circle pole is introduced.
* The scalar numerators have degree at most two. Their scalar derivatives do not create a growing derivative loss in the higher Laurent terms.
* On the selected root, the three-dimensional transverse amplitude is multiplied by the nonzero value \(A_j(\zeta,X_{\perp,*})\). Its Gaussian moment has no Weyl zero, so its prefactor is \(N^{-2}\).
* The multipliers are bounded on both scalar outer-contour scales used to control the complete polynomial part and the unselected roots. After transverse extraction the scalar degree remains \(O_s(N^3)\), with at most a fixed degree-two increase.
* All these estimates use the completed analytic multiplier on the strict transverse torus. They do not select terms from the expansion of \((1-x_2)^{-1}\), and they use no derivative of the source amplitude error.

Consequently the complete binomial filter in the inherited theorem has a nonzero leading rank-\(N-d\) amplitude, with every other root and the scalar polynomial contribution retained in the relative error. For this filter, let \(k_N^{(d)}\) be nearest to \(((N-d)^2-1)B\), so \(k_N^{(d)}/N^2\to B\). For every fixed \(a>0\) and original window width \(\epsilon>0\), it yields

\[
\max_{|A/N^2-(a_0+a)|<\epsilon}
|[x_1^Ax_2^{k_N^{(d)}}x_3^{k_N^{(d)}}p^0]A_j I_N|
\ge c_{s,d,j}N^{-2}
e^{((N-d)^2-1)S_s}.
\tag{30}
\]

The filter's absolute coefficient weights sum to one. Equation (27a) bounds its complete actual-quotient error below the displayed exponent for every fixed \(a>0\). Thus (30) transfers to \(k_N,d_{g,N},d_{E,N}\).

For nonrational selected phases, use nearby fixed rational-phase onsets before taking the rank limit, exactly as in the inherited completed filter. The multipliers remain nonzero and their bounds are uniform on a sufficiently small fixed parameter neighborhood. This gives the local-rate statement for every sufficiently large fixed real \(s\):

\[
\boxed{
s_-^{\mathcal K}(\alpha_{s,a})
=s_+^{\mathcal K}(\alpha_{s,a})
=s_-^{\mathbf D_g}(\alpha_{s,a})
=s_+^{\mathbf D_g}(\alpha_{s,a})
=s_-^{\mathbf D_E}(\alpha_{s,a})
=s_+^{\mathbf D_E}(\alpha_{s,a})
=S_s,
\quad a\ge0\text{ fixed before }N\to\infty.
}
\tag{31}
\]

These are rates of actual complete signed channels. The full-index region used in their evaluation is inherited; (31) extends neither the original equality region nor the finite benchmark result.

All three channel arrays have a complete exponential charge-tail bound. Indeed \(\mathcal K_N\subset H_N\), and the total dimension of each two-term complex is bounded by two fixed shifts of \(\dim H_N\). For every \(\eta>0\),

\[
\sum_a\dim(\mathcal K_N)_a e^{-\eta j(a)}
\le \exp\!\left[\frac{A(N^2-1)}{\eta^2}\right],
\tag{32}
\]

with an extra factor \(1+e^{-\eta j(w)}\) for \(\mathbf D_w\).
The existing four-charge Gaussian recovery argument therefore applies to these arrays with the entire charge tail included. In particular their rank-first, strong-localization Gaussian limits also recover (31); no fixed-strength Gaussian value is asserted.

## Relation to the saturated residual

Return to the previous notation

\[
S=gW,\qquad T=\operatorname{Tor}_S M_N,\qquad
\overline M=M_N/T,\qquad K=\ker(\delta:\overline M\to\overline M),
\tag{33}
\]

and \(C=\overline M/(K\oplus OK)\).
The new homotopy preserves \(T\). If \(S^r h=0\), then applying \(\mathsf h\) and multiplying by one more \(S\) gives \(S^{r+1}\mathsf h h=0\). The same is immediate for \(\delta\), since \(\delta S=0\). Thus the positive-\(\nu\) contraction descends to \(T\) and \(\overline M\).

Let \(\mathcal K_T=\ker\delta\) on \(T^{\nu>0}\).
Exactness of the projector (8) gives

\[
0\longrightarrow\mathcal K_T
\longrightarrow\mathcal K_N
\longrightarrow K^{\nu>0}
\longrightarrow0.
\tag{34}
\]

On the unequal macroscopic charge regions under consideration, \(\delta\) is surjective from \(\overline M\) to its kernel. Its action identifies the original residual

\[
\boxed{C\cong \Pi\,x_2\,(K/gK).}
\tag{35}
\]

Indeed, \(\overline M/K\) identifies by \(\delta\) with \(\Pi x_2 K\), and the image of \(OK\) identifies with \(\Pi x_2 gK\). The positive-\(\nu\) boundary can affect only microscopic exceptional charge planes, already excluded from (31).

Applying the complete two-term scalar complexes to (34), and retaining their kernel terms, gives the exact Euler identities on these regions

\[
\boxed{
\begin{aligned}
\operatorname{sch}\mathbf D_E(\mathcal K_N)
&=\operatorname{sch}(K/EK)
+\operatorname{sch}\mathbf D_E(\mathcal K_T),\\
\operatorname{sch}\mathbf D_g(\mathcal K_N)
&=-x_2^{-1}\operatorname{sch}C
+\operatorname{sch}\mathbf D_g(\mathcal K_T).
\end{aligned}}
\tag{36}
\]

Here \(g\) and \(E\) are injective on the saturated \(K\), as proved in the previous parity-module note. The two correction complexes are actual derived quotients of the \(S\)-torsion contribution, not omitted formal errors. Their cohomology is also annihilated by the respective physical divisor at first order.

Equation (31) therefore evaluates two completed scalar-divisor residual assemblies of the original retained cohomology. It proves that those assemblies can carry the full positive entropy even with first-order physical annihilators and a completely contracted generic deformation. It does not separate the regular quotient terms in (36) from their torsion corrections. A bound for those corrections is still required to turn (31) into an individual estimate for \(K/EK\) or \(C\).

The new obstruction is quantitative and occurs in actual gauge-invariant, derivative-complete channels. It is not an arbitrary supported-module example and not another unidentified spectral sequence. The original benchmark entropy and the individual saturated residual rates remain unresolved.
