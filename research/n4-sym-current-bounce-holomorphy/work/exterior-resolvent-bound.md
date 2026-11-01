# Exterior resolvent bound for the corrected Maxwell model

The known first-order current equation defines a concrete, positive second-order model on the smooth black-brane exterior. In that model the boundary response has a controlled perturbative remainder on an entire fixed vertical frequency line, with polynomial frequency growth. Consequently its Fourier-integrated first correction is an actual physical-strip asymptotic coefficient of the model. An iteration of the same estimate gives a Gevrey-1 remainder in the parameter \(\gamma\).

These statements concern the explicitly defined truncated operator family below. Its terms beyond first order are a model choice; they are not the unknown higher corrections of type-IIB string theory. The calculation tests the exterior estimate needed in [vertical frequency transfer](vertical-frequency-transfer.md) and demonstrates that the classical interior singularity does not obstruct that estimate for a bounded local exterior perturbation.

## A fixed-temperature operator family

Let \(u=r_h^2/r^2\in(0,1)\), \(F=1-u^2\), and \(n=Q/(2\pi T)\), with \(\operatorname{Re}n>0\). Wick rotating the boundary-equivalent equation in [current core perturbation](current-core-perturbation.md), and retaining its fixed-temperature first-order coefficients, gives the following exact model definition:

\[
\mathcal L_\gamma(n)B
=B''+(p_0+\gamma p_1)B'
-n^2k_0(1+\gamma c)B=0,
\tag{1}
\]

where

