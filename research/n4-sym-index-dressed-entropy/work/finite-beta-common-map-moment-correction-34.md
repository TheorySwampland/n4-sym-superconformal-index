# Common complex displacement of the staged law

Date: 2026-10-23. A common periodic complex displacement of size \(M^{-2}\) cancels the leading positive and negative stationary moments of the staged law simultaneously. Color-dependent displacement is not necessary for this moment cancellation. An explicit profile leaves every fixed retained moment of size \(O(M^{-2}+N^{-1})\), retains the complete original modular source, and admits a uniform weighted estimate over all retained harmonics. This does not establish a particlewise force estimate or an exact critical point. The deduction awaits separate independent review.

The coarse law and its defect are those of [the mesoscopic obstruction](finite-beta-mesoscopic-newton-obstruction-33.md). The exact moment equations, valid at every integer mode, are [the finite-rank identities](finite-beta-real-limit-moment-rigidity-32.md). The coefficient \(\sigma_n\) below is [the complete triangular acoustic symbol](finite-beta-triangular-acoustic-jacobian-32.md).

## Moment functional and displacement

Put \(I_p=[p/M,(p+1)/M]\), \(p_M(x)=(p+1/2)/M\) on \(I_p\), and
\[
q_M(x)=x-p_M(x).
\]
The initial law assigns weights \(1-p_M(x)\) and \(p_M(x)\) to \(r=x\) and \(r=x-1\), respectively, against \(dx\). Apply the same displacement to both colors:
\[
r=x-\epsilon\longmapsto x-\epsilon+u(x),
\qquad \epsilon\in\{0,1\}.
\tag{1}
\]
The probabilities remain fixed. Assume \(u\) is periodic and \(\int_0^1u(x)\,dx=0\), so that the pushed law has mean zero.

Write \(z_m=2\pi im\). Its moments are exactly
\[
a_m(u)=\int_0^1e^{z_m(x+u(x))}\,dx,
\qquad
b_m(u)=\int_0^1(q_M(x)+u(x))e^{z_m(x+u(x))}\,dx.
\tag{2}
\]
In particular, the displacement changes both the conditional lift and the test function.

At a fixed original regulator \(\delta_N=\beta/N^2\), set
\[
\alpha_l=\frac{C_l(\delta_N)}{2\pi i}+lV_l(\delta_N),
\qquad
\beta_l=lC_l(\delta_N).
\tag{3}
\]
For any mean-zero law in the source strip, define its stationary-moment functional by the right side of the exact finite-rank identity:
\[
\begin{aligned}
\mathcal D_m&=b_m+\left(1-\frac mN\right)a_m
+\sum_{j=1}^{m-1}a_ja_{m-j}+E_m,\qquad m>0,\\
\mathcal D_{-m}&=b_{-m}-\left(1-\frac mN\right)a_{-m}
-\sum_{j=1}^{m-1}a_{-j}a_{-(m-j)}+E_{-m},\\
E_m&=\sum_{l\ge1}\Big[
\alpha_l(a_{m+l}a_{-l}-a_{m-l}a_l)\\
&\hspace{28mm}
+\beta_l(b_{m+l}a_{-l}-a_{m+l}b_{-l}
+b_{m-l}a_l-a_{m-l}b_l)\Big].
\end{aligned}
\tag{4}
\]
For an empirical law away from the divisors, this equals the actual force moment
\[
\mathcal D_m=\frac1{2\pi iN}\sum_i e^{2\pi imr_i}f_{N,i}.
\]
For the nonatomic pushed law, (4) is the moment functional being estimated; no particlewise principal-value force is assumed. The term \(m/N\) is retained as a useful comparison with empirical laws. The formula and estimates remain valid when this term is omitted.

## Linear response and the moving test

For a general initial conditional lift mean \(q(x)\), write
\[
U_m=\int_0^1u(x)e^{z_mx}\,dx,
\qquad
Q_m[u]=\int_0^1q(x)u(x)e^{z_mx}\,dx.
\]
Differentiating (2) at zero displacement gives
\[
\boxed{
\delta a_m=z_mU_m,\qquad
\delta b_m=U_m+z_mQ_m[u].
}
\tag{5}
\]
The second summand in \(\delta b_m\) must be retained. It differentiates the test \(e^{z_mr}\), rather than the explicit lift \(r\).

