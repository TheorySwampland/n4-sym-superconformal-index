# Gauge stationarity, contact, and a complete contact-free debit

Date: 2026-10-28. Status: analytic necessary conditions and a legal deformation of the complete signed gauge integral. The universal entropy equality remains unresolved. The full entry, authoritative input, phase cover, charge contour, and zero-charge witness were read. No numerical scan or independent review was performed. Markdown follows the repository's `style-markdown` skill.

## Result

At transverse radius \(t=1/2\), write \(x=e^{i\theta}\) at the scalar boundary and impose \(q=xuv/p\). For a probability measure \(\rho\) on the eigenvalue circle, put \(z_m=\int e^{im\varphi}\,d\rho\), and use the complete energy and response

\[
\mathcal E(\theta,\rho)
=\sum_{m\ge1}\frac{\operatorname{Re}g_m}{m}|z_m|^2
-\sum_{m\ge1}\frac{1-\cos(m\theta)}m|z_m|^2,
\qquad g_m=f_m-x^m,
\tag{1}
\]
\[
\mathcal R(\theta,\rho)
=\operatorname{Re}\sum_{m\ge1}\frac{Dg_m}{m}|z_m|^2,
\qquad D=(u\partial_u,v\partial_v,p\partial_p).
\tag{2}
\]

The following conclusions retain the joint moments of one actual positive measure.

* Finite energy forces the atomic part of \(\rho\) to be invariant under translation by \(\theta\). At irrational \(\theta/(2\pi)\), there are no atoms. At a rational phase, all atoms occur in complete equal-weight translation orbits, and that invariant part is invisible to both (1) and (2).
* If the support has a fixed positive gap from its \(\pm\theta\) translates, complete gauge stationarity forces the analytic regular gauge force to vanish identically. Physical balance and joint Toeplitz positivity then imply
    \[
    \boxed{\text{contact-free stationarity}\ \Longrightarrow\quad
    \mathcal E<15/8.}
    \tag{3}
    \]
    At energy \(\mathcal E\ge15/8\), the squared regular force has a strictly positive minimum on every sector with a fixed contact gap, including the exact transverse charge-response constraint \(\mathcal R=(3,3,0)\).
* A smooth cutoff at scalar contacts yields an actual deformation of the entire finite-rank gauge cycle. Its complete Haar-plus-source action has the nonnegative debit
    \[
    \mathfrak d_N
    =\frac\kappa2\chi_{N,\delta}
       \frac{F_{g,N}^2}{1+F_{g,N}},
    \qquad
    F_{g,N}=\frac1N\sum_i v_{g,N,i}^2.
    \tag{4}
    \]
    Here \(\chi_{N,\delta}=1\) if every scalar contact is separated by at least \(\delta\), and is zero if any contact lies within \(\delta/2\). The positive step \(\kappa\) is rank independent. The full action error is \(O(1)\), the Jacobian costs \(\exp[O(N\log N)]\), and no scalar pole is crossed.

The finite-rank conclusion is

\[
\boxed{
|\mathcal I_N(X)|
\le e^{O_{t,\tau,\delta}(N\log(N+1))}
\int_{SU(N)}dU\,
\exp\{\operatorname{Re}S_N(U,X)-N^2\mathfrak d_N(U,X)\}.}
\tag{5}
\]

This is a signed contour estimate, not a postulated force penalty added to the original modulus functional. It supplies no uniform positive debit on configurations with scalar contacts. In particular, it does not remove the smooth zero-charge witness in [charge-residual-witness.md](charge-residual-witness.md), whose translated support overlaps itself.

## Scalar force identity

Let \(d\lambda=d\varphi/(2\pi)\), and define

\[
v_g(\varphi)
=-2\sum_{m\ge1}\operatorname{Im}g_m\,
\operatorname{Im}(e^{im\varphi}\overline{z_m}).
\tag{6}
\]

Because \(|g_m|\le C_t t^m\), this is real analytic on the circle, with an analytic continuation to every strip strictly narrower than \(|\operatorname{Im}\varphi|<|\log t|\). It is jointly continuous, in the uniform norm, in the physical phases and the weak topology of probability measures.

At a regulated scalar radius \(r<1\), the scalar part of the force is

