# Closed-cycle Ward identity with physical seam current

Date: 2026-10-25. Batch 47. The complete physical index has exact trace-tangent Ward identities on its original compact cycle. The useful tests are Laurent functions of the physical holonomies, with their center charge neutralized. A finite family of these tests detects every logarithmic seam contact from [batch 46](finite-beta-log-seam-weak-contact-46.md). Its reference Ward residual is nonzero at order \((\log N)/N\), including after a fixed-window particle correction.

A color change is a physical transport rather than a physical period. Its exact trace-preserving density multiplier and current pullback are given below. Summing them over all actual seam faces gives an exact condition on any proposed closure of a band contribution. Closed divisor tubes themselves have zero Ward period; their index periods need not vanish. Thus the identities constrain the signed current balance of an open contribution, but cannot determine its original-cycle incidence.

## Physical cycle and admissible test

Keep the parameters and the complete pair factor of the [affine pair identity](finite-beta-affine-pair-normal-form.md):
\[
\begin{gathered}
\beta=\frac{\pi}{\sqrt{15}},\qquad
\tau=-\frac1{10}+\frac{i}{2\sqrt{15}},\qquad
p=e^{2\pi i\tau},\qquad \delta_N=\frac{\beta}{N^2},\\
y_1=e^{2\pi i/5-\delta_N},\qquad
y_2=y_3=p\,e^{4\pi i/5+\delta_N/2},\\
W_\delta(x)=
\frac{\prod_{I=1}^3\Gamma_e(y_Ix;p,p)\Gamma_e(y_I/x;p,p)}
{\Gamma_e(x;p,p)\Gamma_e(x^{-1};p,p)},\\
\kappa_\delta=(p;p)_\infty^2\prod_I\Gamma_e(y_I;p,p).
\end{gathered}
\tag{1}
\]
The physical configuration space and its trace cover are
\[
X_N=\{(Z_1,\ldots,Z_N)\in(\mathbb C^*)^N:\prod_iZ_i=1\},
\qquad
H_N=\{r\in\mathbb C^N:\sum_i r_i=0\},\qquad Z_i=p^{r_i}.
\tag{2}
\]
The covering lattice is
\[
\Lambda_N=\{m/\tau:m\in\mathbb Z^N,\ \sum_i m_i=0\}.
\]
On \(H_N\), with \(\Omega=dr_1\wedge\cdots\wedge dr_{N-1}\), the exact index form is
\[
\omega_N=D_N\Omega,
\qquad
D_N=\frac{(\tau\kappa_{\delta_N})^{N-1}}{N!}
\prod_{i<j}W_{\delta_N}(p^{r_i-r_j}).
\tag{3}
\]
This descends to \(X_N\). The original cycle is \(\Gamma_N^{\rm phys}=\{|Z_i|=1\}\subset X_N\), with its usual orientation. All formulas below are unnormalized and remain meaningful if its signed integral is zero.

For every integer \(k\), define
\[
m_k=\frac1N\sum_i Z_i^k,
\qquad V_i^{(k)}=Z_i^k-m_k,
\qquad \alpha_k=\iota_{V^{(k)}}\omega_N.
\tag{4}
\]
The vector field is trace tangent and invariant under \(\Lambda_N\). In particular, the physical exponential \(e^{2\pi ik\tau r}\) is an admissible global test. The modular exponential \(e^{2\pi inr}\), for nonzero integer \(n\), generally is not invariant under \(r\mapsto r+1/\tau\). Its use on a cut modular chart requires the resulting boundary terms.

Write
\[
\mathcal K_\delta(s)=\partial_s\log W_\delta(p^s).
\tag{5}
\]
The logarithmic derivative is used away from zeros and poles, while its product with the density is continued through removable zeros. Direct trace-coordinate differentiation gives
\[
\operatorname{div}_{H_N}V^{(k)}=2\pi ik\tau(N-1)m_k,
\]
and pair antisymmetry gives
\[
\boxed{
d\alpha_k=\left[
2\pi ik\tau(N-1)m_k+
\sum_{i<j}(Z_i^k-Z_j^k)\mathcal K_{\delta_N}(r_i-r_j)
\right]\omega_N.
}
\tag{6}
\]
Consequently the integral of the bracket in (6) is zero on the original physical cycle, or on any other closed admissible cycle. This statement uses the original meromorphic gamma product globally. It does not extend the modular Fourier series beyond its convergence strip.

## Center-neutral Ward identity

