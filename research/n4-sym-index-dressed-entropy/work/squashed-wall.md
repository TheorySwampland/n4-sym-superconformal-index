# Squashed wall duality

Date: 2026-10-17. The mixed chiral hyperbolic duality extends to complex squashing near one with an exact contact polynomial, exact trace projection, and cancellation of every rank-enhanced quadratic mass coefficient after light extraction. The uninserted overfilled completion vanishes for either period choice. A continued magnetic contour gives a uniform bound after retaining its explicit bridge action.

That bridge action is proportional to the magnetic rank, whereas the full compact assembly needs a sharper allowance proportional to the number of light flavors. The final section proves this sharper estimate for the uninserted completed hyperbolic core: rectangular pole packets have rank one per flavor, and a joint axis-denominator estimate controls their remaining finite pole masks. The full electric elliptic insertion and the actual compact endpoint assembly remain separate obligations.

## Parameter and physical rank

Set
\[
\omega_1=ib,\qquad \omega_2=i/b,\qquad
\omega=\frac{\omega_1+\omega_2}{2},\qquad
\zeta_b=\exp\frac{\pi i(b^2+b^{-2})}{24}.
\tag{1}
\]
The branch of \(b\) lies in a fixed neighborhood of one. In particular \(\omega_1\omega_2=-1\). Write \(\Gamma_b(z)=\Gamma_h(z;\omega_1,\omega_2)\), with
\[
\Gamma_b(z)\Gamma_b(2\omega-z)=1,
\qquad
\Gamma_b(z+\omega_j)
=2\sin\frac{\pi z}{\omega_{3-j}}\,\Gamma_b(z).
\tag{2}
\]
Its poles are at \(-r\omega_1-t\omega_2\), \(r,t\ge0\), and its zeros are at \(2\omega+r\omega_1+t\omega_2\), with multiplicities at coincident lattice points.

Let \(p,q\) be the numbers of fundamental and antifundamental light flavors, and put
\[
f=p+q,\qquad \chi=p-q,\qquad
M=K+\frac f2\in\mathbb Z,\qquad H=M-n.
\tag{3}
\]
The strict chiral regime considered here is
\[
K>\frac{|\chi|}{2}
\quad\Longleftrightarrow\quad M>\max(p,q).
\tag{4}
\]
In the conditional index core, with \(h\) external coordinates, \(v\) individually crossed heavy flavor walls, and \(r\) released core coordinates,
\[
n=N-h-r,\qquad M=N-v,\qquad
K=N-v-f/2,\qquad H=h+r-v.
\tag{5}
\]
At equal flavor, \(v=3h_{\rm far}\). Formula (5) remains meaningful for unequal flavor walls, where \(v\) need not be a multiple of three. The sign of \(H\) must be retained.

For \(\varrho=\sqrt{\sigma\tau}\), \(b=\sqrt{\sigma/\tau}\), use core coordinates \(u=c-i\varrho x\). A positive-wall light factor has mass \(\mu=i(\Delta_a-d)/\varrho\); a negative-wall factor uses the corresponding reflected difference. For real physical wall offsets at equal imaginary chemical potentials, these masses can be written
\[
m_e=\frac{2\omega}{3}-\sigma_e v_0 x_e,
\qquad v_0=1-i\kappa,\qquad
\kappa\ \text{near}\ 1/\sqrt3,
\qquad x_e\in\mathbb R,
\tag{6}
\]
where \(\sigma_e=+1\) or \(-1\) is the flavor chirality. A sufficiently small complex neighborhood of this physical set is also allowed. On a wall slab of width \(D\), \(a_{\max}:=\max_e|x_e|=O(D/\beta)\).

## Exact fixed-FI identity