At the triangle, \(q=0\). For \(n=|m|\ge1\), the complete source linearizes to
\[
\delta E_m=-\operatorname{sgn}(m)\alpha_n\,\delta a_m-\beta_n\,\delta b_m.
\]
Consequently
\[
\boxed{
\delta\mathcal D_m
=\left[\frac{\sigma_n(\delta_N)}{2\pi i}
-\frac{2\pi in^2}{N}\right]U_m,
}
\tag{6}
\]
where
\[
\sigma_n=-4\pi^2n+2\pi i-4\pi inC_n+4\pi^2n^2V_n.
\]
The same coefficient acts at both signs of \(m\). A complex periodic \(u\) has independent Fourier coefficients \(U_m\) and \(U_{-m}\), so this diagonal map supplies no incompatibility between the two stationary sectors. The leading correction below is purely imaginary, as this independence requires for the given opposite defects.

For the sawtooth, put \(q_m=\int q_M(x)e^{z_mx}\,dx\). Thus
\[
q_m=
\begin{cases}
(2\pi im)^{-1},&m\in M\mathbb Z\setminus\{0\},\\
0,&\text{otherwise}.
\end{cases}
\]
The exact linearization of (4) at the staged law is
\[
\begin{aligned}
\delta\mathcal D_m
={}&\left[\frac{\sigma_n}{2\pi i}-\frac{2\pi in^2}{N}\right]U_m
+z_m(1-\beta_n)Q_m[u]+\mathcal R_m[u],\\
\mathcal R_m[u]
={}&\sum_{l\ge1}\beta_l\Big[
q_{m+l}\delta a_{-l}-\delta a_{m+l}q_{-l}
+q_{m-l}\delta a_l-\delta a_{m-l}q_l\Big].
\end{aligned}
\tag{7}
\]
Here \(\delta a_j=z_jU_j\), including \(\delta a_0=0\). Equation (7) follows by differentiating every factor in the full source; the quadratic cotangent term has zero derivative at uniform folding. It keeps the additional moving-test term and all couplings to the pre-existing sawtooth moments.

For \(m=kM\), fixed \(k\), and \(\|u\|_\infty=O(M^{-2})\),
\[
|z_mQ_m[u]|
\le 2\pi kM\,\frac1{2M}\,\|u\|_\infty
=O(kM^{-2}).
\tag{8}
\]
Thus this term matters at the next order, but does not obstruct cancellation of the initial \(M^{-1}\) defect. When \(u\) has period \(1/M\), every summand in \(\mathcal R_{kM}\) that survives has \(l\in M\mathbb Z\), and its source coefficient decays geometrically in \(M\).

The same distinction appears directly for a moving finite configuration. If \(r_i(t)=r_i+tu_i\), then
\[
\left.\frac{d}{dt}\mathcal D_m(r(t))\right|_{t=0}
=\frac1{2\pi iN}\sum_i e^{z_mr_i}(\mathsf J_Nu)_i
+\frac mN\sum_i e^{z_mr_i}u_if_{N,i}.
\tag{9}
\]
The second term vanishes at an exact critical point, but is present when differentiating a defect at an approximate one. A fixed-test Jacobian compression alone is not the derivative of the moment defect there.

## Explicit common profile

Define the continuous periodic displacement
\[
\boxed{
u_M(x)=-\frac{i}{2\pi^2M^2}
\sum_{j=1}^{\infty}\frac{\sin(2\pi jMx)}{j^2}.
}
\tag{10}
\]
The series is absolutely convergent, has mean zero, and satisfies
\[
\|u_M\|_\infty\le\frac1{2\pi^2M^2}\sum_{j\ge1}\frac1{j^2}
=\frac1{12M^2}.
\tag{11}
\]
It is common to the two colors and is purely imaginary. This is the leading part of the acoustic profile in the batch-33 note; no truncation of the physical source is made in the residual calculation below.

