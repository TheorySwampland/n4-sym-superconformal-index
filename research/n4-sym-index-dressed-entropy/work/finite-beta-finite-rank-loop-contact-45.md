# Finite-rank loop identity and endpoint contact

Date: 2026-10-25. Batch 45, baseline fd973bf. The exact loop equation for a stationary particle array contains a diagonal self term of order \(1/N\). The \(\beta_{\rm ens}=2\) integration-by-parts cancellation does not remove this term from a critical-configuration equation. It instead changes the corresponding signed-integral Ward identity: on the exact trace chart, the remaining explicit term is of order \(1/N^2\).

For the regularized CS endpoint projection, the test function is an exact density score with simple endpoint poles. Its midpoint-quantile self term has a universal \(d^{1/3}N^{-2/3}\) endpoint contribution. A distinct triangular shoulder contributes \((\log d)/(4\pi N)\). These are terms in a weak discrete identity; the off-diagonal quadrature defect must still be included before inferring a discrete endpoint equation or a critical scaling.

All physical modular modes and the original \(\delta_N=\beta/N^2\) remain in the formulas. The entry was reread in full. This note contains analytic deductions only; separate independent review remains pending.

## Exact finite-rank density

Use the coordinate and coefficients of the [complete moment equation](finite-beta-cs-complete-moment-equation-44.md):
\[
b_{\rm v}=2\pi\tau=-\frac\pi5+i\beta,\qquad
\beta=\frac{\pi}{\sqrt{15}},\qquad z_i=e^{2\pi ir_i}.
\tag{1}
\]
The reflected convention in the [endpoint block](finite-beta-endpoint-moment-block-44.md) gives the same even equations. Work on
\[
H_N=\left\{\sum_i r_i=0\right\},\qquad
\mu_N=\frac1N\sum_i\delta_{r_i},
\]
with no nonzero integer pair difference and with all pair ratios inside a strict modular annulus. Define normalized empirical moments
\[
P(\xi)=\mu_N[e^{2\pi i\xi r}],\qquad
L(\xi)=\mu_N[r e^{2\pi i\xi r}].
\tag{2}
\]
They need not be even until explicitly stated.