\[
v_{\mathrm{sc},r}(\varphi)
=-2\sum_{m\ge1}r^m\sin(m\theta)
\operatorname{Im}(e^{im\varphi}\overline{z_m}).
\]

For the Poisson kernel

\[
P_r(s)=\frac{1-r^2}{1-2r\cos s+r^2}
=1+2\sum_{m\ge1}r^m\cos(ms),
\]

the exact identity is

\[
\boxed{
v_{\mathrm{sc},r}(\varphi)
=\frac12\left[(P_r*\rho)(\varphi+\theta)
                   -(P_r*\rho)(\varphi-\theta)\right].}
\tag{7}
\]

Thus, if \(d\rho=w\,d\lambda\) with \(w\in L^2(d\lambda)\), the complete Abel boundary force exists in \(L^2(d\lambda)\) and is

\[
\boxed{
v(\varphi)=\frac12\bigl[w(\varphi+\theta)-w(\varphi-\theta)\bigr]
+v_g(\varphi).}
\tag{8}
\]

This identity keeps the full scalar series; it does not approximate it by finitely many regular modes.

If \(w>0\) almost everywhere and \(\int v^2w\,d\lambda=0\), then \(v=0\) almost everywhere with respect to \(\lambda\). Fourier orthogonality yields

\[
(\operatorname{Im}f_m)z_m=0
\qquad(m\ge1).
\tag{9}
\]

Topological full support alone is not sufficient for this argument; the stated positive-almost-everywhere density assumption is essential. If instead \(w\ge a>0\), then

\[
\int v^2\,d\rho
\ge2a\sum_{m\ge1}(\operatorname{Im}f_m)^2|z_m|^2.
\tag{10}
\]

In particular, the [phase-cover bound](phase-cover.md) \(\mathcal E_1\le40/9\) and higher-mode budget \(T_0<3/8\) give

\[
\int v^2\,d\rho
\ge\frac{9a}{20}(\operatorname{Im}f_1)^2
        [\mathcal E-T_0]_+.
\tag{11}
\]

This is a statement about the complete force. It does not by itself prove a legal finite displacement at the scalar contacts of a full-support measure.

## Atomic restriction

Let \(T_\theta\rho\) denote translation of \(\rho\) by \(\theta\), and put

\[
\mu=\rho-T_\theta\rho.
\]

Its Fourier coefficients are \(\widehat\mu_m=(1-e^{im\theta})z_m\), and the nonnegative scalar cost in (1) is

\[
\sum_{m\ge1}\frac{1-\cos(m\theta)}m|z_m|^2
=\frac12\sum_{m\ge1}\frac{|\widehat\mu_m|^2}{m}.
\tag{12}
\]

If this sum is finite, \(\mu\) has no atom. Here is an elementary proof avoiding any regularity assumption on \(\rho\). For every finite signed measure \(\mu\),

\[
\lim_{M\to\infty}\frac1M\sum_{m=1}^{M}
|\widehat\mu_m|^2
=\sum_a|\mu(\{a\})|^2.
\tag{13}
\]

Indeed, insert the Fourier coefficients and use the bounded kernel
\(M^{-1}\sum_{m=1}^M e^{im(\varphi-\psi)}\). It tends to zero off the diagonal and to one on the diagonal, so dominated convergence against the product total-variation measure proves (13). If the right side were positive, partial summation would force \(\sum_{m\le M}|\widehat\mu_m|^2/m\) to grow like that positive constant times \(\log M\), contradicting (12).

The regular contribution to (1) is bounded, so \(\mathcal E> -\infty\) implies (12). Consequently

\[
\rho(\{a\})=\rho(\{a-\theta\})
\qquad\text{at every point }a.
\tag{14}
\]

For irrational \(\theta/(2\pi)\), an atom would generate infinitely many equal positive atoms, which is impossible. For \(\theta=2\pi a/d\) in lowest terms, its atomic component is a sum of equal-weight \(d\)-orbits.

More generally, any \(T_\theta\)-invariant component \(\nu\) has Fourier moments only at indices with \(x^m=1\). At those indices,

\[
f_m-1=0,\qquad g_m=0,\qquad Dg_m=0.
\tag{15}
\]

Thus if \(\rho=a\nu+(1-a)\widetilde\rho\), where \(\nu\) is invariant and has mass one, then