On \(I_p\), set \(t=Mx-p\), \(Q(t)=t-1/2\), and
\[
v(t)=Mu_M(x)=-\frac{i}{2\pi^2M}
\sum_{j\ge1}\frac{\sin(2\pi jt)}{j^2}.
\]
Let
\[
A_k=\int_0^1e^{2\pi ik(t+v(t))}\,dt,\qquad
B_k=\int_0^1(Q(t)+v(t))e^{2\pi ik(t+v(t))}\,dt.
\tag{12}
\]
Exact summation over the \(M\) cells gives
\[
a_{kM}=A_k,\qquad b_{kM}=\frac{B_k}{M},
\qquad
a_m=b_m=0\quad(m\notin M\mathbb Z).
\tag{13}
\]
Also \(A_0=1\) and \(B_0=0\). Every term of (4) preserves this symmetry, so
\[
\boxed{\mathcal D_m=0\quad(m\notin M\mathbb Z).}
\tag{14}
\]

For \(k\ne0\), the Fourier coefficient of \(v\) and the first variation of \(A_k\) are
\[
\int_0^1v(t)e^{2\pi ikt}\,dt
=\frac{\operatorname{sgn}(k)}{4\pi^2Mk^2},
\qquad
L_k:=2\pi ik\int_0^1v(t)e^{2\pi ikt}\,dt
=\frac{i}{2\pi M|k|}.
\tag{15}
\]
The unshifted lift moment is
\[
B_k^{(0)}=\int_0^1Q(t)e^{2\pi ikt}\,dt=\frac1{2\pi ik}.
\]
Hence both signs cancel:
\[
\boxed{\frac{B_k^{(0)}}{M}+\operatorname{sgn}(k)L_k=0.}
\tag{16}
\]
No relation between the two colors has been changed.

## Uniform residual estimate

For all integers \(M,k\ge1\) and \(N\ge2\), at the original regulator,
\[
\boxed{
|\mathcal D_{\pm kM}|
\le e^{\pi k/(6M)}
\left(\frac{k^3}{M^2}+\frac{k^2}{N}\right).
}
\tag{17}
\]
The same estimate without \(k^2/N\) holds for the continuum moment functional.

Here is a direct proof with explicit margins. Set
\[
c=\frac1{12},\qquad a=2\pi c=\frac\pi6,\qquad
\zeta=\frac aM.
\]
Since \(\|v\|_\infty\le c/M\), elementary exponential remainders give, for \(k\ne0\),
\[
\begin{aligned}
|A_k-L_k|&\le\frac{\pi^2k^2}{72M^2}e^{\zeta|k|},\\
|A_k|&\le\frac{a|k|}{M}e^{\zeta|k|},\\
|B_k-B_k^{(0)}|&\le\frac{1+\pi|k|}{12M}e^{\zeta|k|}.
\end{aligned}
\tag{18}
\]
In the second line, the zero Fourier coefficient of the unperturbed exponential was subtracted. The last line bounds separately the explicit \(v\) in the lift and the change in the exponential, using \(|Q|\le1/2\). It therefore includes the moving-test term.

For positive \(k\), (4) reduces exactly to
\[
\mathcal D_{kM}
=\frac{B_k}{M}
+\left(1-\frac{kM}{N}\right)A_k
+\sum_{j=1}^{k-1}A_jA_{k-j}
+E_{kM},
\tag{19}
\]
with the corresponding minus signs in the negative sector. Equations (16)–(18), and
\(\sum_{j=1}^{k-1}j(k-j)=k(k^2-1)/6\), yield
\[
|\mathcal D_{\pm kM}-E_{\pm kM}|
\le e^{\zeta k}
\left[
\frac{P(k)}{M^2}+\frac{ak^2}{N}
\right],
\tag{20}
\]
where
\[
P(k)=\frac{\pi^2k^2}{72}
+\frac{1+\pi k}{12}
+\frac{\pi^2k(k^2-1)}{216}
<0.53\,k^3.
\tag{21}
\]

It remains to retain and bound the entire source. The established physical estimates imply, uniformly at the original regulators for \(N\ge2\),
\[
|\alpha_l|\le3.47\,400^{-l},
\qquad
|\beta_l|\le1.02\,400^{-l}.
\tag{22}
\]
Symmetry (13) reduces the exact source to
\[
\begin{aligned}
E_{kM}=\sum_{l\ge1}\Big[
&\alpha_{lM}(A_{k+l}A_{-l}-A_{k-l}A_l)\\
&+\frac{\beta_{lM}}M
(B_{k+l}A_{-l}-A_{k+l}B_{-l}
+B_{k-l}A_l-A_{k-l}B_l)\Big].
\end{aligned}
\tag{23}
\]
All original harmonics that can contribute are still present.