Let
\[
\Psi_\delta(s)=
s\sum_{m\ge1}C_m(e^{2\pi ims}-e^{-2\pi ims})
+\sum_{m\ge1}V_m(e^{2\pi ims}+e^{-2\pi ims}).
\tag{3}
\]
This is the complete regular modular pair exponent. Its derivative is odd and satisfies \(\Psi_\delta'(0)=0\). The coefficients have the uniform bounds
\[
|C_m|\le\frac{51}{50m}400^{-m},\qquad
|V_m|\le\frac{33}{10m}400^{-m},
\qquad 0\le\delta\le\frac{\beta}{4}.
\tag{4}
\]

The logarithm of the complete first-head conditional density on \(H_N\), up to its exact coordinate-independent factor, is
\[
\begin{aligned}
\mathscr S_{N,g}={}&i\pi N\sum_i r_i^2
+\sum_{i<j}\log(2\sin\pi(r_i-r_j))^2\\
&+N^2\sum_{m\ge1}
\left[C_m(P_{-m}L_m-P_mL_{-m})+V_mP_mP_{-m}\right]\\
&+N^2\left[-c_1P(\tau)P(-\tau)
+g(P(\tau)+P(-\tau))\right].
\end{aligned}
\tag{5}
\]
Here \(c_1\) is the original first Gaussian coefficient, evaluated at the same \(\delta_N\) as every \(C_m,V_m\). The Cartan, scalar, and pair-diagonal constants from the exact affine rank formula are retained in that coordinate-independent factor. They have zero coordinate derivative and therefore do not enter the identities below.

The quadratic coefficient in (5) is exactly \(N\), not \(N-1\):
\[
\sum_{i<j}(r_i-r_j)^2
=N\sum_i r_i^2\quad\text{on }H_N.
\tag{6}
\]
The regular bath can be summed over all \(j\), because its added self term is exactly \(\Psi_\delta'(0)=0\). Thus the cotangent interaction is the only source of the diagonal subtraction derived next.

## General empirical test identity

For a holomorphic test \(\phi\), use the trace-tangent values
\[
v_i=\phi(r_i)-\mu_N[\phi].
\tag{7}
\]
Let \(F_i=(2\pi N)^{-1}\partial_{r_i}\mathscr S_{N,g}\), with any ambient extension agreeing on \(H_N\). Define the empirical bilinear covariance by
\(\operatorname{Cov}_\mu(f,h)=\mu[fh]-\mu[f]\mu[h]\), and put
\[
R_+=g-c_1P(-\tau),\qquad R_-=g-c_1P(\tau).
\]
The filled-diagonal weak force is
\[
\begin{aligned}
\mathcal T_\phi(\mu_N)={}&
i\mu_N[r\phi]
+\frac12\iint(\phi(r)-\phi(s))
\cot\pi(r-s)\,d\mu_N(r)d\mu_N(s)\\
&+\frac1{4\pi}\iint(\phi(r)-\phi(s))
\Psi_\delta'(r-s)\,d\mu_N(r)d\mu_N(s)\\
&+i\tau\left[
R_+\operatorname{Cov}_{\mu_N}(\phi,e^{2\pi i\tau r})
-R_-\operatorname{Cov}_{\mu_N}(\phi,e^{-2\pi i\tau r})
\right].
\end{aligned}
\tag{8}
\]
The removable cotangent diagonal in this definition is
\[
\lim_{s\to r}(\phi(r)-\phi(s))\cot\pi(r-s)
=\frac{\phi'(r)}{\pi}.
\tag{9}
\]
Direct symmetrization gives the exact identity at every admissible configuration:
\[
\boxed{\quad
\mathcal T_\phi(\mu_N)
=\frac1N\sum_i v_iF_i
+\frac1{2\pi N}\mu_N[\phi'].
\quad}
\tag{10}
\]
At a critical point on the trace fiber, all ambient \(F_i\) are equal, so their pairing with (7) vanishes. Therefore every such array obeys
\[
\boxed{\qquad
\mathcal T_\phi(\mu_N)=\frac1{2\pi N}\mu_N[\phi'].
\qquad}
\tag{11}
\]
This is an algebraic critical-array statement. It requires no integration cycle and no integration-by-parts argument.

## Periodic loop and complete bath

For \(\phi(r)=e^{2\pi inr}\), \(n\ge1\), define
\[
Q_n=P_n+\sum_{j=1}^{n-1}P_jP_{n-j}.
\]
The exact cotangent identity is
\[
\frac1{N^2}\sum_{i\ne j}z_i^n\cot\pi(r_i-r_j)
=i\left(Q_n-\frac nN P_n\right).
\tag{12}
\]
Indeed, the divided difference
\((z^n-w^n)(z+w)/(z-w)\) has diagonal \(2nz^n\); the full double sum gives \(2N^2Q_n\).

The complete non-even bath contribution is
\[
\begin{aligned}
\mathfrak B_n^{\rm gen}=\sum_{m\ge1}\bigg[&
\left(mV_m+\frac{C_m}{2\pi i}\right)
(P_{-m}P_{n+m}-P_mP_{n-m})\\
&+mC_m\left(
P_{-m}L_{n+m}+P_mL_{n-m}
-L_{-m}P_{n+m}-L_mP_{n-m}
\right)\bigg],
\end{aligned}
\tag{13}
\]
and the projected physical-head term is
\[
\mathcal H_n=\tau\left\{
R_+[P(n+\tau)-P_nP(\tau)]
-R_-[P(n-\tau)-P_nP(-\tau)]
\right\}.
\tag{14}
\]
Thus a trace-critical array satisfies
\[
\boxed{\qquad
L_n+Q_n+\mathfrak B_n^{\rm gen}+\mathcal H_n
-\frac nN P_n=0.
\qquad}
\tag{15}
\]

For an actually even array, \(P_{-m}=P_m\), \(L_{-m}=-L_m\), \(R_+=R_-=R\). Formula (13) then becomes exactly the complete bath \(\mathfrak B_n\) of batch 44, and (15) reduces to
\[
\boxed{\quad
L_n+Q_n+\mathfrak B_n(P,L)-\frac nN P_n
=-\tau R[P(n+\tau)-P(n-\tau)].
\quad}
\tag{16}
\]
In particular the finite-rank first-loop elimination is
\[
R=-\frac{L_1+P_1+\mathfrak B_1-P_1/N}
{\tau[P(1+\tau)-P(1-\tau)]}.
\tag{17}
\]
The denominator has the same nonzero triangular limit as in batch 44. The new term is \(P_1/N\), not a rank-independent shift of the physical quadratic coefficient.

All source sums in (13)–(17) converge normally under the same moment majorants as the continuum calculation. The coefficient-tail bounds of batch 44 apply unchanged. They do not acquire a cotangent self term, since the regular derivative vanishes at zero.

## Signed-integral Ward identity

The cancellation at \(\beta_{\rm ens}=2\) belongs to a different statement. On the holomorphic trace chart
\(\Omega=dr_1\cdots dr_{N-1}\), \(r_N=-\sum_{i<N}r_i\), the vector field (7) has exact divergence
\[
\operatorname{div}_{H_N}v
=\left(1-\frac1N\right)\sum_i\phi'(r_i)
=(N-1)\mu_N[\phi'].
\tag{18}
\]
The omitted cotangent diagonal in the derivative of the density contributes
\(-N\mu_N[\phi']\). Combining it with (18), Stokes' formula gives
\[
\boxed{\quad
\int_\Gamma e^{\mathscr S_{N,g}}
\left[\mathcal T_\phi-\frac{\mu_N[\phi']}{2\pi N^2}\right]\Omega
=\frac1{2\pi N^2}
\int_{\partial\Gamma}\iota_v(e^{\mathscr S_{N,g}}\Omega).
\quad}
\tag{19}
\]
Any exact coordinate-independent normalization multiplies both sides. This unnormalized identity remains meaningful even when the signed integral vanishes.

For the integer exponential, divide (19) by \(i\). Its bulk loop is
\[
L_n+Q_n+\mathfrak B_n^{\rm gen}+\mathcal H_n
-\frac n{N^2}P_n,
\tag{20}
\]
inside the signed integral. The deterministic term in (15) is instead \(-nP_n/N\). An unprojected \(N\)-coordinate vector field has divergence \(N\mu_N[\phi']\) and cancels the explicit cotangent diagonal completely, with the corresponding unconstrained force and center terms. That is not the trace-tangent field (7).

An inversion-invariant cycle does not make every empirical configuration even. Products in (13)–(14) must therefore remain inside the integral. Neither empirical evenness nor factorization into one-point expectations follows from symmetry.

There is also a global qualification. Modular \(e^{2\pi inr}\) generally does not descend under the original physical identification \(r\mapsto r+1/\tau\). A local CS chart or descending core can have boundary flux. The right side of (19) vanishes only after a closed admissible cycle, justified decay, or compatible boundary gluing has been supplied. The same restriction applies to nonperiodic tests below. Formula (11) for a critical array has no such cycle requirement.

## Which fixed tests see a rank correction

For fixed integer \(n\), a triangular moment layer \(P_n=O(d)\) makes the contact term in (16) only \(O(d/N)\). It cannot by itself cancel the order-\(d\) scalar obstruction from the continuum endpoint block. In a stronger weighted moment norm controlling \(\sum n8^{-n}|P_n|\), the same conclusion holds for the entire sequence of these terms.

For \(\phi=r\), however, (11) has the exact right side
\[
\frac1{2\pi N}\mu_N[1]=\frac1{2\pi N}.
\tag{21}
\]
For a fixed noninteger exponential \(\phi=e^{2\pi i\xi r}\), it is
\[
\frac{i\xi}{N}P(\xi).
\tag{22}
\]
The fractional moment tends to
\(A_\xi=(\sin\pi\xi/(\pi\xi))^2\), which is nonzero at \(\xi=\tau\). These tests therefore retain an unsuppressed \(1/N\) contact scale. Their cotangent divided difference remains the exact double integral in (8); it is not the finite polynomial \(Q_n\).

Thus \(d\) of order \(N^{-1}\) is a possible comparison scale for fixed-test critical-array identities. For the trace Ward integral (19), the explicit term is instead of order \(N^{-2}\) for a fixed bounded test. Correlations and boundary flux are additional terms, so neither comparison is a complete saddle or integral theorem.

The endpoint-softening parameter \(d\) and the physical fugacity regulator \(\delta_N=\beta/N^2\) are independent. The exact formulas use \(\delta_N\) throughout. Replacing it by zero is unnecessary. When making a smooth coefficient comparison, its bath change is \(O(N^{-2})\) in the source operator, while coordinate-independent scalar factors have no force derivative.

## Exact endpoint-projection test

Now specialize to the positive-mass CS contour and its midpoint quantiles from [the contour construction](finite-beta-cs-positive-mass-contour-44.md). Keep
\[
t=t_0+d,\quad t_0=-2\pi i,\quad
a=1+\frac{iB}{2\pi},\quad
2\log\cosh(B/2)=d,\quad d>0.
\]
On the positive half of the contour,
\[
\rho_d(r)=-\frac{2i}{t}\Theta_d(r),\qquad
\Theta_d(r)=\arccos(-e^{-d/2}\cos\pi r).
\tag{23}
\]
Let \(D_+(z)^2=(z-e^{-B})(z-e^B)\) use the continued two-wrap branch of the [endpoint response](finite-beta-cs-endpoint-response-44.md). Its branch is equivalently fixed by
\[
D_+(e^{2\pi ir})
=2i e^{d/2}e^{\pi ir}\sin\Theta_d(r)
\tag{24}
\]
on the positive half, followed by reflection.

For an odd analytic force \(h\), the endpoint projection is
\[
\mathcal P_dh=\int_{\Gamma_d}
\frac{h(r)}{D_+(e^{2\pi ir})}\,dr.
\]
Its odd test representative relative to \(d\mu_d=\rho_d(r)dr\) is
\[
\boxed{\quad
\phi_d(r)=\frac{1-e^{2\pi ir}}
{2\rho_d(r)D_+(e^{2\pi ir})}
=\frac{it}{4\pi}\frac{\rho_d'(r)}{\rho_d(r)},
\qquad
\mu_d[\phi_dh]=\mathcal P_dh.
\quad}
\tag{25}
\]
The first equality follows from
\(D_+(1/z)=D_+(z)/z\); the second follows by differentiating \(\Theta_d\) and using (24). In particular the apparent central pinching denominator is canceled in the odd representative. The test is a density score, not a bounded analytic test at the outer endpoints.

Write
\[
h_d=\pi\sqrt{1-e^{-d}},\qquad
K_d=-\frac{2i}{t}\sqrt{-2ih_d},
\tag{26}
\]
with the square root of argument \(-\pi/4\). At \(r=a\),
\[
\rho_d(r)=K_d(a-r)^{1/2}[1+O_d(a-r)],
\]
so (25) gives the exact leading pole
\[
\boxed{\quad
\phi_d(r)=\frac{A_d}{a-r}+O_d(1),\qquad
\phi_d'(r)=\frac{A_d}{(a-r)^2}+O_d(1),\qquad
A_d=\frac{t}{8\pi i}.
\quad}
\tag{27}
\]
The negative endpoint has the reflected pole, and \(\phi_d'\) is even.

## Quantile endpoint contribution

Let \(r_{N,j}\) be the symmetric midpoint quantiles. The mass to the positive endpoint is \((j-\tfrac12)/N\), when indexed inward from that endpoint. The local mass expansion gives
\[
a-r_{N,N+1-j}
=\left[\frac{3(j-\tfrac12)}{2K_dN}\right]^{2/3}
\left[1+O_d\!\left((j/N)^{2/3}\right)\right].
\tag{28}
\]
All fractional powers are fixed by positivity of cumulative mass.

Define the exact self term associated with the endpoint test by
\[
\mathfrak D_{N,d}
=\frac1{2\pi N}\mu_N[\phi_d']
=\frac1{2\pi N^2}\sum_i\phi_d'(r_{N,i}).
\tag{29}
\]
For each fixed \(d>0\), the two endpoint poles in (27) give
\[
\mathfrak D_{N,d}
=\frac{A_d}{\pi}
\left(\frac{2K_d}{3}\right)^{4/3}
\zeta\!\left(\frac43,\frac12\right)N^{-2/3}
+\frac{\mathfrak F_d}{2\pi N}
+O_d(N^{-4/3}),
\tag{30}
\]
where
\[
\mathfrak F_d=\operatorname{FP}\int_{\Gamma_d}
\rho_d(r)\phi_d'(r)\,dr.
\tag{31}
\]
The finite part subtracts the two leading endpoint divergences. To derive (30), write the test in cumulative mass. Its endpoint expansion starts with
\(A_d(2K_d/3)^{4/3}u^{-4/3}\), followed by \(O_d(u^{-2/3})\). The midpoint sum of the first power is its Hurwitz-zeta term plus the finite-part integral; the remaining integrable power has midpoint error \(O_d(N^{-1/3})\), before the additional factor \(1/N\) in (29).

As \(d\downarrow0\), the endpoint coefficient is explicit:
\[
\boxed{\quad
\frac{A_d}{\pi}\left(\frac{2K_d}{3}\right)^{4/3}
\zeta\!\left(\frac43,\frac12\right)
=-\frac{e^{-i\pi/3}\zeta(4/3,1/2)}
{3^{4/3}\pi^{5/3}}\,d^{1/3}[1+O(d)].
\quad}
\tag{32}
\]
Thus the local endpoint piece has size \(d^{1/3}N^{-2/3}\). Its ratio to an order-\(d\) continuum obstruction is \((Nd)^{-2/3}\). The endpoint expansion is locally resolved when the extreme gap is small compared with \(\sqrt d\), equivalently \(Nd\gg1\). This local statement does not yet estimate the rest of the projected defect.

## Logarithmic shoulder

The second term in (30) cannot be bounded uniformly by a constant times \(1/N\) as \(d\downarrow0\). The score identity gives the exact finite-part integration-by-parts formula
\[
\boxed{\quad
\mathfrak F_d
=-\frac{it}{4\pi}\operatorname{FP}
\int_{\Gamma_d}\frac{(\rho_d')^2}{\rho_d}\,dr.
\quad}
\tag{33}
\]
The finite part of \(\int\rho_d''dr\) vanishes: at either soft endpoint \(\rho_d'\) has only half-integer powers and no constant endpoint term.

On a triangular shoulder, with \(\sqrt d\ll |1-r|\ll1\),
\(\rho_d(r)=(1-r)[1+O(d/(1-r)^2)+O(d)]\) and
\(\rho_d'(r)=-1+O(d/(1-r)^2)+O(d)\).
Each shoulder therefore contributes
\(\tfrac12\log(1/d)+O(1)\) to the finite-part integral in (33).
The endpoint region rescaled by \(r-1=\sqrt d\,y\) contributes only \(O(1)\) after its local divergence is subtracted; the central and remaining bulk regions also contribute \(O(1)\). Hence
\[
\operatorname{FP}\int_{\Gamma_d}
\frac{(\rho_d')^2}{\rho_d}\,dr
=\log\frac1d+O(1),
\qquad
\boxed{\quad \mathfrak F_d=\frac12\log d+O(1).\quad}
\tag{34}
\]
The sign follows also directly from
\(\phi_d\sim-1/[2(1-r)]\) on the positive shoulder.
Consequently its identified diagonal contribution is
\[
\boxed{\qquad
\frac{\mathfrak F_d}{2\pi N}
=\frac{\log d}{4\pi N}+O(N^{-1}).
\qquad}
\tag{35}
\]
Its leading real part is negative for positive \(d\).

Equation (30) is a fixed-\(d\), large-\(N\) expansion; its displayed remainder is not asserted uniform through \(Nd=O(1)\). The separately identified endpoint and shoulder terms have ratios
\[
\frac{\text{endpoint size}}d\asymp(Nd)^{-2/3},
\qquad
\frac{\text{shoulder size}}d\asymp
\frac{|\log d|}{Nd}.
\tag{36}
\]
Suppressing both scales relative to \(d\) requires the stronger comparison \(Nd\gg|\log d|\), rather than only resolving the local edge. This is a scale comparison for the self term, not a theorem for the complete discrete compatibility defect.

## Relation to the endpoint obstruction

For the continuum reference \(\mu_d\), put \(R_d=g-c_1P_d(\tau)\). At the same fixed conditional source \(g\), the exact weak force with test (25) is the scalar row from batch 44:
\[
\mathcal T_{\phi_d}(\mu_d)
=\frac{d}{4\pi}
+\mathcal P_d\mathcal B_\delta[P(d),L(d)]
-2\tau R_d\,\mathcal P_d\sin(b_{\rm v}r).
\tag{37}
\]
For its quantiles, define the full weak quadrature difference
\[
\mathfrak Q_{N,d}
=\mathcal T_{\phi_d}(\mu_N)
-\mathcal T_{\phi_d}(\mu_d).
\tag{38}
\]
The complete bath and conditional head are included in both terms, at common \(g\). In particular the empirical residual \(R_N=g-c_1P_N(\tau)\) need not equal \(R_d\); that moment difference is retained in (38). Formula (10) gives the exact decomposition of the tested discrete force:
\[
\boxed{\quad
\frac1N\sum_i\phi_d(r_{N,i})F_i
=\frac{d}{4\pi}
+\mathcal P_d\mathcal B_\delta
-2\tau R_d\,\mathcal P_d\sin(b_{\rm v}r)
+\mathfrak Q_{N,d}-\mathfrak D_{N,d}.
\quad}
\tag{39}
\]
The odd test has zero empirical mean on these symmetric quantiles. If the same array were critical, the left side would vanish. It is not claimed to vanish for the CS quantiles.

In particular, \(\mathfrak D_{N,d}\) alone is not the missing discrete endpoint correction: the off-diagonal divided-difference quadrature in \(\mathfrak Q_{N,d}\) may cancel or reinforce its endpoint and shoulder terms. Their signs therefore cannot establish a root or rule one out without controlling (38). Nearby arrays satisfy the general identity (10), but require their own moment and quadrature estimates.

Finally, the singular test (25) is not automatically admissible in the signed-integral Ward formula (19). Endpoint cutoff and boundary terms would have to be controlled there. The \(\beta_{\rm ens}=2\) expectation cancellation cannot be used to delete the deterministic contact term (29) from a critical-array calculation.
