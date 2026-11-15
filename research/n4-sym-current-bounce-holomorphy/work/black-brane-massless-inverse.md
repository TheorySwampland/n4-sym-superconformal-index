# Static massless inverse on the thermal black brane

The actual homogeneous black-brane boundary problem has a bounded linear inverse once the boundary metric, coupling, and temperature are fixed. This removes a specific massless ambiguity left open by the [bounded massive-field theorem](string-massive-local-module.md): a local Ricci source does not determine the thermal Weyl data, but horizon regularity and boundary data do determine the static isotropic response in the sector below. The estimate uses the entire exterior, rather than a cutoff tangent-space extension.

The result is a linear Einstein and massless-scalar theorem for decaying compatible sources. It neither constructs the complete finite-coupling IIB source nor controls current fluctuations at complex frequency. The [massless compatibility calculation](string-massless-compatibility.md) explains why the source conservation and global boundary conditions cannot be omitted.

## Geometric convention and source

Set the AdS radius and unperturbed horizon radius to one. The Euclidean background is

\[
ds_0^2=f_0(r)d\tau^2+\frac{dr^2}{f_0(r)}+r^2d\mathbf x^2,
\qquad f_0=r^2-r^{-2},\qquad r\geq1,
\qquad \tau\sim\tau+\pi.
\tag{1}
\]

Use areal radius for a static translation-invariant, spatially isotropic perturbation:

\[
ds^2=f(r)e^{-2\chi(r)}d\tau^2+\frac{dr^2}{f(r)}+r^2d\mathbf x^2,
\qquad f(r)=r^2-\frac{m(r)}{r^2},
\]

\[
m=1+\epsilon m_1+O(\epsilon^2),
\qquad\chi=\epsilon\chi_1+O(\epsilon^2),
\qquad r_h=1+\epsilon a+O(\epsilon^2).
\tag{2}
\]

The effective source convention is

\[
G_A{}^B-6\delta_A{}^B
=\epsilon\,\operatorname{diag}(S_\tau,S_r,S_x,S_x,S_x)_A{}^B
+O(\epsilon^2).
\tag{3}
\]

The source in (3) is evaluated on the background. It must be conserved there. In these components the condition is

\[
S_r'+\frac{f_0'}{2f_0}(S_r-S_\tau)
+\frac3r(S_r-S_x)=0.
\tag{4}
\]

Smooth rotationally invariant tensors at the Euclidean tip have \(S_\tau-S_r=O(r-1)\). Accordingly define the regular source variable

\[
q(r)=\frac{S_\tau(r)-S_r(r)}{f_0(r)}.
\tag{5}
\]

Assume \(S_\tau,q\) are smooth through \(r=1\), have the weighted bounds specified below, and obey (4) with \(S_x\). These are hypotheses on the complete source. They do not follow from prescribing an arbitrary off-shell collection of massless fields.

## Exact radial integration

For the metric (2), direct computation of the Einstein tensor gives the exact identities