For every integer \(j\),
\[
|A_j|\le e^{\zeta|j|},\qquad
|B_j|\le d\,e^{\zeta|j|},
\qquad
d=\frac12+\frac cM\le\frac7{12}.
\]
In each product \(A_pA_q\) in (23), \(p+q=k\ne0\), so at least one index is nonzero. Applying the second line of (18) to such a factor gives
\[
|A_pA_q|\le\frac{a(|p|+|q|)}M e^{\zeta(|p|+|q|)}.
\]
With
\[
\tau=400^{-M}e^{2\zeta},\qquad
c_1=2a(3.47)<3.64,\qquad
c_2=4(1.02)\frac7{12}=2.38,
\]
the full, absolutely convergent series therefore satisfies
\[
\boxed{
|E_{\pm kM}|
\le\frac{e^{\zeta k}}M\frac{\tau}{1-\tau}
\left[c_1k+\frac{2c_1}{1-\tau}+c_2\right].
}
\tag{24}
\]
This also exhibits the stronger \(O((k+1)400^{-M}/M)\) source scale at fixed \(k\).

For a simple bound uniform in \(M\ge1\), put
\[
q_*=\frac{e^{\pi/3}}{400}<0.0072.
\]
Then \(\tau\le q_*^M\), \(M\tau/(1-\tau)\le q_* /(1-q_*)\), and (24) gives
\[
|E_{\pm kM}|<0.097\,\frac{k}{M^2}e^{\zeta k}.
\tag{25}
\]
Combining (20), (21), and (25), and using \(a<1\), proves the deliberately rounded bound (17).

The derivation only requires the bounded continuous profile (10). Its logarithmic derivative at cell endpoints does not affect the holomorphic moment integrals, the exponential remainder estimates, or normal convergence of the source.

## Consequence and scope

At every fixed \(k\),
\[
\mathcal D_{\pm kM}=O_k(M^{-2}+N^{-1}),
\]
whereas the uncorrected defects have size asymptotic to \(1/(2\pi kM)\). Thus a common complex map improves both stationary sectors beyond order \(M^{-1}\).

The estimate is uniform on an increasing band. If
\[
K=o(M^{1/3}),\qquad \frac{MK^2}{N}\longrightarrow0,
\]
then
\[
\max_{1\le k\le K}|\mathcal D_{\pm kM}|=o(M^{-1}).
\tag{26}
\]
For a uniform improvement relative to each original \(1/(kM)\) defect, the sufficient conditions are
\[
K=o(M^{1/4}),\qquad \frac{MK^3}{N}\longrightarrow0.
\tag{27}
\]

There is also a global weighted statement:
\[
\boxed{
\sum_{k\ge1}4^{-k}
\bigl(|\mathcal D_{kM}|+|\mathcal D_{-kM}|\bigr)
\le\frac{24}{M^2}+\frac7N.
}
\tag{28}
\]
Indeed, \(4^{-1}e^{\pi/(6M)}<3/7\), and the elementary power sums give
\[
2\sum_{k\ge1}k^3(3/7)^k=\frac{2982}{128}<24,
\qquad
2\sum_{k\ge1}k^2(3/7)^k=\frac{105}{16}<7.
\]

For comparison, if the two colors have displacements \(u_0,u_1\), their linear moments depend on
\[
h=(1-p_M)u_0+p_Mu_1,\qquad
k_{\mathrm{lift}}
=q_Mh+p_M(1-p_M)(u_0-u_1),
\]
through
\[
\delta a_m=z_m\widehat h_m,\qquad
\delta b_m=\widehat h_m+z_m\widehat{k_{\mathrm{lift}}}_m.
\tag{29}
\]
A color-dependent displacement supplies an additional lift response, but equations (10)–(28) prove that this extra variable is not required for the leading stationary-moment cancellation.

None of these estimates supplies an inverse on the microscopic or interface complement, bounds the mean absolute force from above, or produces an exact stationary array. Small stationary moments are necessary rather than sufficient for those conclusions. In particular, the unchanged color weights and the remaining \(q_M=O(M^{-1})\) conditional mean are compatible with the cancellation because the small complex displacement generates folded moments \(A_k=O(M^{-1})\) of the required phase. The argument neither asserts nor excludes an exact common-map solution of all moment equations.