\[
\mathcal E(\rho)=(1-a)^2\mathcal E(\widetilde\rho),
\qquad
\mathcal R(\rho)=(1-a)^2\mathcal R(\widetilde\rho).
\tag{16}
\]

The complete energy and response cannot be generated by an invariant atomic measure alone.

## Contact-free stationarity

Say that a support \(S=\operatorname{supp}\rho\) has scalar contact gap \(\delta>0\) when

\[
\operatorname{dist}(\varphi-\psi\pm\theta,2\pi\mathbb Z)
\ge\delta
\qquad(\varphi,\psi\in S).
\tag{17}
\]

On a neighborhood of such a support, (7) tends uniformly to zero as \(r\uparrow1\). For example, if the two translated distances are at least \(\delta/2\),

\[
|v_{\mathrm{sc},r}|\le
\frac{1-r^2}{4r\sin^2(\delta/4)}.
\tag{18}
\]

Therefore the complete boundary force on \(S\) is precisely the analytic function \(v_g\). A finite-energy measure with (17) has no atoms: any nonzero invariant atomic component from (14) would create an exact scalar contact.

Suppose now that the complete force vanishes \(\rho\)-almost everywhere. The non-atomic measure gives infinitely many zeros of \(v_g\) with an accumulation point. Analyticity implies

\[
v_g\equiv0,
\qquad
(\operatorname{Im}g_m)z_m=0\quad(m\ge1).
\tag{19}
\]

This is stronger than a relation among a few independently optimized moments. It holds for one positive measure and therefore retains every Toeplitz positivity constraint.

Put \(\lambda=\operatorname{Re}(f_1-1)\). If \(\lambda\le3/2\), the complete phase-cover tail bound already gives \(\mathcal E\le3/2+T_0<15/8\). If \(\operatorname{Im}g_1\ne0\), then \(z_1=0\) and \(\mathcal E\le T_0\).

It remains to consider \(\lambda>3/2\) and \(\operatorname{Im}g_1=0\). The exact physical-balance lemmas in [balanced-force-phase.md](balanced-force-phase.md) prove

\[
\lambda<\frac{18}{5},
\qquad \operatorname{Im}g_2\ne0.
\]

These conclusions use the physical equal-radius balance, not arbitrary independent values of \(f_1,f_2\). Equation (19) therefore gives

\[
z_2=0.
\]

The \(3\times3\) Toeplitz moment matrix is then tridiagonal, with diagonal entries one and off-diagonal entries \(z_1,\overline{z_1}\). Its smallest eigenvalue is \(1-\sqrt2|z_1|\), so positivity forces

\[
|z_1|^2\le\frac12.
\tag{20}
\]

The second-mode energy vanishes with its moment, so the remaining positive tail starts at mode three. The function \(\Psi\) from the phase-cover proof gives

\[
\sum_{m\ge3}\frac{[\operatorname{Re}(f_m-1)]_+}{m}
\le\frac{33280}{3969}\sum_{m\ge3}\frac{4^{-m}}m
\le\frac{2080}{35721}<\frac3{50}.
\]

Combining this with the strict physical first-mode bound,

\[
\boxed{
\mathcal E<\frac95+\frac{2080}{35721}
<\frac{93}{50}<\frac{15}{8}.}
\tag{21}
\]

All three cases are strictly below the benchmark Cauchy threshold:

\[
6\log2+\max\{3/2+T_0,93/50\}
<6\log2+\frac{15}{8}
<\frac{243}{40}
<\frac{60759}{10000}
<\frac{\pi\sqrt{15}}2.
\tag{22}
\]

The elementary constants in the last comparison are recorded in the phase-cover proof. This proves (3), including the physically allowed locus \(\operatorname{Im}g_1=0\). No exceptional phase set remains in this contact-free stationarity statement.

## Compact force gap

Fix \(\delta>0\), and define the compact set of phase-measure pairs

\[
\mathcal K_\delta
=\{(\theta,\rho):\mathcal E\ge15/8,
\text{ scalar contact gap at least }\delta\},
\tag{23}
\]

If this set is nonempty, the constant

\[
\eta_\delta:=\min_{\mathcal K_\delta}\int v_g^2\,d\rho
\tag{24}
\]

is strictly positive. In particular,

\[
\boxed{\int v_g^2\,d\rho\ge\eta_\delta.}
\tag{25}
\]