\[
p_0=\frac{F'}F,
\qquad k_0=\frac1{uF^2},
\qquad
p_1=-\frac{5u}{72}(2340-19450u^2+8493u^4),
\]

\[
\begin{aligned}
c(u)&=\frac{265}{8}
+\frac{u^2}{16}(2600-9081u^2+5951u^4)\\
&=\frac{F(u)}{16}(530+3130u^2-5951u^4).
\end{aligned}
\tag{2}
\]

In particular, \(c(0)=c_0=265/8\) and \(c(1)=0\). The horizon exponents of this model remain \(\pm n/2\) exactly. The required solution has boundary source one and the decaying/incoming horizon behavior \(B\sim F^{n/2}\).

Put

\[
P(u)=-\frac5{144}(2340u^2-9725u^4+2831u^6),
\qquad P'=p_1,
\]

\[
a_\gamma=F e^{\gamma P},
\qquad
b_\gamma=\frac{e^{\gamma P}(1+\gamma c)}{uF}.
\tag{3}
\]

Then (1) is equivalent to

\[
(a_\gamma B')'-n^2b_\gamma B=0.
\tag{4}
\]

Choose a fixed \(\gamma_0>0\) with \(\gamma_0\|c\|_\infty<1/2\). For real \(|\gamma|\leq\gamma_0\), both coefficients are positive and uniformly comparable to

\[
a_0=F,\qquad b_0=\frac1{uF}.
\]

All constants below may depend on this fixed interval and on the displayed coefficient polynomials, but not on frequency or perturbative order. Exponentiating \(P\) is only an integrating factor: the differential equation (1) is exactly linear in \(\gamma\).

## Form domain and complex-frequency coercivity

Let \(V\) be the normalizable form domain with zero boundary trace at \(u=0\), finite

\[
q_0(v)=\int_0^1a_0|v'|^2du,
\qquad
m_0(v)=\int_0^1b_0|v|^2du,
\]

and define

\[
\|v\|_{E_n}^2=q_0(v)+|n|^2m_0(v).
\tag{5}
\]

For \(\operatorname{Re}n\geq\sigma_0>0\), this is an equivalent Hilbert norm on the same domain. Write \(q_\gamma,m_\gamma\) for the corresponding positive forms from (3). If \(\sigma=\operatorname{Re}n\),

\[
\operatorname{Re}\frac{q_\gamma(v)+n^2m_\gamma(v)}n
=\frac{\sigma}{|n|^2}q_\gamma(v)+\sigma m_\gamma(v)
\geq c_*\frac{\sigma}{|n|^2}\|v\|_{E_n}^2.
\tag{6}
\]

Thus the rotated Lax–Milgram estimate gives the inverse bound

\[
\boxed{
\|\mathcal R_\gamma(n)\|_{E_n^*\to E_n}
\leq C\frac{|n|}{\operatorname{Re}n},}
\tag{7}
\]

for the weak equation associated with \(-(a_\gamma v')'+n^2b_\gamma v\). This permits large imaginary frequency and does not require \(n^2\) itself to have positive real part. It also excludes a normalizable homogeneous solution in the right half-plane.

Choose a smooth boundary lift \(\eta\), equal to one near zero and supported in \(u<1/2\), and write \(B_\gamma=\eta+v_\gamma\). The lift is not in \(L^2(b_0du)\), but its weak source is bounded on \(V\). Near zero, Hardy's inequality gives

\[
\int_0^{1/2}\frac{|v|}{u}\,du
\leq C\left\|\frac vu\right\|_{L^2(0,1/2)}
\leq C\|v'\|_{L^2(0,1/2)}.
\tag{8}
\]

Consequently

\[
\|\mathcal F_{\gamma,n}\|_{E_n^*}
\leq C(1+|n|^2),
\qquad
\boxed{\|v_\gamma\|_{E_n}\leq C N^3,}
\quad N=1+|n|,
\tag{9}
\]

uniformly for \(\operatorname{Re}n\geq\sigma_0\). No inverse scalar mass or information at \(u>1\) enters this construction. Near the horizon, finite form energy selects \(F^{n/2}\) when \(\operatorname{Re}n>0\).

## An order-uniform perturbation estimate

Let

\[
\mathcal V(n)=p_1\partial_u-n^2k_0c,
\qquad \mathcal L_\gamma=\mathcal L_0+\gamma\mathcal V.
\]

For a zero-source \(v\in V\), multiplication of \(\mathcal Vv\) by \(a_\gamma\) defines a weak source satisfying

\[
\left|\int_0^1a_\gamma(\mathcal Vv)\overline\phi\,du\right|
\leq C\|v\|_{E_n}\|\phi\|_{E_n}.
\tag{10}
\]

For the derivative term, use \(a_\gamma^2p_1^2/a_0\leq Cb_0\), giving a bound \(C|n|^{-1}\|v\|_{E_n}\|\phi\|_{E_n}\). For the other term, \(a_\gamma k_0c=e^{\gamma P}b_0c\), and the factors \(|n|^2\) cancel the two mass-norm factors in (5). The lower bound on \(\operatorname{Re}n\) absorbs \(|n|^{-1}\).

Define coefficient fields by

\[
\mathcal L_0 B_0=0,\qquad
\mathcal L_0 B_k=-\mathcal V B_{k-1}\quad(k\geq1),
\tag{11}
\]

with unit source for \(B_0\), zero source for \(k\geq1\), and finite horizon form energy. The first source \(\mathcal V B_0\) is handled by splitting \(B_0=\eta+v_0\) and using (8). Equations (7), (9), and (10) then give constants independent of \(k\) such that

\[
\boxed{\|B_k\|_{E_n}\leq C_0C_1^kN^{k+3},
\qquad k\geq1.}
\tag{12}
\]

For a truncation at order \(m-1\), put

\[
r_m=B_\gamma-\sum_{k=0}^{m-1}\gamma^kB_k.
\]

Because (1) is linear in \(\gamma\), the exact identity is

\[
\mathcal L_\gamma r_m=-\gamma^m\mathcal V B_{m-1}.
\tag{13}
\]

The same inverse estimate gives

\[
\boxed{\|r_m\|_{E_n}
\leq C_0(C_1|\gamma|)^mN^{m+3},
\qquad m\geq1.}
\tag{14}
\]

For \(m=1\), the source/lift argument used for \(B_1\) supplies the estimate. For \(m\geq2\), (10) applies directly. This is a remainder identity for every real \(|\gamma|\leq\gamma_0\); it is not an assertion that a Neumann series converges when \(|\gamma n|\) is large.

## Boundary response and contact control

The coefficients near zero obey

\[
p_0+\gamma p_1=O(u),
\qquad
k_0(1+\gamma c)=\frac{1+\gamma c_0}{u}+O(u).
\]

The unit-source solution therefore has

\[
B_\gamma(u,n)
=1+n^2(1+\gamma c_0)u\log u+g_\gamma(n)u+o(u).
\tag{15}
\]

This expansion, including existence of its finite coefficient, also follows from the energy solution. Subtract the known \(u\log u\) term with a fixed smooth cutoff near zero. The remaining second derivative is locally in \(L^2\): the only singular term left is a bounded coefficient times \((B_\gamma-1)/u\), controlled by (8). Its first derivative consequently has a boundary trace.

The logarithmic coefficient in (15) is exactly linear in \(\gamma\) in this model. Thus \(B_1\) has logarithmic term \(c_0n^2u\log u\), while \(B_k\), \(k\geq2\), and \(r_m\), \(m\geq2\), have none. On a fixed interval \((0,u_*)\), their equations and Hardy's inequality give

\[
\|r_m''\|_{L^2(0,u_*)}
\leq C N^2\left(
\|r_m\|_{H^1(0,u_*)}
+|\gamma|^m\|B_{m-1}\|_{H^1(0,u_*)}
\right).
\tag{16}
\]

Local \(H^1\) norms are bounded by (5), since \(a_0\) stays positive there and the fields have zero boundary trace. The trace estimate for \(r_m'\), combined with (12)–(14), proves

\[
\boxed{
\left|g_\gamma(n)-\sum_{k=0}^{m-1}\gamma^kg_k(n)\right|
\leq C_0(C_1|\gamma|)^mN^{m+5}.}
\tag{17}
\]

The constants remain independent of \(m\). The \(m=1\) case follows after subtracting its explicit \(\gamma c_0n^2u\log u\) term; its regularized second derivative is bounded by \(CN^6\). The analogous subtraction gives \(|g_0|\leq CN^5\), \(|g_1|\leq CN^6\), and the same trace argument gives \(|g_k|\leq C_0C_1^kN^{k+5}\) for every \(k\geq2\).

The fixed-temperature vacuum normalization used in [the exact first-order spectral calculation](current-monodromy-variation.md) is

\[
\bar g_\gamma(n)=\frac{g_\gamma(n)}{1+\gamma c_0}.
\tag{18}
\]

Shrink \(\gamma_0\) if necessary so that the denominator stays positive. Its geometric expansion does not change the order-uniform bound (17). Explicitly, if \(\bar g_k+c_0\bar g_{k-1}=g_k\), then

\[
\bar g_\gamma-\sum_{k<m}\gamma^k\bar g_k
=\frac{g_\gamma-\sum_{k<m}\gamma^kg_k
-c_0\gamma^m\bar g_{m-1}}{1+\gamma c_0}.
\tag{19}
\]

The geometric convolution is bounded by enlarging \(C_1^m\). This retains the normalization at every order. A change of the finite \(u\log u\) subtraction scale adds an affine frequency contact term, removed by the divided difference below.

## A positive spectral representation for the model

The operator \(A_\gamma=-b_\gamma^{-1}\partial_u(a_\gamma\partial_u)\), with the normalizable boundary condition, is nonnegative and self-adjoint on \(L^2(b_\gamma du)\). This gives the model a positive spectral representation without using a uniform high-frequency approximation.

One can see the subtraction count directly. Let \(B_s\) denote the source-one solution at real \(n^2=s>0\), and let \(R_s=(A_\gamma+s)^{-1}\). The field \(B_s\) is not in \(L^2(b_\gamma du)\), but it is a bounded functional on the form domain by the lift and Hardy argument. Its differences satisfy

\[
B_s-B_t=-(s-t)R_sB_t.
\]

Green's identity at a boundary cutoff gives the first response divided difference as a universal logarithmic contact term minus \(\int b_\gamma B_sB_t\). Taking one further divided difference removes that term and yields

\[
g_\gamma[s,t,r]=\langle B_t,R_sB_r\rangle.
\tag{20}
\]

These pairings are finite form-dual pairings. With a fixed reference \(s_*>0\), the spectral theorem and \(B_t=(A_\gamma+s_*)(A_\gamma+t)^{-1}B_{s_*}\) turn (20) into

\[
g_\gamma[s,t,r]
=\int_{[0,\infty)}
\frac{d\mathfrak m_\gamma(x)}{(x+s)(x+t)(x+r)},
\qquad d\mathfrak m_\gamma\geq0.
\tag{21}
\]

For example, apply the spectral theorem to \((A_\gamma+s_*)^{-1/2}B_{s_*}\in L^2\); multiplying its finite spectral measure by \((x+s_*)^3\) defines \(d\mathfrak m_\gamma\). Equation (20) at \(s=t=r=s_*\) shows that \(\int(x+s_*)^{-3}d\mathfrak m_\gamma<\infty\). Division by the positive factor in (18) preserves positivity. Analytic continuation gives (21) for the right-half-plane frequency variable.

Thus the exact thermal contour formula of [vertical frequency transfer](vertical-frequency-transfer.md) applies to this model. The usual ingoing spectral response has the same sign: for real Lorentzian frequency, the conserved flux \(a_\gamma\operatorname{Im}(B^*B')\) at the horizon is positive and equals the imaginary boundary response. No independent condition at the future singularity has been introduced.

## A uniform vertical-line remainder

Use the model Euclidean function \(\bar G_\gamma(s)=\bar g_\gamma(\sqrt s)\), and define

\[
\mathcal H_\gamma(n)=\bar G_\gamma[n^2,1,4].
\]

Fix \(0<\sigma_0\leq\operatorname{Re}n\leq\sigma_1<1\). The interpolation denominators satisfy \(|n^2-1|,|n^2-4|\geq cN^2\). Applying (17) at \(n\) and at the two fixed real anchor frequencies gives

\[
\boxed{
\left|\mathcal H_\gamma(n)
-\sum_{k=0}^{m-1}\gamma^k\mathcal H_k(n)\right|
\leq C_0(C_1|\gamma|)^mN^{m+1}.}
\tag{22}
\]

The anchor bounds merely enlarge the exponential-in-order constant. In particular,

\[
\boxed{|\mathcal H_\gamma-\mathcal H_0-\gamma\mathcal H_1|
\leq C\gamma^2(1+|n|)^3.}
\tag{23}
\]

This holds on the whole vertical strip, so it also holds on every logarithmic segment \(|\operatorname{Im}n|\leq A\log(1/|\gamma|)\). Taking \(\sigma_0>1/2\) gives the line requested for the thermal contour, while the exterior energy estimate itself only needed \(\sigma_0>0\).

For the original current normalization, \(G_E(Q^2)=4\pi A\bar g_\gamma(Q/(2\pi))+P_1(Q^2)\), with \(A=\pi^3/12\) and an affine contact polynomial. The rescaling of frequency and the constant prefactor do not change any bound above. In particular, the physical second divided difference at anchors \((2\pi)^2,(4\pi)^2\) equals \(\mathcal H_\gamma(Q/(2\pi))/48\).

## Actual model strip expansion and Gevrey order

Let \(D_\gamma=C_\gamma''\) be the model's contact-free thermal response. Insert (22) in the exact vertical contour. For \(K\Subset S\), take \(b=\sup_K|\operatorname{Im}z|<1/2\). Along \(n=\sigma+it\), its thermal damping is \(e^{-\delta|t|}\), where \(\delta=\pi(1-2b)>0\). The contour polynomial has degree six. Therefore

\[
\begin{aligned}
\left\|D_\gamma-\sum_{k<m}\gamma^kD_k\right\|_K
&\leq C_K(C_1|\gamma|)^m
\int_0^\infty(1+t)^{m+7}e^{-\delta t}dt\\
&\leq C_K(C_2|\gamma|)^m\Gamma(m+8).
\end{aligned}
\tag{24}
\]

The same argument gives \(\Gamma(m+8+j)\) after \(j\) time derivatives. Since the finite polynomial factor \(\Gamma(m+8+j)/m!\) is absorbed by another exponential-in-order constant, there are constants independent of \(m\) and \(\gamma\) such that

\[
\boxed{
\left\|D_\gamma-\sum_{k<m}\gamma^kD_k\right\|_K
\leq C_K A_K^m m!\,|\gamma|^m,
\qquad m\geq1,\quad |\gamma|\leq\gamma_0.}
\tag{25}
\]

Thus this explicitly defined model has an actual Gevrey-1 expansion in \(\gamma\) on the physical strip. In particular, its \(D_1\) is the derivative of the Fourier-integrated formal first correction already computed from the strict equations. Evenness also gives the corresponding expansion for \(C_\gamma(z)-C_\gamma(0)\). A genuinely static integration constant is not fixed by the nonzero-frequency response and remains separate.

The result is compatible with the first correction's \(\gamma\nu^4e^{-c\nu}\) oscillatory enhancement. That statement concerns large frequency at a fixed perturbative order. It does not give an order-uniform estimate of all coefficients, their prefactors, or their remainders. The resolvent iteration in (11)–(14) provides exactly that missing order-uniform information for the present local model. Iterating the isolated inner frequency power while ignoring these operator bounds would incorrectly infer its Gevrey order.

## What this proves about the EFT task

The corrected Maxwell model supplies the following concrete sufficient structure: positive exterior coefficients comparable to the classical ones, a local perturbation bounded uniformly between the frequency-dependent energy space and its dual, an analytic boundary normalization, and the fixed source/contact prescription. Under those conditions the singular Lorentzian interior does not enter the physical-strip remainder estimate. The exterior resolvent alone identifies the first strip coefficient and controls all orders of this particular model.

The exact type-IIB completion has not been shown to satisfy this structure. Independent higher-derivative operators and massive string fields may produce different frequency and order dependence, or a nonlocal effective operator after massive fields are eliminated. Equation (1) chooses its continuation beyond first order; the original first-order derivation does not authorize treating that choice as exact SYM. In particular, neither the Gevrey order in (25) nor any conclusion about model off-strip singularities transfers to the full string theory.

The useful next input for exact SYM is consequently explicit: a comparison of its Euclidean exterior current operator with this low-order model, in a norm strong enough to imply a bound such as (23) on the logarithmic complex-frequency window. Proving that comparison would close the finite-order interchange gap. It would still not, by itself, decide the common bounce-neighborhood proposition.