Define
\[
\mathcal D_{n,b}(x)=
\prod_{j<k}4\sinh\bigl(\pi b(x_j-x_k)\bigr)
\sinh\bigl(\pi b^{-1}(x_j-x_k)\bigr),
\]
\[
\begin{aligned}
Z_{n,K}^{(b)}(\mu;\nu;L)
={}&\frac1{n!}\int_{\mathcal C_e^n}
e^{-\pi iK\sum_jx_j^2-\pi iL\sum_jx_j}
\mathcal D_{n,b}(x)\\
&\hspace{8mm}\times\prod_{j,a}\Gamma_b(x_j+\mu_a)
\prod_{j,c}\Gamma_b(\nu_c-x_j)\,d^nx.
\end{aligned}
\tag{7}
\]
Put
\[
S_+=\sum_a\mu_a,\quad S_-=\sum_c\nu_c,\quad
T_+=\sum_a\mu_a^2,\quad T_-=\sum_c\nu_c^2,
\quad S=S_++S_-,\quad D_m=S_+-S_-.
\]
Here \(D_m\) denotes a mass sum, not the physical cover width \(D\).

For \(H\ge0\), inversion of [Benini–Closset–Cremonesi, equation (5.18)](https://arxiv.org/pdf/1108.5373) gives
\[
\boxed{
Z_{n,K}^{(b)}
=\zeta_b^{\Xi}e^{\pi iA_\omega(L)/2}
\prod_{a,c}\Gamma_b(\mu_a+\nu_c)\,
\widetilde Z_H^{(b)}(L),\qquad
\Xi=K^2-\chi^2/4+2,
}
\tag{8}
\]
where
\[
\begin{aligned}
A_\omega(L)={}&
-(K+\chi/2)T_+-(K-\chi/2)T_-
+\frac12S^2+(2n-f)\omega S\\
&+\left[n^2+H^2-fn+\frac{f^2+\chi^2}{4}\right]\omega^2
+\frac12L^2+L(D_m-\chi\omega),
\end{aligned}
\tag{9}
\]
and
\[
\begin{aligned}
\widetilde Z_H^{(b)}(L)
={}&\frac1{H!}\int_{\mathcal C_m^H}
e^{\pi iK\sum_jy_j^2-\pi i(\chi\omega-L)Y}
\mathcal D_{H,b}(y)\\
&\hspace{8mm}\times\prod_{j,a}\Gamma_b(\omega-\mu_a-y_j)
\prod_{j,c}\Gamma_b(\omega-\nu_c+y_j)\,d^Hy,
\qquad Y=\sum_jy_j.
\end{aligned}
\tag{10}
\]
The source has rank \(H\), level \(-K\), antifundamental masses \(\omega-\mu_a\), fundamental masses \(\omega-\nu_c\), and FI parameter \(\chi\omega-L\). Its mesons invert by (2). The BCC function \(c(X)\) equals \(e^{-\pi iX/2}\) because the period product is \(-1\).

For an explicit unequal-mean derivation when \(p,q>0\), set
\[
u=S_+/p,\quad v=S_-/q,\quad
\delta=(v-u)/2,\quad a_A=\omega-(u+v)/2.
\]
Translate the source gauge variable by \(\delta\), apply (5.18) with FI parameter \(\chi\omega-L-2K\delta\), and retain the gauge-translation phases. Expansion gives (9). The resulting polynomial has no denominators in \(p,q\); a direct one-chirality substitution gives the cases \(p=0\) or \(q=0\). The only separate \(\omega_1^2+\omega_2^2\) dependence is the framing \(\zeta_b\), which need not have unit modulus for complex \(b\).

## Trace and light normalization

With the delta-function trace convention, \(Z^{\rm tr}=\frac12\int dL\,Z(L)\), the FI Gaussian gives
\[
\frac12\int dL\,
e^{\pi iL^2/4+\pi iL[Y+(D_m-\chi\omega)/2]}
=e^{i\pi/4}e^{-\pi i[Y+(D_m-\chi\omega)/2]^2}.
\tag{11}
\]
Thus the trace magnetic quadratic form is exactly
\[
\pi i\left[K\sum_jy_j^2-Y^2\right]-\pi iD_mY,
\tag{12}
\]
and its scalar is \(\zeta_b^\Xi e^{i\pi/4}e^{\pi iB_\omega}\) times the mesons, with
\[
\begin{aligned}
B_\omega={}&
-\frac12(K+\chi/2)T_+-\frac12(K-\chi/2)T_-
+S_+S_-\\
&+\omega[(n-q)S_++(n-p)S_-]
+\frac{\omega^2}{2}[n^2+H^2-fn+pq].
\end{aligned}
\tag{13}
\]
The induced hyperplane measure adds \(\sqrt n\). A sufficient condition for direct joint FI and magnetic absolute convergence is \(K-f/2>H\), equivalently \(n>f\). Otherwise (11) requires its Abel prescription and the specified continuation contour.

The light-block convention compatible with the equal-period calculation is
\[
\Phi_b(z)=\zeta_b e^{\pi i(z-\omega)^2/2}\Gamma_b(z).
\tag{14}
\]
Its scalar contribution for a trace core is
\[
\mathcal L_n=\zeta_b^{nf}
\exp\frac{\pi in}{2}
\left[T_++T_--2\omega S+f\omega^2\right].
\tag{15}
\]
For an untraced core, the additional linear term \(\pi i(D_m-\chi\omega)\sum_jx_j\) must be included in the FI parameter. It vanishes on the trace hyperplane.

The saturated pure reference in this convention is
\[
Z_{\rm pure}(M)
=\zeta_b^{M^2+2}e^{\pi iM^2\omega^2/2}.
\tag{16}
\]
Dividing the light-normalized zero-FI contact in (8) by (16) leaves exactly
\[
\boxed{
\begin{aligned}
\zeta_b^{pq-fH}\exp\pi i\bigg[
&\frac{q-H}{2}T_++\frac{p-H}{2}T_-
+\frac{S^2}{4}-\frac f2\omega S\\
&+\omega^2\left(-nH+\frac{f^2+\chi^2}{8}\right)
\bigg]
\prod_{a,c}\Gamma_b(\mu_a+\nu_c).
\end{aligned}
}
\tag{17}
\]
Every \(M\)-enhanced mass coefficient cancels. The remaining mass cost is \(O(f(H+f)(1+a_{\max}^2))\). The remaining framing cost is \(O(MH+f^2)\), with constants uniform on a small \(b\)-domain. Equation (17) does not remove the Gaussian growth of the continued magnetic contour.

## Overfilled completion

For \(H<0\), the uninserted completed integral (7) vanishes as a meromorphic identity on its specified continuation cycle. This follows from the complex-mass argument in [BCC, section 5.6](https://arxiv.org/pdf/1108.5373).

Indeed, add \(-H\) fundamental/antifundamental pairs with masses \(u_j\) and \(2\omega-u_j\). Each pair cancels identically in the electric integrand by (2). The enlarged problem has magnetic rank zero, so (8) is an explicit product. Each added pair contributes a meson \(\Gamma_b(2\omega)=0\). Choose the auxiliary masses generically so that all other factors are finite; the product is zero. Meromorphic continuation gives the result for all masses on the same branch.

This proof covers both real and complex squashing and avoids a selected-root interpretation. It does not prove vanishing with an arbitrary two-alphabet elliptic insertion. Such an inserted statement requires an insertion identity or a separate analytic argument. Nor does completion vanishing imply that the original finite contour integral vanishes.

## Continued magnetic contour

An initial common domain uses electric and magnetic contours \(e^{-i\theta}\mathbb R\) and \(e^{i\theta}\mathbb R\), \(0<\theta<\pi/4\), with strict margins in
\[
\Im(e^{\pm i\theta}\omega_j)>0,
\quad 0<\Im m_e<\Im\omega,
\quad \Im(e^{i\theta}m_e)>0,
\quad \Im(e^{-i\theta}(\omega-m_e))>0.
\tag{18}
\]
Continue both the parameters and the pole-separated contours. The electric poles are \(-\mu_a-\Lambda_+\) and \(\nu_c+\Lambda_+\); the magnetic poles are \(\omega-\mu_a+\Lambda_+\) and \(\nu_c-\omega-\Lambda_+\), where \(\Lambda_+=\{r\omega_1+t\omega_2:r,t\ge0\}\). A different final contour requires the corresponding crossed-divisor residues.

For the physical masses (6), the magnetic poles are
\[
y=v_0x_e+\sigma_e(\omega/3+r\omega_1+t\omega_2).
\tag{19}
\]
The functional \(\ell_{v_0}(z)=\Im z+\kappa\Re z\) is uniformly positive on \(\omega/3,\omega_1,\omega_2\) for \(b\) near one. Choose fixed padding \(a_0>0\) and \(a=a_{\max}+a_0\). A pole-safe magnetic contour has bridge \(y=v_0x\), \(|x|\le a\), followed by outward rays
\[
y=\pm(a v_0+w\overline v_0),\qquad w\ge0.
\tag{20}
\]
The rays lie outside the narrow moving pole cones. At zero real displacement this is deformable to the initial magnetic ray; keeping the prescribed contour during mass continuation specifies the continued cycle. It includes the effect of residues that a fixed straight ray would cross.

Put \(\theta=\arctan\kappa\) and \(L=e^{i\theta}\ell\). On the bridge the physical FI mass term is a phase. On the outward rays,
\[
\Re(\pi iKy^2+\pi iLy)
=2\pi\kappa K(a^2-w^2)
\mp2\pi\sin\theta\,\ell w.
\tag{21}
\]
The zero-FI contact times light extraction is already controlled by (17). Its FI factor retains the exact \(e^{\pi iL^2/4}\) and a linear \(O(f|\ell|)\) contribution; there is no \(a_{\max}|\ell|\) loss from the physical mass sum.

Uniform sectorial asymptotics for the hyperbolic gamma, for example [van de Bult, Theorem 5.2.6](https://pure.uva.nl/ws/files/4364984/53985_vdbult_tekst.pdf), give
\[
\log|\Gamma_b(\omega-m_e-\sigma_e y)|
\le\pi\kappa w^2+C(1+a)w+C(1+a^2)
\tag{22}
\]
on the outward rays, uniformly on compact period and angle domains. On the bridge its bound is \(C(1+a^2)\). The cross Vandermonde has at most linear growth in \(|y|\), with coefficient \(O(H)\).

For \(f,H\le\kappa_0M\), with \(\kappa_0\) sufficiently small, absorb these terms into the magnetic Gaussian. After FI integration, this gives the uninserted bound
\[
\boxed{
\log\left|\frac{\mathcal L_n Z_{n,K}^{\rm tr}}{Z_{\rm pure}(M)}\right|
\le
2\pi\kappa K H a_{\max}^2
+C MH(1+a_{\max})
+C(f+H)^2(1+a_{\max}^2),
}
\tag{23}
\]
up to harmless polynomial measure factors already absorbed on the right. The fixed-FI version retains a factor \(e^{-c\ell^2+Cf|\ell|}\). Thus, after the explicit bridge action, the remaining cost at \(a_{\max}=O(\beta^{-1})\) is \(O(Nh/\beta)+O(h^2/\beta^2)\).

For \(f=0\), the bridge is unnecessary. The pure magnetic integral is exactly a Gaussian determinant; in particular
\[
|Z^{\rm mag}_{H,K,b}|
=K^{-H/2}
\exp\left[-\frac{\pi\Im(b^2+b^{-2})}{K}
\frac{H(H^2-1)}{12}\right]
\prod_{j=1}^{H-1}\left[2\sin\frac{\pi j}{K}\right]^{H-j}
\tag{24}
\]
for \(0\le H<K\). No \(NH a_{\max}^2\) term is present in this flavor-free case.

## Endpoint and residue obligation

For nonreal \(b\), old vertical completion tails can meet the moving pole lattice arbitrarily far out. Use a fixed \(\eta>0\) exceeding the period cone slope, with \(\eta<1/\kappa\). The electric endpoint \(Av_0\) can instead continue along \(Av_0+(\eta-i)t\), \(t\ge0\), when all relevant masses lie inside the endpoint with a fixed margin. Its exact Gaussian modulus is
\[
\Re[-\pi iK(Av_0+(\eta-i)t)^2]
=-2\pi K\left[\kappa A^2+(1+\kappa\eta)At+\eta t^2\right].
\tag{25}
\]
The reflected left endpoint has the same estimate. The magnetic ray can turn onto slope \(\eta+i\) after reaching the exterior endpoint. These oblique tails retain the endpoint constant and add quadratic decay.

If \(\mathcal C=\mathcal S+\mathcal E\) is an authorized product completion, the exact compact identity is obtained by expanding \(\mathcal S=\mathcal C-\mathcal E\) in every coordinate. Every released coordinate changes \(H\) to \(H+1\) and retains the negative endpoint action in (25). If a different homotopy crosses a pole, its residue chain must also be added. A fixed-FI or trace estimate of \(\mathcal C\) alone omits these terms.

The global physical wall slab does not automatically satisfy the interior-mass endpoint margin used above. Masses outside that margin require a new completion, explicit crossed-pole terms, or an additional partition of the compact core. Also, no unbounded contour keeps both \(e^{2\pi by}\) and \(e^{2\pi y/b}\) in fixed two-sided annuli when \(\Im b^2\ne0\). Therefore (23) does not transfer the full elliptic modular insertion to the infinite tails.

## Rank of a rectangular pole packet

There is an exact mechanism that may improve the coefficient \(H\) in the leading term of (23) to \(f\). Work first at generic periods and masses, so all pole residues below are simple and distinct. In the magnetic Andreief determinant the scalar one-body weight is
\[
w(y)=e^{\pi iKy^2-\pi i(\chi\omega-L)y}
\prod_a\Gamma_b(\omega-\mu_a-y)
\prod_c\Gamma_b(\omega-\nu_c+y).
\tag{26}
\]
For a fundamental pole family let \(y_e=\omega-\mu_e\), and set
\(R_{rt}=\operatorname{Res}_{y=y_e+r\omega_1+t\omega_2}w(y)\).
The recurrence (2) gives
\[
\frac{w(y+\omega_1)}{w(y)}
=e^{\pi iK(2\omega_1y+\omega_1^2)-\pi i(\chi\omega-L)\omega_1}
\frac{\prod_c2\sin[\pi(\omega-\nu_c+y)/\omega_2]}
{\prod_a2\sin[\pi(\omega-\mu_a-y-\omega_1)/\omega_2]}.
\tag{27}
\]
Calling this quotient \(Q_1(y)\),
\[
\boxed{
\frac{Q_1(y+\omega_2)}{Q_1(y)}
=e^{-2\pi iK}(-1)^{q-p}
=e^{-2\pi i(M-q)}=1.
}
\tag{28}
\]
Consequently,
\[
\boxed{\quad
R_{rt}=\frac{R_{r0}R_{0t}}{R_{00}}.
\quad}
\tag{29}
\]
The reflected antifundamental grid has the same property.

Write \(\rho_j=(H+1-2j)/2\). The residue contribution to the moment matrix has row factor \(e^{2\pi b\rho_jy}\) and column factor \(e^{2\pi b^{-1}\rho_ky}\). At the grid point in (29), the row factor depends on \(r\), while its \(t\) dependence is the common sign \((-1)^{(H-1)t}\). The column factor similarly depends on \(t\), with a common sign in \(r\). Equation (29) therefore proves
\[
\boxed{\quad
\text{A finite rectangular grid from one flavor gives a rank-one moment-matrix update.}
\quad}
\tag{30}
\]
The sum of one such rectangle per flavor has rank at most \(f\). In a determinant expansion, at most \(f\) rows can then pay a large residue action. This is stronger than a bound on the number of individual poles.

The actual crossed set is generally a triangle determined by the final Gaussian ray, not a rectangle. Padding a dangerous flavor's triangle to a finite rectangle adds poles above that ray. For a sufficiently small period neighborhood and a rectangle of size \(O(1+|x_e|)\), these added poles lie in a decaying Gaussian sector when \(|x_e|\) is bounded away from zero. Shrinking the period neighborhood as \(O((1+a_{\max})^{-1})\), which is allowed at fixed \(\beta\), bounds the real drift of every relevant lattice point by \(O(1)\). The remaining small-displacement added poles can then cost at most \(O(K a_{\max})\) per coordinate, compatible with the lower-order allowance in (23).

A rectangle can cut a group of poles that coalesces as \(b\to1\); its separate residue sum may diverge although the actual triangle plus its remainder is finite. Different flavor lattices can also coalesce across a rectangular boundary. The next section therefore estimates a complete determinant term on an auxiliary mass circle and applies maximum modulus only to the full continued functional.

The allowance needed by the compact assembly is
\[
C NfD^2/\beta^2+C Nh/\beta+C h^2/\beta^2,
\tag{31}
\]
where a direct use of (23) gives \(H\), rather than \(f\), in the first coefficient. When many heavy-near outliers contribute to \(H\) but few flavors are light, this distinction cannot be absorbed by shrinking \(D\).

## Flavor-count estimate for the uninserted completion

Let \(A=1+a_{\max}\), and assume \(f,H\le\kappa_0M\) for a sufficiently small fixed \(\kappa_0\). There is a period disk
\[
|\log b|<r_A,\qquad \frac{c}{A}\le r_A\le\frac{C}{A},
\tag{32}
\]
on which the physical mass family (6), including its fixed small complex perturbations, obeys
\[
\boxed{
\log\left|\frac{\mathcal L_n Z_{n,K}^{\rm tr}}{Z_{\rm pure}(M)}\right|
\le
C K\min(f,H)a_{\max}^2
+C M(f+H)A
+C(f+H)^2A^2.
}
\tag{33}
\]
Constants are independent of \(N,f,H,A\). The convention for \(Z^{\rm tr}\) is the delta-function convention in (11); induced hyperplane measure adds \(\frac12\log n\). The empty magnetic rank is covered by (17), and \(f=0\) can be evaluated directly using (24).

At \(A=1+O(D/\beta)\), \(f,H=O(h)\), equation (33) gives (31), after increasing constants and taking \(\beta\le1\). The period neighborhood may depend on fixed \(\beta,D\), as the global local-phase argument permits. This is an uninserted completion estimate, not an estimate of the original compact elliptic core.

### Finite pole matrix

Choose \(J=\lceil C_0A\rceil\). The continued magnetic contour (20) and an ordinary magnetic Gaussian ray differ by finitely many pole grids with \(0\le r,t\le J\). The latter ray can be deformed by bounded local detours to avoid poles. Its Gaussian action stays negative quadratic outside a bounded interval, with only an \(O(K)\) local loss.

For each flavor, let \(C_e(r,t)\) be its actual finite crossing mask, including orientation. Define axis coefficients
\[
a_{e,r}=R_e(r,0)/R_e(0,0),\qquad
b_{e,t}=R_e(0,t).
\]
The magnetic moment matrix has the exact form
\[
\mathsf M=\mathsf M_0+U C V^T,
\tag{34}
\]
where \(\mathsf M_0\) integrates on the detoured Gaussian ray, columns of \(U\) are indexed by \((e,r)\), columns of \(V\) by \((e,t)\), and \(C\) is block diagonal in the flavor label. The column functions contain the row and column Weyl exponentials and the corresponding axis coefficient. The common half-integral Weyl signs are absorbed in the columns.

Generalized Cauchy–Binet expands \(\det\mathsf M\) using minors of \(\mathsf M_0,U,C,V\). Every axis label \((e,r)\) or \((e,t)\) is used at most once in a term. This remains true when several selected pole points belong to one flavor. No inverse of \(\mathsf M_0\), and no lower bound on one of its minors, is used.

Write each mask as its containing rectangle minus the complementary mask. The rectangle part has rank one per flavor. Expanding a mask minor therefore uses at most \(\min(f,H)\) rectangle directions. The other directions are paired at complementary pole points. Arbitrary small detours of the Gaussian ray only change the geometric classification in a bounded neighborhood of that ray.

### Joint denominator bound

First estimate on a period circle \(|\log b|=r_A\). One may choose
\[
e^{2r_A}=1+\frac{\sqrt2}{C_1J}
\tag{35}
\]
with sufficiently large fixed \(C_1\). The two real endpoints are quadratic irrationals. Uniformly on the circle, the self-ladder factors obey
\[
|2\sin(\pi j b^{\pm2})|\,
e^{-\pi j|\Im b^{\pm2}|}
\ge\frac{cJ^{-C}}{j+1}.
\tag{36}
\]
Near a real endpoint the imaginary part changes linearly in the circle angle and the real part quadratically. Combining this with the elementary quadratic-irrational rational-approximation bound proves (36). For at most \(H\) selected axis labels, its logarithmic cost is \(O(HA\log(2+A))\), hence \(O(HA^2)\).

Introduce a single auxiliary mass parameter,
\[
m_e(\eta)=m_e+c_e\eta,\qquad
c_e=1+e/f,\qquad |\eta|\le\varepsilon,
\tag{37}
\]
with fixed small \(\varepsilon\). All full completed functionals are holomorphic on this disk: opposite chiralities remain separated by the positive physical mass-strip margin. The individual residue packets need not be holomorphic.

The base residue has only the same-chirality zero-mass denominators. Indeed, \(m_e-m_a\) lies in a fixed slanted tube on which all nonzero period poles have a positive transverse separation. Thus
\[
\Gamma_b(m_e-m_a)=
\frac{U_{ea}}{m_e-m_a},\qquad
|U_{ea}|\le e^{CA^2},
\tag{38}
\]
while the opposite-chirality factors \(\Gamma_b(2\omega-m_e-m_a)\) remain pole-free and have the same upper allowance. This statement includes removable zeros in the holomorphic factor \(U_{ea}\).

An axis recurrence of length \(r\) introduces \(O(fr)\) further sine denominators, all from the same chirality; the opposite chirality contributes sine numerators. Collect the denominator lists for every possible axis label up to \(J\), with their actual bounded base multiplicities. The total count is
\[
Q\le C f^2\sum_{r=0}^{J}(1+r)
\le C f^2A^2.
\tag{39}
\]
Using every axis label at most once means that any Cauchy–Binet term uses a subproduct of this single list. Repeated flavors do not repeat the entire list.

Normalize each sine factor by a constant times its elementary exponential growth, so its modulus is at most one on the auxiliary disk. A factor with a nearby zero is its affine zero times an analytic unit uniformly bounded above and below. The small slopes do not cause a logarithmic flavor loss, because
\[
\prod_{a\ne e}|c_e-c_a|
=\frac{(e-1)!(f-e)!}{f^{f-1}}
\ge e^{-Cf}.
\tag{40}
\]
Apply the elementary Cartan polynomial covering argument once to the global zero polynomial of degree at most \(Q\). Outside disks of total radii less than \(\varepsilon/8\), its product modulus is at least \(e^{-CQ}\). A circle \(|\eta|=\varepsilon_*\), \(\varepsilon/2\le\varepsilon_*\le\varepsilon\), misses all radial projections of these disks. On that whole circle every normalized denominator subproduct is therefore at least \(e^{-Cf^2A^2}\).

Only selected axis coefficients contribute their analytic numerator units. If \(k\le H\) axes are selected, those units cost \(e^{CfkA^2}\), rather than the product of units for every possible axis. Together with (36), this proves the joint gamma-residue allowance
\[
\boxed{\quad
\exp\big[C(fk+f^2)A^2\big]
\quad}
\tag{41}
\]
for any supported selected-mask matching, after retaining its exact Gaussian and FI factors. The bound is paid once per determinant term. It is not a bound to be multiplied again for each selected flavor.

### Gaussian matching and bulk

Let \(G(y)=e^{\pi iKy^2-\pi i(\chi\omega-L)y}\). Its mixed period factor has unit modulus, since \(K\) is real and \(\omega_1\omega_2=-1\):
\[
\boxed{\quad
\left|\frac{G(y_{r0})G(y_{0t})}{G(y_{00})}\right|
=|G(y_{rt})|.
\quad}
\tag{42}
\]
For fixed selected axis sets, the product Gaussian modulus is consequently independent of which supported within-flavor matching is used. Choose a nonzero term in the rectangle-minus-complement expansion of its mask minor. It has at most \(\min(f,k)\) rectangle pairings. All other pairings correspond to added poles beyond the Gaussian ray.

The radius (35) bounds the real drift of every period point with \(r,t\le J\) by \(O(1)\). For a dangerous fundamental flavor with large positive \(x_e\), an added pole has positive real part and lies above the Gaussian ray up to an \(O(1)\) error, so its Gaussian action is nonpositive up to \(CKA\). A reflected statement holds for a dangerous antifundamental flavor. Flavors of bounded displacement also have action at most \(CKA\). Flavors whose pole cones do not cross the ray require no rectangle. Thus every selected mask term satisfies
\[
\sum\Re(\pi iKy^2)
\le CK\min(f,k)a_{\max}^2+CKkA.
\tag{43}
\]
The pole FI factor adds at most \(CkA|\ell|\).

For the continuous bulk, use bounded local detours of the magnetic Gaussian ray. A direct uniform pole-avoidance construction shifts each relevant gamma argument by \(O(A)\) periods into a fixed positive-imaginary strip and applies the sine recurrence. On each unit neighborhood of the ray, there are \(O(fA)\) denominator zeros. Cartan covering with a fixed local total radius gives a detour of bounded width and
\[
\log|\text{gamma product}|
\le CfA^2
\tag{44}
\]
on the bounded portion. Local unit neighborhoods avoid an \(A^2\log A\) loss. On the two infinite ends, the sectorial asymptotic gives the usual quadratic coefficient \(f/2\), absorbed because \(f\ll K\).

The remaining continuous Gaussian integrals, and all rectangular minors of their moment matrix, can be bounded directly by their defining integrals. Weyl exponentials contribute \(CH\sum|y_j|\); completing the Gaussian square costs \(O(H^3/K)\). Pole-column Weyl factors contribute \(O(HkA)\). Factorials and the number of selected axis sets cost only
\(O(H\log(2+H+fA))\), absorbed by \(CM(f+H)A+C(f+H)^2A^2\).

Combining (41)–(44) with the exact contact (17), the fixed-FI estimate has the form
\[
\begin{aligned}
\log\left|\frac{\mathcal L_n Z_{n,K}^{e^{i\theta}\ell}}{Z_{\rm pure}(M)}\right|
\le{}&CK\min(f,H)a_{\max}^2+CM(f+H)A\\
&+C(f+H)^2A^2-c\ell^2,
\end{aligned}
\tag{45}
\]
after increasing the last coefficient to absorb all linear \(O((f+HA)|\ell|)\) terms. The magnetic continuous integration contributes at most \(CH\ell^2/K\); \(H/K\) small leaves a strict fraction of the contact Gaussian. Hence the FI integration is harmless.

The auxiliary mass maximum principle applies to the full holomorphic expression in (45), returning \(\eta=0\). The period maximum principle then returns all \(b\) inside (35), including the equal-period point where separate rectangles diverge. This proves (33) with coincident physical masses and rank-independent constants.

## Remaining insertion and compact step

An HS one-body insertion on the magnetic variables of the form
\(e^{F(e^{2\pi by})+G(e^{2\pi y/b})}\) preserves (29): on a pole grid it separates into an \(r\)-factor and a \(t\)-factor. Its absolute axis-vector allowance gains the corresponding sup norms on the finite ladder alphabet. It need not preserve the norm of an already summed source-free vector, since it can remove cancellation within that vector.

The electric physical insertion has not been identified with such a magnetic insertion by the scalar BCC identity. A Wilson-loop insertion identity, a finite cancellation-pair construction, or another explicit transfer is required. In particular, the uninserted \(H<0\) argument does not establish inserted overfilled vanishing.

Finally, (33) bounds a pole-continued hyperbolic completion. The compact-minus-tail expansion, high-FI pieces, and all pole crossings described after (25) still have to be estimated for the exact elliptic integrand. The flavor-count improvement solves the uninserted magnetic allowance; it does not silently remove any of those contour terms.