The center symmetry must also be retained. Under \(Z_i\mapsto\zeta_N Z_i\), with \(\zeta_N^N=1\), the density is invariant, whereas \(\alpha_k\) has charge \(k\). For fixed nonzero \(k\) and \(N>|k|\), the integral in (6) therefore vanishes by center symmetry alone. Such an identity cannot exclude cancellation among center copies of a proposed contribution.

Multiplying the current by an opposite-charge moment removes this automatic cancellation. The product rule gives
\[
V^{(k)}m_{-k}=-2\pi ik\tau(1-m_km_{-k}),
\]
and hence
\[
\boxed{
d(m_{-k}\alpha_k)=
\left[
2\pi ik\tau(Nm_km_{-k}-1)
+m_{-k}\sum_{i<j}(Z_i^k-Z_j^k)\mathcal K_{\delta_N}(r_i-r_j)
\right]\omega_N.
}
\tag{7}
\]
This is a center-neutral exact Ward identity, including the trace correction \(-1\).

A second neutral family is convenient for interpolation. Put
\[
m=m_{-1},\qquad A_k=m^k,\qquad k\ge1.
\]
Since
\[
V^{(k)}m=-2\pi i\tau(m_{k-1}-m_km),
\]
one obtains
\[
\boxed{
\operatorname{div}_{H_N}(A_kV^{(k)})
=2\pi ik\tau\left[Nm^km_k-m^{k-1}m_{k-1}\right].
}
\tag{8}
\]
There is no division by an empirical moment in this field. It is a globally defined Laurent-polynomial vector field even at configurations where \(m=0\).

