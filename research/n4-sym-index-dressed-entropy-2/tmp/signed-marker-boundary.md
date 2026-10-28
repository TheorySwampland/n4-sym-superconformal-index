# Signed completion of the marker boundary

Date: 2026-10-28. Eleventh analytic batch. Status: a completed two-segment marker kernel, an evaluated exponential cancellation on a smooth physical gauge profile, and a zero-pressure deletion on the original gauge contour. The full physical pressure remains in an explicit complementary wedge.

The full unit entry and [tenth continuation](../output/tenth-continuation.md) were reread. The high-return current is the exact one in [canonical-return-growth.md](../work/canonical-return-growth.md), equation (22). No AGENTS2, child, report edit, commit, scan, or unchanged proof review was used. The return-variable mask studied by the cylindric route is not intersected with the gauge mask below.

The result concerns two related completed contributions. The marker-boundary contribution outside the wedge defined below has zero quadratic upper rate. The same gauge mask also gives a zero-pressure contribution to the actual physical index at \(\lambda=1\). Neither statement bounds its complementary contribution. The exact Cauchy residue is retained throughout; moving to the critical chord alone would merely reproduce the physical unknown.

## Exact combined kernel

Keep the physical family and slow radius of the parent record:

\[
 x=ir_N,\quad u=v=it,\quad p=t e^{-i\pi/4},\quad q=r_Np,
 \qquad t\in\{1/4,2/9\},
\]
\[
 \delta_N=1/\log(N+e),\qquad r_N=e^{-\delta_N}.
 \tag{1}
\]

All source coefficients use these same original-rank parameters. Let

\[
 Q_N(U)=\sum_{m\text{ odd}}\frac{g_m}{m}|P_m(U)|^2,
\]
\[
 E_{0,N}(U)=\sum_{m\ge1}\frac{x^m}{m}|P_m(U)|^2
          +\sum_{m\text{ even}}\frac{g_m}{m}|P_m(U)|^2,
\]
\[
 P_N(\lambda)=\prod_{m\text{ odd}}(1-\lambda h_m),\qquad
 C_N=(x;x)_N\prod_{m\text{ even}}(1-h_m).
 \tag{2}
\]

The regular odd source is complete in \(Q_N\), and the entire native scalar source remains in \(E_{0,N}\). The exact original normalization gives

\[
 H_N(\lambda)
 =C_N\int_{U(N)}e^{E_{0,N}(U)}P_N(\lambda)e^{\lambda Q_N(U)}dU.
 \tag{3}
\]

This is the same observable as the single canonical clock coefficient, including its diagonal \(\cosh\) terms and Hardy return. It does not replace that coefficient by a product of separate species. The unmarked original \(SU(N)\) singlet factor has already been included in the definition of \(H_N\).

Write \(g_1^0=A_t+iB_t\), with the exact radical values in the parent record. Set

\[
 L=\frac{11}{10},\quad d=\frac1{20},\quad
 \alpha_t=\frac{1-dB_t}{A_t},\qquad
 \beta_t=\frac{LA_t-1}{B_t},
\]
\[
 \lambda_-=\alpha_t-id,\qquad
 \lambda_c=L-id,\qquad
 \lambda_+=L+i\beta_t.
 \tag{4}
\]

The joined path \(\Gamma\) runs from \(\lambda_-\) along the bottom segment to \(\lambda_c\), then upward to \(\lambda_+\). It has exactly the orientation in the parent's remaining current. Define its complete scalar kernel by

\[
 \mathcal K_N(Q)=\frac1{2\pi i}\int_\Gamma
       \frac{P_N(\lambda)e^{\lambda Q}}{\lambda-1}\,d\lambda.
 \tag{5}
\]

At every fixed rank, compactness of the gauge contour and the complete summability of the regular source justify the actual interchange

\[
 \mathcal J_N^H:=\frac1{2\pi i}\int_\Gamma
       \frac{H_N(\lambda)}{\lambda-1}\,d\lambda
 =C_N\int e^{E_{0,N}(U)}\mathcal K_N(Q_N(U))dU.
 \tag{6}
\]

No Gaussian average has been interchanged with an unbounded grand-rank series.