\[
G_\tau{}^\tau-6=-\frac{3m'}{2r^3},
\qquad
G_r{}^r-G_\tau{}^\tau=-\frac{3f\chi'}r.
\tag{6}
\]

Thus the linear equations reduce to

\[
m_1'=-\frac23r^3S_\tau,
\qquad\chi_1'=\frac r3q.
\tag{7}
\]

Fixing the boundary time normalization imposes \(\chi_1(\infty)=0\), while the horizon equation \(f(r_h)=0\) requires \(m_1(1)=4a\). Therefore

\[
\boxed{
\chi_1(r)=-\frac13\int_r^\infty s q(s)\,ds,
\qquad
m_1(r)=4a-\frac23\int_1^r s^3S_\tau(s)\,ds.}
\tag{8}
\]

The remaining spatial Einstein equation follows from the linear Bianchi identity and (4). In particular, solving only the two equations (7) with a nonconserved source would not solve (3).

The Hawking temperature, measured in the fixed boundary time coordinate, is \(T=e^{-\chi(r_h)}f'(r_h)/(4\pi)\). Expanding (2) gives

\[
\frac{\delta T}{T_0}
=a+\frac16S_\tau(1)-\chi_1(1),
\qquad T_0=\pi^{-1}.
\tag{9}
\]

Consequently fixed temperature determines the integration constant:

\[
\boxed{a=\chi_1(1)-\frac16S_\tau(1).}
\tag{10}
\]

Equations (8) and (10) give the unique solution in this gauge and source class. For zero source, \(\chi_1=0\), and the homogeneous mass shift has \(\delta T/T_0=a\); fixing the temperature sets it to zero. The conclusion uses both boundary clock normalization and temperature. Allowing either to vary would retain a corresponding homogeneous freedom.

## Weighted bound and smooth horizon

For \(p>4\), set

\[
\mathcal A_p
=\sup_{r\geq1}r^p|S_\tau(r)|
+\sup_{r\geq1}r^{p+2}|q(r)|.
\tag{11}
\]

The integrals in (8) immediately yield

\[
|\chi_1(r)|\leq\frac{\mathcal A_p}{3p}r^{-p},
\qquad
|a|\leq\mathcal A_p\left(\frac1{3p}+\frac16\right),
\]

\[
m_\infty:=\lim_{r\to\infty}m_1(r)
=4a-\frac23\int_1^\infty s^3S_\tau(s)\,ds,
\qquad |m_\infty|\leq C_p\mathcal A_p.
\tag{12}
\]

More precisely,

\[
\left|m_1(r)-m_\infty\right|
\leq\frac{2\mathcal A_p}{3(p-4)}r^{4-p},
\qquad
\frac{\delta f(r)}{r^2}
=-m_\infty r^{-4}+O(\mathcal A_p r^{-p}).
\tag{13}
\]

The leading normalizable metric coefficient is selected by a global source integral and (10); it is not inferred from a local flux equation.

The ratio \(\delta f/f_0\) in areal coordinates may diverge at the old horizon when \(a\neq0\). This is a coordinate effect from moving the tip. Choose a fixed smooth function \(\zeta\), equal to one near \(r=1\) and zero for \(r\geq2\), and pull the perturbed metric back by

\[
r_{\rm old}=r+\epsilon a\zeta(r).
\tag{14}
\]

Its pulled-back lapse perturbation is

\[
\delta f_{\rm lock}(r)
=-\frac{m_1(r)}{r^2}+a\zeta(r)f_0'(r).
\tag{15}
\]

It vanishes at \(r=1\). Differentiating there, using \(m_1(1)=4a\), \(m_1'(1)=-2S_\tau(1)/3\), and \(f_0''(1)=-4\), proves

\[
\lim_{r\downarrow1}\frac{\delta f_{\rm lock}}{f_0}
=a+\frac16S_\tau(1)=\chi_1(1).
\tag{16}
\]

The relative time and radial metric perturbations at the tip are respectively \(\delta f_{\rm lock}/f_0-2\chi_1\) and \(2a\zeta'-\delta f_{\rm lock}/f_0\). Both tend to \(-\chi_1(1)\). The spatial relative perturbation is \(2a\zeta/r\). Thus the time-radial plane has one common smooth conformal factor at its origin and no conical defect at the fixed period \(\pi\).

For smooth source data, all these components are smooth functions of the squared polar distance. Equations (8), (15), and division by the simple zero of \(f_0\) give a uniform bound \(C_p\mathcal A_p\) on their relative sizes. Corresponding fixed-order weighted derivative bounds follow from the same integrals when the source derivatives are included in (11). This estimate concerns the horizon-fixed tensor, not singular areal-coordinate component ratios.

## Massless scalar with fixed boundary coupling

For a homogeneous scalar perturbation with source \(J\), impose a fixed boundary value and smooth tip:

\[
\frac1{r^3}\big(r^3f_0\phi'\big)'=J(r),
\qquad\phi(\infty)=0,
\qquad\lim_{r\downarrow1}r^3f_0\phi'(r)=0.
\tag{17}
\]

The last condition excludes the logarithmically singular homogeneous solution. Two integrations give

\[
\boxed{
\phi(r)=-\int_r^\infty\frac{du}{u^3f_0(u)}
\int_1^u s^3J(s)\,ds
=\frac14\int_1^\infty s^3J(s)
\log\big(1-\max(r,s)^{-4}\big)\,ds.}
\tag{18}
\]

The logarithmic kernel at \(r=s=1\) is integrable. For \(|J(r)|\leq\mathcal J_p r^{-p}\), \(p>4\), it gives the sharp positive-kernel bound

\[
\boxed{
\|\phi\|_\infty
\leq\mathcal J_p\,
\frac{\psi(p/4)+\gamma_E}{4(p-4)}.}
\tag{19}
\]

Here \(\psi\) is the digamma function. To derive the constant, set \(t=s^{-4}\) in the absolute kernel at \(r=1\) and use
\(\int_0^1t^{a-1}[-\log(1-t)]dt=[\psi(a+1)+\gamma_E]/a\), with \(a=p/4-1>0\). The kernel decreases in absolute value with \(r\), so this controls the whole exterior. The flux formula in (18) also gives \(\phi'(1)=J(1)/4\), establishing smoothness at the cigar tip for smooth \(J\).

Writing \(M_J=\int_1^\infty s^3J(s)ds\), the boundary asymptotic is

\[
\phi(r)=\frac{M_J}{4}\log(1-r^{-4})+O(\mathcal J_p r^{-p}).
\tag{20}
\]

Keeping the logarithm in (20) retains its subleading normalizable powers when \(p>8\). The constant homogeneous solution changes the boundary coupling and is excluded. Together with the excluded tip logarithm, this proves uniqueness.

## Actual leading dilaton source

The source class above contains known IIB background data. In the conventional leading correction \(\gamma=\zeta(3)\alpha'^3/8\) at unit AdS radius, the dilaton action contains \(-\tfrac12(\partial\Phi)^2+\gamma e^{-3\Phi/2}W\). On the unperturbed unit-horizon black brane, \(W=180r^{-16}\). Thus the linear dilaton equation has

\[
J(r)=270\gamma r^{-16}.
\tag{21}
\]

These action and background formulas are given in [Csáki–Ooguri–Oz–Terning, equations (4.3)–(4.4)](https://arxiv.org/html/hep-th/9806021#S4), using the Gubser–Klebanov–Tseytlin background. Substitution into (18) reproduces their known solution:

\[
\boxed{
\Phi(r)=-\frac{45\gamma}{8}
\left(r^{-4}+\frac12r^{-8}+\frac13r^{-12}\right).}
\tag{22}
\]

Indeed \(r^3f_0\Phi'=\tfrac{45\gamma}{2}(1-r^{-12})\), whose derivative divided by \(r^3\) is (21). Equation (19) is saturated in absolute value at the horizon for this one-sign source, yielding \(\|\Phi\|_\infty=165|\gamma|/16\). The metric correction acts on the constant zeroth-order dilaton trivially, so using the unperturbed scalar operator is consistent at this order. The known correction is a physical check of the inverse and its sign; it is not a new resummation or finite-coupling existence theorem.

## Remaining physical input

For the static invariant Einstein-scalar sector, the preceding bounds replace an unspecified massless inverse by explicit bounded operators with the physical boundary and horizon conditions. They also show how the thermal Weyl/state parameter is fixed globally. They do not give exponential locality for massless matching sources, nor do they contradict the annular response in the compatibility note.

To use this result after massive string-field elimination, one still needs the complete reduced source, its gauge identities, its decay and smoothness in this geometry, and all other retained IIB fields and constraints. A nonlinear construction would additionally need source-map estimates without derivative loss in a common function space. None follows merely from the bounded flat massive module. Finally, a static background inverse does not provide the all-frequency current source norm or the transported retarded-germ continuation required by the bounce proposition. That proposition remains undecided.

The exact Einstein identities (6) and the leading IIB dilaton equation (21)–(22) were checked symbolically using `uv run --no-project --with sympy python`. The weighted bounds follow from the displayed integrals. No separately commissioned independent review was performed.