An arbitrary closed transverse charge-response constraint, including \(\mathcal R=(3,3,0)\) or a fixed tolerance about it, can be added to \(\mathcal K_\delta\).

To prove the statement, the phase torus and probability-measure space are compact. The support condition (17) is closed: it is equivalent to zero integral of a fixed nonnegative continuous bump supported on the forbidden translated-distance region. The energy is upper semicontinuous, because its regular part is continuous and its scalar cost is the increasing limit of continuous finite sums. Hence \(\{\mathcal E\ge15/8\}\) is closed. The force functional \(\int v_g^2d\rho\) is continuous by its uniformly convergent analytic series. It therefore attains its minimum on \(\mathcal K_\delta\). A zero minimum contradicts (3). If the set is empty, the exclusion is already complete.

This gives an analytic, strictly positive constant without optimizing the original modulus functional or scanning phase samples. The constant has not been evaluated numerically.

The same force gap transfers to sufficiently large regulated empirical configurations subject to the exact finite-rank contact gap. Indeed, the regular force converges uniformly as \(r_N\uparrow1\), while for every weakly convergent sequence of measures and phases,

\[
\limsup_N\mathcal E_{t,r_N}(\theta_N,\rho_N)
\le\mathcal E_t(\theta,\rho).
\tag{26}
\]

For (26), retain any finite part of the negative scalar sum, use finite-mode convergence, and then let that finite cutoff increase. A violating sequence would contradict compactness and (25). Thus, on the corresponding finite-rank sector with regulated energy at least \(15/8\), eventually \(F_{g,N}\ge\eta_\delta/2\).

This transfer is conditional on the contact gap of the actual configuration. Weak convergence to a contact-free measure does not prohibit a vanishing number of exceptional contact pairs.

## Complete finite-rank graph

The remaining proof establishes (5). It works for any fixed \(0<t<1\), not only \(t=1/2\). Put

\[
n=N^2,\quad r_N=e^{-\tau/n},\quad
|u|=|v|=|p|=t,\quad |q|=r_Nt,
\qquad D_t=\frac6{(1-t)^2}.
\]

Use the uniform regular-source bounds

\[
|g_m|\le2D_t t^m,
\quad
V=\frac{4D_t t}{1-t},
\quad
L=\frac{4D_t t}{(1-t)^2}.
\tag{27}
\]

For an eigenvalue configuration \(\varphi=(\varphi_1,\ldots,\varphi_N)\), define

\[
z_m=\frac1N\sum_j e^{im\varphi_j},
\quad
v_i=-2\sum_{m\ge1}\operatorname{Im}g_m
\operatorname{Im}(e^{im\varphi_i}\overline{z_m}),
\quad
F=\frac1N\sum_i v_i^2.
\tag{28}
\]

Then

\[
\sum_i v_i=0,\qquad \|v\|_\infty\le V,
\qquad |v_i-v_j|\le L\,\operatorname{dist}(\varphi_i-\varphi_j,2\pi\mathbb Z),
\qquad \|D_\varphi v\|_2\le2L.
\tag{29}
\]

The Lipschitz estimate compares the same analytic function (6) at two eigenangles, with the common moments held fixed. For the matrix derivative, direct differentiation gives a real symmetric matrix whose absolute row sums are at most \(2L\).

Choose a smooth even periodic function \(c_\delta\in[0,1]\) that is zero at circle distance at most \(\delta/2\), one at distance at least \(\delta\), and has derivative bounded by \(C_{\rm cut}/\delta\), where \(C_{\rm cut}\) is a fixed constant. Set

\[
\chi=\chi_{N,\delta}(\varphi,\theta)
=\prod_{i,j}c_\delta(\theta+\varphi_i-\varphi_j).
\tag{30}
\]

If \(\chi>0\), every translated scalar pair has distance greater than \(\delta/2\). If every such distance is at least \(\delta\), then \(\chi=1\). The diagonal factors are harmless and turn the graph off automatically if the scalar phase itself lies in the contact collar.

Define

\[
T=\sqrt t,\qquad c=\sin^2(\delta/4),
\]
\[
C_\delta=
\frac{\pi^2L^2}{8}
+\frac{4D_tV^2T}{(1-T)^2}
+\frac{V^2}{2c},
\qquad
0<\kappa\le
\min\left\{\frac{|\log t|}{4V},\frac1{2C_\delta}\right\}.
\tag{31}
\]