Let \(D\) be the straight chord from \(\lambda_-\) to \(\lambda_+\), with that orientation. Its line is \(\operatorname{Re}(\lambda g_1^0)=1\). The polygon formed by \(\Gamma\) and the reverse chord contains the physical pole once, so

\[
 \boxed{
 \mathcal K_N(Q)=P_N(1)e^Q+
 \frac1{2\pi i}\int_D
       \frac{P_N(\lambda)e^{\lambda Q}}{\lambda-1}\,d\lambda.}
 \tag{7}
\]

The first term is essential. It is not assigned zero or absorbed into an error.

The source budget on the smaller domain gives \(\sup|P_N(\lambda)|\le e^{11/6}\). Moreover

\[
 \operatorname{dist}(1,D)\ge
 \eta_t:=\frac{A_t-1}{|g_1^0|}>0.
\]

Since the real part of \(\lambda Q\) is affine along \(D\), (7) proves the all-(Q) bound

\[
 |\mathcal K_N(Q)|\le e^{11/6}
 \left[e^{\operatorname{Re}Q}
 +\frac{|D|}{2\pi\eta_t}
 e^{\max\{\operatorname{Re}(\lambda_-Q),
                  \operatorname{Re}(\lambda_+Q)\}}\right].
 \tag{8}
\]

This is where the two marker segments are completed before the gauge modulus is taken.

## The retained residue wedge

Write \(Q=X+iY\). The residue in (7) is dominated by at least one endpoint outside the open wedge

\[
 \mathcal W_t=
 \left\{X>0:\quad
 \frac{L-1}{\beta_t}X<Y<\frac{1-\alpha_t}{d}X\right\}.
 \tag{9}
\]

Indeed, simultaneous strict domination of both endpoints by the residue is precisely

\[
 \operatorname{Re}[(\lambda_--1)Q]<0,\qquad
 \operatorname{Re}[(\lambda_+-1)Q]<0.
\]

These inequalities give (9). The lower slope is strictly less than the upper slope because \(A_t>1\). No solution with \(X\le0\) occurs. Define the original-gauge masks

\[
 \mathcal S_N=\{U:Q_N(U)\notin\mathcal W_t\},\qquad
 \mathcal W_N=\{U:Q_N(U)\in\mathcal W_t\}.
 \tag{10}
\]

They are center invariant and retain every odd source mode. Boundary points may be assigned to \(\mathcal S_N\). On this whole set, (8) gives

\[
 \boxed{
 |\mathcal K_N(Q_N(U))|
 \le C_t\left[
 e^{\operatorname{Re}(\lambda_-Q_N(U))}
 +e^{\operatorname{Re}(\lambda_+Q_N(U))}\right].}
 \tag{11}
\]

The estimate controls the completed kernel. It does not assert the same bound separately for its two path segments.

## Completed gauge deletion

Define the actual masked marker current

\[
 \mathcal J_N^{\mathcal S}
 =C_N\int_{\mathcal S_N}e^{E_{0,N}(U)}
                       \mathcal K_N(Q_N(U))dU.
 \tag{12}
\]

Both endpoint actions in (11) are complete marked physical actions. Their first comparison activity satisfies

\[
 \operatorname{Re}(\lambda_\pm g_1(r_N))
 \le1+\frac{121}{36}\delta_N,
 \tag{13}
\]

using \(|\lambda_\pm|<5/4\) and the established radial difference
\(|g_1(r)-g_1^0|\le(121/45)(1-r)\). Every higher mode is retained in the complete product bound

\[
 \prod_{m\ge2}(1-[\operatorname{Re}f_m^{(\lambda_\pm)}]_+)^{-1}
 \le e^3(r_N^4;r_N^4)_\infty^{-1}.
 \tag{14}
\]

Clip only the first positive Haar comparison activity at \(1-N^{-2}\). Its excess costs at most
\(\exp[(121/36)\delta_NN^2+1]\), and its comparison product contributes \(N^2\). The full resonant product has logarithm at most \(\pi^2/(24\delta_N)\), while \(|C_N|\le\exp[\delta_N^{-1}+8/15]\). Equations (11)–(14) therefore give the explicit complete bound

\[
 \boxed{
 |\mathcal J_N^{\mathcal S}|
 \le K_tN^2
 \exp\left[
 \frac{121}{36}\delta_NN^2
 +\left(1+\frac{\pi^2}{24}\right)\delta_N^{-1}\right],}
 \tag{15}
\]