To compare with the deterministic contact, work in a strict modular pair strip and use the complete force normalization of batch 46:
\[
\begin{aligned}
e_{N,i}&=\frac1N\sum_{j\ne i}
\left[\cot\pi(r_i-r_j)+i(r_i-r_j)
+\frac{\Psi_{\delta_N}'(r_i-r_j)}{2\pi}\right],\\
\mathcal R_{N,k}&=\frac1N\sum_i Z_i^k e_{N,i},
\qquad
\mathcal T_{N,k}=\mathcal R_{N,k}+\frac{ik\tau}{N}m_k.
\end{aligned}
\tag{9}
\]
Here \(\Psi_\delta\) includes every affine and periodic source mode. The second expression is the filled-diagonal functional of [the finite-rank loop identity](finite-beta-finite-rank-loop-contact-45.md), since \(\partial_r Z^k=2\pi ik\tau Z^k\). The exact pair identity gives
\[
\sum_{i<j}(Z_i^k-Z_j^k)\mathcal K_{\delta_N}(r_i-r_j)
=2\pi N^2\mathcal R_{N,k}.
\tag{10}
\]
Thus (7) and (8) become, on a closed admissible cycle,
\[
\boxed{
\int\left[m_{-k}\mathcal T_{N,k}-\frac{ik\tau}{N^2}\right]\omega_N=0,
\qquad
\int\left[m^k\mathcal T_{N,k}
-\frac{ik\tau}{N^2}m^{k-1}m_{k-1}\right]\omega_N=0.
}
\tag{11}
\]
Outside the modular strip, these insertions mean their exact continuations from (7)–(8) through the full gamma kernel. Products remain inside the signed integral; neither moment factorization nor configurationwise evenness has been used.

For a finite polynomial \(H(X)=\sum_{k=1}^d a_kX^k\), define
\[
U_i^H=H(mZ_i)-\frac1N\sum_l H(mZ_l),\qquad
\gamma_H=\iota_{U^H}\omega_N=\sum_{k=1}^d a_km^k\alpha_k.
\tag{12}
\]
Both \(mZ_i\) and this current are center neutral. Introduce the exact Ward insertion
\[
\begin{aligned}
\Xi_{N,H}
&=\sum_{k=1}^d a_k
\left[m^k\mathcal T_{N,k}
-\frac{ik\tau}{N^2}m^{k-1}m_{k-1}\right]\\
&=\sum_{k=1}^d a_k\left[
m^k\mathcal R_{N,k}
+\frac{ik\tau}{N^2}
\{Nm^km_k-m^{k-1}m_{k-1}\}\right].
\end{aligned}
\tag{13}
\]
The global meaning is
\[
\boxed{
\Xi_{N,H}\omega_N=\frac1{2\pi N^2}d\gamma_H,
\qquad
\int_{\Gamma_N^{\rm phys}}\Xi_{N,H}\omega_N=0.
}
\tag{14}
\]
The \(1/N^2\) term in the filled form of (13) is an integral Ward correction. The deterministic identity for a critical configuration instead subtracts the order-\(1/N\) self term in (9). Equation (14) does not remove that deterministic term.

## Exact trace-preserving color transport

At seam \(j\), let its actual color jump be \(c_j\in\{+1,-1\}\), so the raw lifted coordinate changes by \(-c_j\). If particle \(i\) changes color, the trace-preserving map is
\[
E_i=e_i-\frac1N\mathbf1,
\qquad
T_{i,c}r=r-cE_i.
\tag{15}
\]
Its derivative on \(H_N\) is the identity. Its physical holonomies change by
\[
Z_i\longmapsto p^{-c(1-1/N)}Z_i,
\qquad
Z_l\longmapsto p^{c/N}Z_l\quad(l\ne i).
\tag{16}
\]
The exponential definition of \(p\) fixes these fractional powers. Another determinant-preserving root adds a common center sheet. Neither choice makes (16) a physical-period identification.

Let \(w_{il}=e^{2\pi i(r_i-r_l)}\), and retain the complete periodic affine source \(h_\delta\) from the pair identity. The exact one-pair transport is
\[
\frac{W_\delta(p^{s-c})}{W_\delta(p^s)}
=(-1)^c e^{-2\pi ics-c h_\delta(e^{2\pi is})},
\qquad c\in\mathbb Z.
\tag{17}
\]
Therefore the complete rank density has multiplier
\[
\boxed{
T_{i,c}^*\omega_N=M_{i,c}\omega_N,
\qquad
M_{i,c}=(-1)^{c(N-1)}
\exp\left[-2\pi icNr_i
-c\sum_{l\ne i}h_{\delta_N}(w_{il})\right].
}
\tag{18}
\]
Equivalently, \(M_{i,c}=\prod_{l\ne i}W_{\delta_N}(p^{r_i-r_l-c})/W_{\delta_N}(p^{r_i-r_l})\). This latter expression defines its meromorphic continuation outside the modular strip. The Cartan, scalar, and Weyl factors are unchanged, and the trace-coordinate Jacobian is one.

The density multiplier alone is insufficient for a Ward flux. Put \(\alpha_{E_i}=\iota_{E_i}\omega_N\). Transformation of the vector field gives
\[
V^{(k)}(T_{i,c}r)
=p^{kc/N}\left[V^{(k)}(r)+(p^{-kc}-1)Z_i^kE_i\right],
\]
so the exact current pullback is
\[
\boxed{
T_{i,c}^*\alpha_k
=p^{kc/N}M_{i,c}
\left[\alpha_k+(p^{-kc}-1)Z_i^k\alpha_{E_i}\right].
}
\tag{19}
\]
There is no derivative of \(M_{i,c}\) in this pullback. Derivatives enter only after applying \(d\).

For the center-neutral interpolating family, the common phase cancels. Since
\[
T_{i,c}^*m
=p^{-c/N}\left[m+\frac{p^c-1}{N}Z_i^{-1}\right],
\]
one obtains
\[
\boxed{
T_{i,c}^*(m^k\alpha_k)
=M_{i,c}
\left[m+\frac{p^c-1}{N}Z_i^{-1}\right]^k
\left[\alpha_k+(p^{-kc}-1)Z_i^k\alpha_{E_i}\right].
}
\tag{20}
\]
The pullback of \(\gamma_H\) is the sum of (20) with coefficients \(a_k\). An additional common center sheet also cancels from (20). The relative-holonomy jump and the full density multiplier remain.

The maps and multipliers obey the ordinary composition rule
\[
M_{T_2\circ T_1}(r)=M_{T_2}(T_1r)M_{T_1}(r).
\tag{21}
\]
For example, applying the same color lowering to every particle is the identity on \(H_N\), and its total multiplier is one. This follows also from \(\sum_i r_i=0\), oddness of \(h\), and \((-1)^{N(N-1)}=1\). Such a return identity does not cancel separate seam-face integrals at different physical configurations. Alternating \(c_j\) alone supplies neither equal densities nor equal transported vector fields on those faces.

## Closed-chain balance and divisor boundary

Let \(C_N\) be an oriented cut chain in the pole complement. Suppose its paired color faces are represented, with their induced signs, by base faces \(F_{i,j}\) and their transports \(T_{i,c_j}F_{i,j}\). Write all other cutoff, connector, and divisor boundary pieces as \(B_N\), so that
\[
\partial C_N
=\sum_{i,j}\left(T_{i,c_j}F_{i,j}-F_{i,j}\right)+B_N.
\tag{22}
\]
This is a hypothesis about an actual chain decomposition, not a claim that a continuum band measure already supplies such a chain. Stokes' formula gives the exact seam-current identity
\[
\boxed{
\int_{C_N}\Xi_{N,H}\omega_N
=\frac1{2\pi N^2}\left\{
\sum_{i,j}\int_{F_{i,j}}
\left[T_{i,c_j}^*\gamma_H-\gamma_H\right]
+\int_{B_N}\gamma_H\right\}.
}
\tag{23}
\]
Every actual alternating seam occurs in this sum. Formula (20) makes each summand explicit, including the trace compensation. If a complementary chain \(K_N\) closes \(C_N\), their boundary currents cancel with their actual orientations, and
\[
\int_{C_N}\Xi_{N,H}\omega_N
+\int_{K_N}\Xi_{N,H}\omega_N=0.
\tag{24}
\]
If the claimed representative also includes residue tubes, those chains must be included in the same equation.

For fixed \(N\), the original \(\delta_N>0\) keeps all chiral poles off the original unit torus. Candidate chiral polar ratios lie at
\[
x=y_Ip^\ell\quad\hbox{or}\quad x=y_I^{-1}p^{-\ell},
\qquad \ell\ge0,
\tag{25}
\]
with their equal-period multiplicities and any cancellations understood in the full product. The nearest \(y_1\) poles have radial logarithmic distance \(\delta_N\), so this assertion supplies no rank-independent tubular clearance around the original torus.

Vector coincidences are different. At a regular vector divisor the complete density has a double zero, and the physical Laurent vector fields are regular. Thus \(\gamma_H\) extends through the divisor and a smooth fixed-rank cutoff flux there vanishes as the cutoff shrinks. In particular, the vector zero at an integer modular chord is not a chiral residue current. This fixed-rank statement does not remove the large-rank quadrature contact of batch 46.

At a genuine pole, keep the cutoff boundary integral in (23) until its limit is justified. There is a further exact distinction between a closed residue tube and a cut one. For any closed real \((N-1)\)-cycle \(T\) in the pole complement,
\[
\boxed{\qquad \int_Td\gamma_H=0.\qquad}
\tag{26}
\]
No bounding-chain assumption is required: this is Stokes' theorem for the globally defined form restricted to \(T\). For a tube cut by a seam or another boundary,
\[
\int_Td\gamma_H=\int_{\partial T}\gamma_H,
\tag{27}
\]
and that boundary term must be retained. Neither equation says that \(\int_T\omega_N\) vanishes. A closed residue tube can carry a nonzero index period while satisfying every identity (14).

Consequently these exact Ward equations cannot distinguish closed homology classes or determine residue incidence coefficients. Their content for a proposed local contribution is the explicit boundary and complementary-current balance (23)–(24). Every equation uses \(\delta_N\) before a cutoff limit; no unregulated contour is substituted.

## A physical neutral test detecting one seam

Fix a sufficiently large stage \(M\), and use its complete positive pure-band contour and actual global-grid quantiles from batch 46. Let \(\mu_{M,N}\) denote the continuum measure at \(\delta_N\). At its seams,
\[
r_j^\pm=z_j-q_j^\pm,
\qquad r_j^+-r_j^-=-c_j,
\qquad
\mathfrak c_j=-\frac{c_j}{\pi}[i+a(z_j)].
\tag{28}
\]
The batch-46 theorem for a bounded analytic test reads
\[
\mathcal R_N(\phi)
=\frac{\log N}{2\pi N}
\sum_j\mathfrak c_j[\phi(r_j^+)-\phi(r_j^-)]
+o_M(\log N/N).
\tag{29}
\]
For the globally admissible physical test \(Z^k\), its coefficient is explicitly
\[
\frac1{2\pi}\sum_j\mathfrak c_j
(p^{-kc_j}-1)p^{kr_j^-}.
\tag{30}
\]
There is no periodic-test cancellation of these jumps.

Set \(m^*_{M,N}=\mu_{M,N}[Z^{-1}]\). This moment is separated from zero. Indeed, the [positive contour construction](finite-beta-pure-band-positive-contour-45.md) has \(|\Re r|\le1+O(M^{-1})\) and \(|\Im r|=O(M^{-1}\log M)\). For large \(M\), it lies in the box \(|\Re r|\le5/4\), \(|\Im r|\le1/4\). With \(\gamma=\pi/5\),
\[
Z^{-1}=e^{(\beta+i\gamma)r},
\qquad
|\arg Z^{-1}|\le\frac{5\gamma+\beta}{4}<\frac\pi3,
\]
and positive mass gives
\[
\Re m^*_{M,N}\ge\frac12\exp\left[-\frac{5\beta+\gamma}{4}\right]>0.
\tag{31}
\]

The \(2J\) physical endpoint values \(p^{r_j^\pm}\) are distinct. Equality of two lifted endpoints would give an excluded integer chord of the folded contour. Equality only after exponentiation would require a nonzero physical period
\[
\frac1\tau=-\frac{15}{4}-\frac{5\sqrt{15}}4 i,
\]
whose imaginary part lies outside the endpoint difference box. Therefore the numbers
\[
X_j^\pm=m^*_{M,N}p^{r_j^\pm}
\tag{32}
\]
are distinct and nonzero.

Choose one seam \(j_0\), put \(X_*=X_{j_0}^+\), and form the polynomial
\[
H_N(X)=\frac{X}{X_*}
\prod_{X_a\ne X_*}\frac{X-X_a}{X_*-X_a},
\qquad X_a\in\{X_j^+,X_j^-\}_{j=1}^J.
\tag{33}
\]
It has degree \(2J\), no constant term, and takes value one at \(X_*\) and zero at every other seam endpoint. At fixed \(M\), its coefficients and every fixed derivative stay bounded uniformly along the original \(\delta_N\) family. This is an allowed rank-dependent Laurent-polynomial test; its coefficients depend on the prescribed continuum data, not on the integration variables.

Inserting this polynomial into (12)–(13), the empirical moment \(m\) differs from \(m^*_{M,N}\) by \(O_M(N^{-1})\). Each of its finitely many coefficients can therefore be paired with (29). The explicit divergence term in the second line of (13) is only \(O_M(N^{-1})\). It follows that the actual trace-centered reference grid satisfies
\[
\boxed{
\Xi_{N,H_N}(r^{\rm ref})
=\frac{\log N}{N}\,\frac{\mathfrak c_{j_0,N}}{2\pi}
+o_M(\log N/N),
\qquad
\mathfrak c_{j_0,N}\ne0.
}
\tag{34}
\]
The invariance of \(mZ_i\) under every common shift makes this statement independent of the raw-grid centering convention. It is also invariant under every physical center sheet. Thus center symmetry cannot cancel (34) among copies of the same reference configuration.

The fixed-window correction bound of batch 46 changes each tested weak force by \(O_M(N^{-1})\). Its change of the finitely many empirical coefficients is smaller. Such a correction therefore leaves the coefficient in (34) unchanged. Removing it requires the mesoscopic or global force correction; an integral Ward cancellation is not a substitute for that correction.

## Consequence for a proposed contribution

Equation (34) is deterministic. To use it in an integral, one needs signed concentration estimates. A precise necessary condition can be stated without assuming them.

Let a closed physical representative be decomposed as \(\Gamma_N=C_N+K_N\), with every connector and divisor piece assigned to one of the two chains. Write \(I_{C,N}=\int_{C_N}\omega_N\), and let
\[
c_N=\frac{\mathfrak c_{j_0,N}}{2\pi},
\qquad \inf_N|c_N|>0.
\]
Suppose a proposed concentration argument actually establishes
\[
\int_{C_N}
\left[\Xi_{N,H_N}-c_N\frac{\log N}{N}\right]\omega_N
=o_M\!\left(\frac{\log N}{N}|I_{C,N}|\right).
\tag{35}
\]
For instance, a uniform version of (34) on the chain, together with a bounded ratio of total variation to \(|I_{C,N}|\), would suffice. Merely knowing the insertion at one array does not establish (35).

The closed-cycle identity then forces
\[
\boxed{
\int_{K_N}\Xi_{N,H_N}\omega_N
=-c_N\frac{\log N}{N}I_{C,N}
+o_M\!\left(\frac{\log N}{N}|I_{C,N}|\right).
}
\tag{36}
\]
In particular,
\[
\int_{K_N}|\Xi_{N,H_N}|\,|\omega_N|
\ge \bigl(|c_N|+o_M(1)\bigr)
\frac{\log N}{N}|I_{C,N}|.
\tag{37}
\]
This is a necessary complementary Ward-current scale. It rules out a claimed closed-cycle localization in which (35) holds with nonzero core integral and the complementary Ward insertion is negligible at that scale. The same conclusion applies to a union of center copies because the test is neutral.

Equations (36)–(37) do not lower-bound the scalar complementary index integral: its phase and its Ward insertion can vary independently. They also do not establish (35), a global particle inverse, or the incidence of \(C_N\). What is now explicit is the admissible neutral test, its nonzero seam contact, the exact trace-preserving transport of its current, and the closed-cycle cancellation that any proposed original-cycle contribution must satisfy.