The graph and its homotopy are

\[
a=\frac{\kappa F}{1+F},\qquad
h_i=a\chi v_i,
\qquad
\zeta_i(s)=\varphi_i+i s h_i,
\quad0\le s\le1.
\tag{32}
\]

The vector \(h\) is evaluated on the original torus and held fixed during this straight homotopy.

The construction is smooth, periodic, permutation equivariant, and invariant under common angle translation. Also \(\sum_i h_i=0\), so it preserves SU exactly. The regular source is holomorphic throughout the homotopy because

\[
t e^{|h_i-h_j|}\le t e^{2\kappa V}\le\sqrt t<1.
\tag{33}
\]

A scalar pole would require both

\[
\theta+\varphi_i-\varphi_j=0\pmod{2\pi},
\qquad r_N e^{-s(h_i-h_j)}=1.
\]

If the first condition holds, \(\chi=0\), hence every \(h_i=0\), and the second condition fails since \(r_N<1\). Thus no scalar pole crosses the complete cycle. Haar zeros are not poles.

The exact scalar factor is understood as its finite product

\[
\exp\left[\sum_{m\ge1}\frac{x^m}{m}
(\operatorname{Tr}U^m\operatorname{Tr}U^{-m}-1)\right]
=(1-x)\prod_{i,j}(1-xe^{i(\varphi_i-\varphi_j)})^{-1}.
\tag{34}
\]

This product provides the analytic continuation along (32), even when an individual deformed ratio leaves the scalar power-series chamber. The complete regular source remains absolutely convergent by (33). Holomorphic deformation of the full Weyl cycle therefore preserves the original signed integral, with no residue or restricted-sector boundary term.

## Complete action decrease

Write \(A_N(s)\) for the logarithmic modulus of the full holomorphic Weyl integrand on (32), including the scalar product, regular source, Haar factor, and the SU subtraction. The latter subtraction is gauge independent and hence cancels in the difference \(A_N(1)-A_N(0)\).

The regular first variation is exactly

\[
A'_{g,N}(0)=-n a\chi F.
\tag{35}
\]

The Haar first real variation is zero. For the scalar part, (7) and \(\chi>0\) give

\[
|v_{\mathrm{sc},r_N,i}|\le\frac{\sinh(\tau/n)}{2c}.
\]

Therefore, for every \(N\ge2\),

\[
|A'_{\mathrm{sc},N}(0)|
\le n a\chi V\frac{\sinh(\tau/n)}{2c}
\le C_0,
\qquad
C_0=\frac{\tau\kappa V\cosh(\tau/4)}{2c}.
\tag{36}
\]

If \(\chi=0\), the entire variation is zero and the same bound holds.

All second-order costs have explicit rank-uniform bounds. For the Haar pair with real angle difference \(d\) and displacement difference \(H=h_i-h_j\),

\[
\frac{d^2}{ds^2}
\log\left|4\sin^2\frac{d+i sH}{2}\right|
=\frac{H^2}{2}\operatorname{Re}
\csc^2\frac{d+i sH}{2}.
\]

Its absolute value is at most \(H^2/[2\sin^2(d/2)]\). By (29), \(|H|\le a\chi L\pi|\sin(d/2)|\). Summing over pairs and including the Taylor factor \(1/2\) gives the Haar remainder

\[
\frac{\pi^2L^2}{8}\,n a^2\chi^2.
\tag{37}
\]

The inequality extends to coincident angles by continuity, since their displacement difference also vanishes.

For the regular source, differentiating its absolutely convergent pair series twice gives

\[
|A''_{g,N}(s)|
\le4n a^2\chi^2V^2
\sum_{m\ge1}m|g_m|e^{2\kappa Vm}
\le\frac{8D_tV^2T}{(1-T)^2}\,n a^2\chi^2.
\tag{38}
\]

For a scalar pair, write \(R>0\) for its current radial modulus and \(\gamma\) for its unchanged argument. When \(\chi>0\), \(\operatorname{dist}(\gamma,2\pi\mathbb Z)>\delta/2\), and

\[
\frac{R}{|1-Re^{i\gamma}|^2}
\le\frac1{4\sin^2(\gamma/2)}\le\frac1{4c}.
\]