with \(K_t\) independent of rank. Thus this entire signed marker/gauge current has zero added-one quadratic pressure.

The same mask gives an actual controlled contribution at the physical marker:

\[
 I_N^{\mathcal S}
 =e^{-\sum_mf_m/m}
   \int_{\mathcal S_N}e^{E_{0,N}(U)+Q_N(U)}dU.
 \tag{16}
\]

By definition of \(\mathcal S_N\), the modulus of its physical exponential is dominated by the sum of the two endpoint exponentials. The original singlet factor is uniformly bounded. Hence (15), with a harmless change of its constant, also proves

\[
 \boxed{
 \lim_NN^{-2}\log(1+|I_N^{\mathcal S}|)=0.}
 \tag{17}
\]

This is a masked contribution to the physical point, not a pressure estimate for the full index. The mask depends on the fixed fugacity slice; no four-charge coefficient claim follows from it.

## A physical profile with exponential marker cancellation

The deletion is nonempty even with a macroscopic first trace and the original unstable first source. An explicit example also evaluates cancellation between the two marker segments themselves.

Let \(u_5=t^5\), \(s=\sqrt2\), and \(D_5=(1+u_5^2+su_5)^2\). At the boundary root, write

\[
 g_5^0=c_t-is_t,
\]
\[
 c_t=\frac{2u_5+4u_5^2+(4s-2)u_5^3+2u_5^4}{D_5}>0,
\]
\[
 s_t=\frac{(2s-2)u_5+(6-4s)u_5^2+(2s-2)u_5^3}{D_5}.
 \tag{18}
\]

These are the actual fifth Adams coefficients: \(x^5=i\), \(u^5=v^5=it^5\), and \(p^5=q^5=-t^5e^{-i\pi/4}\). Since \(u_5\le1/1024\), elementary bounds give

\[
 \frac34t^5<s_t<2t^5.
 \tag{19}
\]

For example, \(D_5<101/100\), the first numerator term exceeds \((4/5)u_5\), and the full numerator is below \(2u_5\).

Choose

\[
 \varepsilon_t^2=\frac{s_t}{72B_t},\qquad
 d\rho_t(\theta)=
 \frac{1+2\varepsilon_t\cos\theta+\tfrac12\cos5\theta}{2\pi}\,d\theta.
 \tag{20}
\]

The density is strictly positive. In fact,
\(1/1000<\varepsilon_t<1/100\), so its numerator exceeds \(12/25\). Its only nonzero positive Fourier moments are

\[
 \rho_1=\varepsilon_t,\qquad \rho_5=\frac14.
 \tag{21}
\]

Quantile-sampled diagonal unitary matrices give a sequence \(U_N\) with this limiting empirical measure. A common rotation imposes determinant one without changing any \(|P_m|^2\). Complete uniform summability of \(g_m/m\) gives

\[
 \frac{Q_N(U_N)}{N^2}\longrightarrow q_t
 =g_1^0\varepsilon_t^2+\frac{g_5^0}{80},
\]
\[
 \operatorname{Re}q_t=
 \frac{A_ts_t}{72B_t}+\frac{c_t}{80}>0,
 \qquad
 \operatorname{Im}q_t=\frac{s_t}{720}>0.
 \tag{22}
\]

No finite-rank moment is set to zero in this limit. All omitted limiting moments vanish by the explicit smooth profile, and the full summable tail justifies passing to (22).

The phase lies strictly below the residue wedge:

\[
 \frac{\operatorname{Im}q_t}{\operatorname{Re}q_t}
 <\frac{B_t}{10A_t}
 <\frac12\frac{L-1}{\beta_t}.
 \tag{23}
\]

The last inequality follows from \(A_t<5/3\). Thus \(U_N\in\mathcal S_N\) eventually, and

\[
 \operatorname{Re}(\lambda_-q_t)
 <\operatorname{Re}q_t
 <\operatorname{Re}(\lambda_+q_t)
 <\operatorname{Re}(\lambda_cq_t).
 \tag{24}
\]

Let \(\mathcal K_{N,\mathrm B}\) and \(\mathcal K_{N,\mathrm R}\) denote the two separate integrals in (5). Their common endpoint amplitude is nonzero, because \(P_N(\lambda_c)\) is nonzero uniformly on the marker domain. Endpoint integration by parts, with \(Q_N=N^2q_t+o(N^2)\), gives

\[
 \mathcal K_{N,\mathrm B}(Q_N)
 \sim\frac{P_N(\lambda_c)e^{\lambda_cQ_N}}
              {2\pi iQ_N(\lambda_c-1)},\qquad
 \mathcal K_{N,\mathrm R}(Q_N)
 \sim-\frac{P_N(\lambda_c)e^{\lambda_cQ_N}}
              {2\pi iQ_N(\lambda_c-1)}.
 \tag{25}
\]

The exact combined identity (7), including its residue, instead has its leading endpoint at \(\lambda_+\), by (24). Therefore

\[
 \lim_NN^{-2}\log|\mathcal K_{N,\mathrm B}(Q_N)|
 =\lim_NN^{-2}\log|\mathcal K_{N,\mathrm R}(Q_N)|
 =\operatorname{Re}(\lambda_cq_t),
\]
\[
 \lim_NN^{-2}\log|\mathcal K_N(Q_N)|
 =\operatorname{Re}(\lambda_+q_t).
 \tag{26}
\]

In particular the actual two marker segments cancel by the strictly positive quadratic rate

\[
 \boxed{
 \Delta_t=(\beta_t+d)\operatorname{Im}q_t
 =\frac{(\beta_t+d)s_t}{720}
 >\frac{t^5}{19200}>0,}
\]
\[
 \lim_NN^{-2}\log\left|
 1+\frac{\mathcal K_{N,\mathrm R}(Q_N)}
          {\mathcal K_{N,\mathrm B}(Q_N)}\right|
 =-\Delta_t.
 \tag{27}
\]

This evaluates marker-boundary cancellation on a physical gauge sequence, rather than inferring it from a contour sketch. It is not a signed index lower bound.

The example has \(\rho_1\ne0\), and its first-mode real energy is
\((A_t-1)\varepsilon_t^2>0\). It also exceeds the old small-gauge-moment threshold already through its first mode: \(|h_1^0|\varepsilon_t^2>1/220800>1/7680000\). Its full real energy is nevertheless negative because of its fifth moment. Thus the example is beyond a zero-first-moment or small-moment deletion, but it does not demonstrate removal of a positive full-energy saddle.

## Relation to the exact high return

Let \(\mathscr R_{N,J_N}^{(\lambda)}\) be the parent's actual high-return functional, with \(J_N=\lfloor N\delta_N/40\rfloor\). The already proved uniform deletion gives

\[
 H_N(\lambda)=1+\mathscr R_{N,J_N}^{(\lambda)}
 +O(\delta_N^{-1}e^{-N\delta_N/4})
 \quad(\lambda\in\Omega_*).
 \tag{28}
\]

Since \(\Gamma\) stays a fixed positive distance from one, (28) implies

\[
 \mathcal J_N^{\rm rem}-\mathcal J_N^H=O_t(1).
 \tag{29}
\]

This comparison is made before the gauge mask is inserted. Splitting (6) into \(\mathcal S_N\) and \(\mathcal W_N\), and using (15), proves that the original full physical slice pressure is carried by

\[
 \boxed{
 \mathcal J_N^{\mathcal W}
 =C_N\int_{\mathcal W_N}e^{E_{0,N}(U)}
                         \mathcal K_N(Q_N(U))dU.}
 \tag{30}
\]

More precisely,

\[
 N^{-2}\log(1+|I_N^{(1)}|)
 -N^{-2}\log(1+|\mathcal J_N^{\mathcal W}|)
 \longrightarrow0.
 \tag{31}
\]

The complement in (30) is not evaluated. Inside its wedge the physical residue in (7) can exceed both endpoint exponentials, so the same estimate cannot delete it.

The gauge mask in (10) is not a mask on a Fredholm return order, a sheet assignment, or a nonresonant mismatch. Equation (29) does not establish a joint masked identity with any of those selections. The cylindric deletion and this original-gauge deletion therefore remain separate unless an exact bridge is supplied.

The completed progress is the actual signed cancellation (27) and the controlled original-gauge contribution (15)–(17). The complementary physical current remains essential. No full slice pressure cap, transverse phase theorem, or original coefficient-entropy conclusion is obtained.