Thus its logarithmic second derivative has absolute value at most \(H^2/(4c)\). Summing over all ordered pairs, using \(|H|\le2a\chi V\), and including the Taylor factor gives the scalar remainder

\[
\frac{V^2}{2c}\,n a^2\chi^2.
\tag{39}
\]

Combining (35)–(39), with the definition (31),

\[
\begin{aligned}
A_N(1)-A_N(0)
&\le -n a\chi F+n C_\delta a^2\chi^2+C_0\\
&\le-\frac{n\kappa}{2}\chi\frac{F^2}{1+F}+C_0.
\end{aligned}
\tag{40}
\]

The adaptive scalar factor \(a=\kappa F/(1+F)\) is important: it makes the quadratic remainder subordinate to the linear decrease even when the regular force is small. No unproved uniform force lower bound is used in (40).

## Jacobian and original coefficient

The cutoff obeys

\[
\|\nabla_\varphi\chi\|_2
\le\frac{2C_{\rm cut}N^{3/2}}\delta.
\]

Equations (28)–(29) also give

\[
\|\nabla_\varphi F\|_2\le\frac{4LV}{\sqrt N},
\qquad
\|\nabla_\varphi a\|_2\le\frac{4\kappa LV}{\sqrt N}.
\]

Hence

\[
\|D_\varphi h\|_2
\le2\kappa L+4\kappa LV^2
+\frac{2\kappa C_{\rm cut}VN^2}{\delta},
\]
\[
|\det(I+iD_\varphi h)|
\le(1+\|D_\varphi h\|_2)^N
=\exp[O_{t,\delta}(N\log(N+1))].
\tag{41}
\]

The center direction is unchanged, so the same estimate applies to the SU quotient. The graph has the original real angle vector as its real part. A lower Jacobian bound is unnecessary for the whole-cycle equality and the upper estimate.

Taking absolute values only after this homologous deformation, using (40)–(41), proves (5). The graph may depend on the physical fugacity phases: the argument is applied separately to the complete gauge cycle at each fixed fugacity. It therefore also applies inside any previously fixed Cauchy phase region, including the retained region of [phase-cover.md](phase-cover.md), without deforming that region's fugacity boundary.

Applying the original Cauchy monomial weight and the same complete Haar smoothing used in [contour-flow.md](contour-flow.md) gives, for a retained phase domain \(\mathcal A\),

\[
|d_N^{\mathcal A}(a)|
\le e^{O(N\log(N+1))}
r_N^{-a_1}t^{-(a_2+a_3+a_4)}
\exp\left\{
n\sup_{\substack{\theta\in\mathcal A\\
                  \rho_N\text{ an empirical }N\text{-point measure}}}
\left[\mathcal E_{t,r_N}(\theta,\rho_N)
-\mathfrak d_N(\theta,\rho_N)\right]\right\}.
\tag{42}
\]

All modes and the full SU factor are retained. The cutoff depends on the actual particle configuration, so it must not be replaced by a weak-limit support condition in (42).

On the finite-rank sector described after (26), \(\chi=1\) and eventually \(F\ge\eta_\delta/2\). Its action debit is then at least

\[
\frac\kappa2\,
\frac{(\eta_\delta/2)^2}{1+\eta_\delta/2}>0.
\tag{43}
\]

This is a globally justified positive reduction on that sector. Its size has not been shown sufficient to lower the maximum retained pressure to the gravitational value.

## Remaining region

There are two distinct unresolved cases. A potentially large configuration can contain scalar contacts, or can have a positive force debit whose size is too small to bridge the entropy gap. The exact charge constraint \(\mathcal R=(3,3,0)\) can be imposed throughout the compact arguments, but it does not remove these cases automatically.

The all-pair cutoff in (30) is deliberately explicit: even a small number of microscopic contacts can turn it off. The separate contact-action analysis studies repaired graphs that continue moving away from those contacts; it cannot be replaced by (43). Conversely, a nonzero complete force for a smooth density does not guarantee a nonzero feasible graph displacement when scalar contacts constrain the contour.

The contribution here is the complete signed inequality (5), together with the atom theorem and the global contact-free stationarity exclusion. It does not optimize the previously obstructed modulus estimator, assert noncancellation, or establish the benchmark entropy.
