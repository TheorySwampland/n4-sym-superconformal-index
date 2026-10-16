# Action of a captured wall packet

Date: 2026-10-16. This note retains the combined modular action of a far outlier, its captured eigenvalues, and the remaining signed core. In a fixed trace-free chart, the exact polynomial action has a uniform negative real part of order \(N/\beta^2\), and every increase of a ladder height strengthens it. An exact reduction of the moving core center leaves all unbounded ladder dependence in periodic elliptic multipliers. Those multipliers contract on a separated core torus. For each fixed finite packet away from the wall, the analytic-core representation and its norm are also proved, including the defect and inverse Jacobian; its complete ladder is exponentially suppressed. The subsequent [wall-packet.md](wall-packet.md) proves a uniform extension to growing packets \(2\leq k\leq\kappa N\), \(\kappa<1/2\). None of these results identifies every term of an actual compact-contour deformation.

## Parameter and cell

Use

\[
\tau=b(-1/\sqrt3+i),\qquad b=\beta/(2\pi),\qquad
\Delta=(1+2\tau)/3,
\]

and \(L(u)=\operatorname{Re}u+\operatorname{Im}u/\sqrt3\). Then \(L(\tau)=0\) and \(L(\Delta)=1/3\). Fix a real outlier

\[
t=1/3+s,\qquad \rho<s<1/6.
\tag{1}
\]

Capture \(k\) particles at

\[
c_i=s-M_i\tau,\qquad M_i=m_i+2/3,\qquad m_i\in\mathbb Z_{\ge0}.
\tag{2}
\]

Put \(n=N-1-k>0\), \(K=N-3\), \(S=\sum_iM_i\), and

\[
T=t+\sum_i c_i=T_0-\tau S,
\qquad T_0=(k+1)s+1/3,
\qquad X=Ns+1/3.
\tag{3}
\]

The \(SU(N)\) trace constraint fixes the untouched-core mean to \(c=-T/n\). Write its coordinates as \(u_a=c+\xi_a\), with \(\sum_a\xi_a=0\). The capture–core bracket at the center is

\[
r=s-L(c)=\frac{X}{n}.
\tag{4}
\]

The strict cell used below has \(0<r<1/3\), with a positive margin at both ends. Core relative contours must be narrow enough in \(L\) to retain that margin. The external–core bracket is then \(1/3+r\), the capture–core bracket is \(r\), and core–core interactions are central. For \(k\le\kappa N\), any fixed \(\kappa<1/2\), and (1), such a margin exists for sufficiently large \(N\). Requiring the remaining core to stay in the original smaller compact clump imposes a further geometric restriction; it is not supplied by (4).

## Exact polynomial

The modular cubic is

\[
Q_\tau(x)=-\frac{B_3(x)}{6\tau^2}
+\frac{B_2(x)}{2\tau}-\frac5{12}B_1(x)+\frac\tau{12},
\qquad
Q_\tau(x+1)-Q_\tau(x)
=-\frac{x^2}{2\tau^2}+\frac{x}{\tau}-\frac5{12}.
\tag{5}
\]

These are the conventions of [contour-tail.md](contour-tail.md). Keep the exact central hyperbolic vector factor separate from the polynomial. After removing the common all-clumped constant, the central Gaussian polynomial is \(\pi i\sum_{i<j}(u_i-u_j)^2/\tau^2\). For an external–core difference \(d=t-u\), the three negative chiral arguments acquire an integer shift. Their exact correction is

\[
\begin{aligned}
\delta E(d)
&=6\pi i\,[Q_\tau(\Delta-d+1)-Q_\tau(\Delta-d)]\\
&=-\frac{3\pi i}{\tau^2}(d-1/3)^2
-\frac{2\pi i}{\tau}(d-1/3)+\frac{\pi i}{6}.
\end{aligned}
\tag{6}
\]

At an external–capture wall, \(d=\Delta+m\tau\), this correction is \(-3\pi i(m+1)^2+\pi i/2\), which is purely imaginary. Choosing either adjacent polynomial branch there therefore does not change the real action at the pole. The singular modular factor still has to be retained when taking the residue.

Choose the central branch for external–capture pairs and apply (6) to the \(n\) external–core pairs. The full polynomial is

\[
E_{\rm pol}
=\frac{\pi i}{\tau^2}
\left[\sum_{i<j}(u_i-u_j)^2
-3\sum_{a=1}^{n}(s-u_a)^2\right]
-\frac{2\pi i}{\tau}\sum_{a=1}^{n}(s-u_a)
+\frac{n\pi i}{6}.
\tag{7}
\]

Using the trace constraint before taking a magnitude gives

\[
E_{\rm pol}
=\frac{\pi iK}{\tau^2}\sum_a\xi_a^2
+\frac{\pi iA_0}{\tau^2}
-\frac{2\pi iX}{\tau}\left(1+\frac{KS}{n}\right)
+i\pi\left(\frac{KS^2}{n}+N\sum_iM_i^2+2S+\frac n6\right),
\tag{8}
\]

where

\[
\begin{aligned}
A_0
&=\frac K nT_0^2+N(t^2+ks^2)-3ns^2-6sT_0\\
&=\frac{N^2(k-2)}n s^2
+\frac{2NK}{3n}s+\frac N9+\frac K{9n}.
\end{aligned}
\tag{9}
\]

Thus the remaining traceless core has exactly level \(K=N-3\), independently of all ladder heights. With \(\xi_a=-i\tau\lambda_a\), its Gaussian is \(\exp[-\pi iK\sum_a\lambda_a^2]\). The last term in (8) is purely imaginary. Since

\[
\operatorname{Re}\frac{\pi i}{\tau^2}
=-\frac{3\sqrt3\pi}{8b^2},
\qquad
\operatorname{Re}\frac{2\pi i}{\tau}=\frac{3\pi}{2b},
\]

the scalar left after separating the signed core satisfies

\[
\boxed{
\operatorname{Re}E_{\rm scalar}
=-\frac{3\sqrt3\pi}{8b^2}A_0
-\frac{3\pi X}{2b}\left(1+\frac{KS}{n}\right).
}
\tag{10}
\]

For \(N>3\) and \(k\ge2\), (9) gives \(A_0\ge N/9\). Consequently

\[
\operatorname{Re}E_{\rm scalar}
\le-\frac{\pi^3}{2\sqrt3\,\beta^2}N,
\qquad
\Delta_{m_i}\operatorname{Re}E_{\rm scalar}
=-\frac{3\pi XK}{2bn}<0.
\tag{11}
\]

The same \(A_0\ge N/9\) bound holds for \(k=0,1\) at \(N\ge6\). Their completed holomorphic periodic cores have \(n>K\) and vanish by the finite quadrature, if its hypotheses hold. This vanishing does not eliminate completion-boundary terms.

Equation (10) is an exact polynomial statement, including the finite-\(\beta\) term. There is no dangerous polynomial scaling at \(m\sim N\), \(m\sim\beta^{-1}\), or larger, while the fixed trace-free cell remains valid. The hyperbolic factors, residue coefficients, and exact modular defect are not included in (10).

## Exact elliptic multiplier

Let \(F\) and \(B\) be the equal-flavor pair kernel and multiplier of [wall-residue.md](wall-residue.md), so

\[
F(p^{-m}z)=B(z)^mF(z),\qquad B(pz)=B(z),\qquad B(1)=-1.
\tag{12}
\]

Set

\[
\widehat p=e^{-2\pi i/\tau},\quad
A=e^{-2\pi i\Delta/\tau},\quad A^3=\widehat p,
\quad W=e^{-2\pi id/\tau}.
\]

The modular theta identity gives the exact formula

\[
B(e^{2\pi id})
=-W\left[\frac{\theta(A/W;\widehat p)}
{\theta(AW;\widehat p)}\right]^3.
\tag{13}
\]

Uniformly over the imaginary phase of \(d/\tau\), and over brackets separated from the endpoints of the indicated cells,

\[
\begin{array}{ll}
L(d)=r\in(0,1/3):
&\log|B|=-\dfrac{3\pi r}{2b}+O(e^{-c/b}),\\[4pt]
L(d)=1/3+r\in(1/3,2/3):
&\log|B|=\dfrac{3\pi}{2b}(2r-1/3)+O(e^{-c/b}).
\end{array}
\tag{14}
\]

For the second line, use \(\theta(z;\widehat p)=-z\theta(z^{-1};\widehat p)\) on the numerator in (13). This is why a common core shift must retain both the external and captured interactions.

Near the self pole, put \(y=a^{-1}e^{2\pi ih}\), \(z=h/\tau\), where \(a=e^{2\pi i\Delta}\). Then

\[
B(y)=-A^{-1}e^{-2\pi iz}
\left[\frac{\theta(A^2e^{2\pi iz};\widehat p)}
{\theta(e^{-2\pi iz};\widehat p)}\right]^3.
\tag{15}
\]

For fixed \(0<c_1<1/4\), the denominator has only its simple zero at \(h=0\) in \(|h|\le c_1|\tau|\). Its product expansion yields

\[
\sup_{|h|\le c_1|\tau|}|h^3B(y)|
\le C_{c_1}|\tau|^3e^{\pi/(2b)}.
\tag{16}
\]

On \(|h|=c_1|\tau|\), therefore, \(|B(y)|\le C'_{c_1}e^{\pi/(2b)}\). There is no extra \(m\log(1/b)\) penalty: the \(|\tau|^3\) in (16) cancels the Cauchy radius to the third power. Captured–captured multipliers on \(|h_i-h_j|\le2c_1|\tau|\) have modulus at most \(e^{O_{c_1}(1)}\); their double vector zeros remain present.

## Reduction of the core center

The moving trace constraint does not require a normal-form error that grows with the ladder height. Let

\[
D=\sum_i m_i=n\ell+q,\qquad 0\le q<n,
\qquad \alpha=q/n.
\tag{17}
\]

Include local capture coordinates \(h_i\), and let

\[
c_i^0=s-2\tau/3+h_i,\qquad
c_0(h)=-\frac{t+\sum_i c_i^0}{n},\qquad
v_a^\alpha=c_0(h)+\alpha\tau+\xi_a,
\quad \sum_a\xi_a=0.
\tag{18}
\]

The actual captures are \(c_i^0-m_i\tau\), and the actual core coordinates are \(v_a^\alpha+\ell\tau\). Define \(f_\alpha(h,\xi)\) to be the full pair product at the bounded parameters \(t,c_i^0,v_a^\alpha\). It need not itself satisfy the original trace constraint; only pair differences enter this auxiliary product. Put

\[
\begin{aligned}
H_i&=B(a^{-1}e^{2\pi ih_i})
\prod_a B(e^{2\pi i(c_i^0-v_a^\alpha)})
\prod_{j\ne i}B(e^{2\pi i(h_i-h_j)}),\\
C&=\prod_a\left[
B(e^{2\pi i(t-v_a^\alpha)})
\prod_iB(e^{2\pi i(c_i^0-v_a^\alpha)})\right].
\end{aligned}
\tag{19}
\]

Repeated use of (12), including \(B(z^{-1})=B(z)^{-1}\), gives the exact identity

\[
\boxed{f_{m_1,\ldots,m_k}(h,\xi)
=f_\alpha(h,\xi)\prod_iH_i(h,\xi)^{m_i}
C(h,\xi)^\ell.}
\tag{20}
\]

Every multiplier in (20) is periodic in the relative core variables. The base family has only the compact phase parameter \(0\le\alpha<1\), even when individual ladder heights are arbitrarily large.

On a core torus, or a uniformly small deformation of it, which retains the bracket margins in (4), equations (14)–(16) imply

\[
\begin{aligned}
\log|H_i|
&\le-\frac{3\pi}{2b}(nr-1/3)+C_{c_1}(n+k+1)
=-\frac{3\pi Ns}{2b}+C_{c_1}N,\\
\log|C|
&\le-\frac{3\pi n}{2b}\bigl((k-2)r+1/3\bigr)
+C_{c_1}n(k+1).
\end{aligned}
\tag{21}
\]

The constants also depend on the fixed cell margin and the allowed deformation. The \(O(b)\) bracket motion on the Cauchy circles accounts for the displayed errors. For \(k\ge2\), \(k\le\kappa N\), and sufficiently small \(b\), depending only on fixed margins and \(\kappa<1/2\), these bounds give

\[
|C|\le1,\qquad |H_i|\le q_N,
\qquad q_N=\exp[-3\pi\rho N/(4b)]<1.
\tag{22}
\]

This is a uniform pointwise contraction of the exact ladder factors. It also explains the negative slope in (10): the common-center multiplier is an additional suppressing factor, rather than an uncontrolled shift of the base defect.

## Conditional signed-core estimate

Suppose that the base family \(f_\alpha\), uniformly for \(\alpha\in[0,1]\) and the capture Cauchy torus, has a valid analytic-core representation obtained by the periodic normal form of [cardy-lower.md](cardy-lower.md). More precisely, suppose its signed integral is a finite quadrature

\[
\mathcal L_{\alpha,h}[P]
=\sum_\nu w_\nu\,G_{\alpha,h}(z_\nu)
P(\Phi_{\alpha,h}^{-1}(z_\nu)),
\tag{23}
\]

where \(G\) includes the exact modular defect, the Vandermonde ratio, and the inverse Jacobian. Suppose every inverse image in (23) stays in the separated domain of (21), and let

\[
\mathcal M_{N,k}
=\sup_{\alpha,h}\sum_\nu|w_\nu G_{\alpha,h}(z_\nu)|.
\tag{24}
\]

No assertion that \(\mathcal M_{N,k}\) is small is built into its definition. Any gauge-coordinate Jacobian and scalar normalization must also be included in \(G\), or restored explicitly when comparing this functional with the index. Applying (23) to the exact periodic insertion \(P=\prod_iH_i^{m_i}C^\ell\) and only then taking magnitudes gives

\[
\left|\mathcal L_{\alpha,h}
\left[\prod_iH_i^{m_i}C^\ell\right]\right|
\le\mathcal M_{N,k}\,q_N^{\sum_i m_i}.
\tag{25}
\]

If the completed core is holomorphic on a neighborhood of the capture Cauchy torus, its product residue consequently obeys

\[
|R_{m_1,\ldots,m_k}|
\le(c_1|\tau|)^k\mathcal M_{N,k}
q_N^{\sum_i m_i}.
\tag{26}
\]

The circle radius and every singular base factor are already included in (24)–(26); no pole-order estimate is omitted. Summing over all nonnegative heights gives the factor \((1-q_N)^{-k}\). Label choices and the remaining outlier integration are additional costs, outside this conditional estimate.

The capacity rule from [wall-residue.md](wall-residue.md) further removes every packet with

\[
\sum_i m_i<k^2/3-k.
\tag{27}
\]

For example, if \(d_k=\max(0,\lceil k^2/3-k\rceil)\), the surviving height sum is at most \(q_N^{d_k/2}(1-\sqrt{q_N})^{-k}\). This is useful for a growing packet, but is not a substitute for bounding \(\mathcal M_{N,k}\).

Thus no ladder height by itself invalidates a successful, uniformly controlled base analytic-core estimate. The normal form is applied to the bounded family \(f_\alpha\), and all large powers remain exact periodic insertions. In particular, one must not apply a perturbative normal form directly to \(m\log H\) and assume its derivatives remain small uniformly in \(m\).

## Why the center convention matters

If the outlier is instead held real relative to the untouched-core mean, the trace-free global coordinates move with the captures. In that different parametrization the scalar polynomial has

\[
\operatorname{Re}E_{\rm rel}
=-\frac{3\sqrt3\pi}{8b^2}
\left[n(k-2)s^2+\frac{2ns}{3}+\frac{N-1}{9}\right]
-\frac{3\pi}{2b}\left[ns+(ns-1/3)S\right].
\tag{28}
\]

Its ladder slope is negative when \(ns>1/3\), as holds for a macroscopic untouched core at fixed \(s>\rho\). When \(n\) is bounded and \(ns<1/3\), that formal slope reverses. This does not contradict (10): holding the relative outlier real describes a different slice of the complex trace-free configuration space. It is also outside the large-untouched-clump regime relevant here.

A more serious error would be to anchor one untouched particle at zero and integrate the remaining common core center using the polynomial from the original far cell. For \(k\ge2\), that formal center saddle has

\[
L(c_*)=s+\frac{1/3-s}{k-1}>s.
\tag{29}
\]

It crosses the external chiral wall \(L(t-c)=1/3\). A Schur complement obtained by completing this center square does not describe a deformation within the prescribed cell. Its apparent loss of suppression cannot be used without all crossed divisors and boundary terms. Equations (8)–(10) avoid this step by fixing the core center through the trace constraint before integrating its relative coordinates.

## Remaining obstruction

The polynomial gap (11), exact decomposition (20), and conditional contraction (25) treat an outlier a fixed positive bracket distance beyond the wall. The next section proves the analytic representation and estimates every scalar in (24) for a fixed finite packet. Identification with the actual compact-core completion, a growing packet, and the limit \(s\downarrow0\) remain unresolved. At the actual wall the separated modular domain shrinks, so the present constants cannot be held fixed. Those contour and wall-limit problems remain necessary for an actual-index lower bound.

## Fixed finite packet

The analytic-core hypothesis can be verified for a fixed finite \(k\), without identifying that analytic core with a compact-contour component. This extends the preceding conditional estimate. Fix

\[
k\ge2,\qquad 0<\rho<1/12,\qquad
s\in[\rho,1/6-\rho],\qquad 0<c_1<1/4.
\tag{30}
\]

For sufficiently large \(N\) and sufficiently small \(\beta\), with thresholds depending on these fixed parameters, the base family \(f_\alpha\) has the representation (23), uniformly for \(\alpha\in[0,1]\) and \(|h_i|=c_1|\tau|\). Its norm obeys

\[
\boxed{
\mathcal M_{N,k}
\le C_{k,\rho,c_1}\,\beta^{-(k+1)}\sqrt N
\exp\left[-\frac{\pi^3N}{2\sqrt3\,\beta^2}
+\frac{C_{k,\rho,c_1}N}{\beta}\right].
}
\tag{31}
\]

Here the original integrand is divided by the exact scalar multiplying \(J_{N,\delta}\) in [clump-contour.md](clump-contour.md), equation (37). External labels are marked. The conditional core has its \(1/n!\) normalization, and the remaining Weyl factorial ratio is included or bounded by one. These conventions make (31) a bound on the same common all-clumped normalization used for the action gap. Label sums remain separate. The power \(k+1\) is a measure-conversion bound; it is not an additional pole-order loss.

### Analytic domain

In the base family (18), the actual bounded shift of the core mean is \(\alpha\tau\), not \(\alpha\tau/n\). This is harmless because \(\alpha\in[0,1]\). With \(k\) fixed, the bracket of the base mean is

\[
L(c_0(h)+\alpha\tau)
=-\frac{T_0+\sum_iL(h_i)}{n}.
\tag{32}
\]

Consequently the capture–core and external–core brackets have fixed margins from their chiral walls, uniformly on the whole polydisk \(|h_i|\le c_1|\tau|\). Choose a fixed relative strip \(|\operatorname{Re}\lambda_a|<a_0\), independent of \(N\) and \(\beta\), where \(\xi_a=-i\tau\lambda_a\) and \(\sum_a\lambda_a=0\). For sufficiently small \(\beta\), its bracket width is \(O(\beta a_0)\), smaller than the margins. Every core-dependent factor is therefore holomorphic on a larger such strip. This holds for all imaginary coordinates, because adding integer multiples of \(\tau\) does not change a chiral divisor's bracket.

The only local packet poles left in the polydisk are the external-only self poles at \(h_i=0\). Capture–capture collisions give double zeros. Thus the core integral, after these explicit external factors are separated, is holomorphic in the packet variables on the full polydisk.

### Base polynomial

Let \(w=(t,c_1^0,\ldots,c_k^0)\), \(v=c_0(h)+\alpha\tau\), and retain the analytic central branch for external–capture pairs. Directly summing the pair polynomials gives the scalar

\[
\begin{aligned}
E_{\alpha,h}
={}&\frac{\pi i}{\tau^2}
\left[n\sum_{e=0}^{k}(w_e-v)^2
+\sum_{e<f}(w_e-w_f)^2-3n(s-v)^2\right]\\
&-\frac{2\pi in}{\tau}(s-v)+\frac{n\pi i}{6}.
\end{aligned}
\tag{33}
\]

The relative core quadratic remains exactly \(K\sum_a\xi_a^2\). Its linear term vanishes because \(\sum_a\xi_a=0\); no new center integral is introduced. At \(\alpha=h=0\), equation (33) is (8) with \(S=2k/3\). Each change in \(w\) or \(v\) from these values is \(O_k(|\tau|)\). The derivative of the square bracket in (33) is \(O_k(N)\), since it contains only \(k+1\) external coordinates. Therefore

\[
\operatorname{Re}E_{\alpha,h}
\le-\frac{\pi^3N}{2\sqrt3\,\beta^2}
+\frac{C_kN}{\beta},
\tag{34}
\]

uniformly in the base parameters. This controls the auxiliary base configuration even though its total trace is \(n\alpha\tau\). Translation invariance of the pair product, rather than a second trace constraint, is used in (33).

### External-only factor

There is no unaccounted \(e^{C_k/\beta^2}\) cost from evaluating the self poles on the Cauchy torus. To see this directly, define the additive elliptic gamma \(G(x)=\Gamma_e(x;\tau,\tau)\) and

\[
R_\Gamma(x)=G(x)e^{-2\pi iQ_\tau(x)},\qquad
C_\tau=12\pi iQ_\tau(\Delta)
-\frac{\pi i}{3\tau}-\frac{\pi i\tau}{3}.
\tag{35}
\]

With \(W=e^{-2\pi id/\tau}\), put

\[
R_v(d)=\prod_{\ell\ge1}
(1-\widehat p^{\ell}W)(1-\widehat p^{\ell}/W).
\]

The exact central analytic factorization is

\[
\begin{aligned}
F(e^{2\pi id})={}&e^{C_\tau+\pi id^2/\tau^2}
\bigl(2\sinh(\pi i d/\tau)\bigr)^2\\
&\times R_\Gamma(\Delta+d)^3
R_\Gamma(\Delta-d)^3R_v(d)^2.
\end{aligned}
\tag{36}
\]

The potentially singular self argument is \(h_i=\tau z_i\). The exact modular product has the local form

\[
R_\Gamma(\tau z)
=-\frac{e^{2\pi iz}\psi(z)}{\theta(e^{2\pi iz};\widehat p)}
\prod_{\ell\ge1}
\frac{\psi(\ell/\tau+z)}{\psi(\ell/\tau-z)}.
\tag{37}
\]

The function \(\psi\) is holomorphic and nonzero near zero: its logarithmic derivative is \(2\pi iz/(e^{2\pi iz}-1)\), with a removable singularity at zero. The product over positive \(\ell\) is \(\exp[O_{c_1}(b^{-1}e^{-3\pi/(2b)})]\). The theta denominator has only its simple zero at zero in \(|z|\le c_1\). Hence

\[
\sup_{|z|\le c_1}|zR_\Gamma(\tau z)|\le C_{c_1},
\qquad
\sup_{|z|=c_1}|R_\Gamma(\tau z)|\le C_{c_1}.
\tag{38}
\]

This is a bound at the wall itself, rather than an away-from-wall expansion applied to a pole. All neighboring ladder poles lie outside these circles.

The external differences are \(\Delta-h_i\) and \(h_i-h_j\), independent of \(s\) and \(\alpha\). In (36), the self-pair hyperbolic factor costs at most \(C_{c_1}e^{\pi/(2b)}\); every other normalized self factor is bounded. Each normalized capture–capture factor is bounded and retains its double zero. Thus, after removing their contributions to the common scalar and to (33), all external-only pairs cost at most

\[
C_{k,c_1}e^{k\pi/(2b)}.
\tag{39}
\]

### Uniform signed core

Strip the exact polynomial and central hyperbolic core factor. On the strip just constructed, the remaining core dependence has the exact form

\[
\exp[A_{\alpha,h}(z)+\lambda\cdot B_{\alpha,h}(z)],
\qquad z_a=e^{2\pi\lambda_a}.
\tag{40}
\]

The external hyperbolic factors may be kept as a separate periodic insertion. Project \(B\) onto the core trace hyperplane. The exact modular Fourier series, with any fixed finite number of derivatives, satisfy

\[
\varepsilon_\beta=C\beta^{-A}e^{-c\rho/\beta},
\quad
\|B\|_\infty\le C(n+k+1)\varepsilon_\beta,
\quad
\|DB\|\le C(n+k+1)\varepsilon_\beta.
\tag{41}
\]

The factors of \(\beta^{-1}\) from the bounded base external coordinates, whose \(\lambda\)-magnitudes are \(O_{k,\rho}(\beta^{-1})\), are included in \(\varepsilon_\beta\). These estimates follow termwise from the same exact modular series used in [cardy-lower.md](cardy-lower.md); all chiral exponentials have a fixed bracket margin. They are uniform in \(\alpha,h,N\). Cartan and transformed Pochhammer remainders are also retained and have logarithm \(O(N\varepsilon_\beta)\).

Since \(K\asymp N\), equations (41) give a uniformly invertible periodic map

\[
\mu=\Phi_{\alpha,h}(\lambda)
=\lambda-\frac{B_{\alpha,h}(e^{2\pi\lambda})}{2\pi iK}.
\tag{42}
\]

It is a small holomorphic perturbation on nested strips. The usual bounded-strip Gaussian contour in the trace hyperplane is absolutely convergent: its Gaussian decay dominates the linear remainder, while the periodic factors are bounded for each rank. The image contour under (42) can be deformed back inside the larger pole-free strip, with the boundary killed by Gaussian decay. Thus the normal form is an equality of convergent analytic-contour integrals. Applying the fixed-center quadrature of [contour-tail.md](contour-tail.md) gives (23), including its inverse Jacobian and Vandermonde ratio.

Here \(n=K-d\), with the fixed hole number \(d=k-2\). At each quadrature node, nonalias power sums have modulus at most \(d\), while the multiples of \(K\) cancel from the internal vector field. The external field has only \(k+1\) sources. Consequently

\[
\|B(\text{node})\|_\infty\le C_k\varepsilon_\beta,
\qquad
\|\Phi^{-1}(\text{node})-\text{node}\|_\infty
\le C_k\varepsilon_\beta/K.
\tag{43}
\]

The inverse nodes therefore remain in the separated domain required in (21). At those nodes the logarithms of the inverse Jacobian and transformed Vandermonde ratio are bounded in magnitude by \(C_kN\varepsilon_\beta\). The periodic internal scalar remainder has the same coarse bound: the nonalias power sums are bounded by the fixed hole number, and the alias coefficients decay exponentially in \(K/\beta\). The completed-square correction is smaller. This is the hole estimate of [contour-tail.md](contour-tail.md), with \(d=k-2\) and \(k+1\) external particles; no continuous total variation is taken.

External vector factors on the inverse nodes cost at most \(\exp[C_kN/\beta]\). The remaining external scalar Fourier terms cost at most \(\exp[C_kN\varepsilon_\beta]\), with their possible \(\beta^{-1}\) powers already included in (41). The total absolute weight of the traceless quadrature is \(\sqrt n\). Combining these facts with (34) and (39) bounds the normalized core by

\[
C_{k,\rho,c_1}\sqrt n
\exp\left[-\frac{\pi^3N}{2\sqrt3\,\beta^2}
+\frac{C_{k,\rho,c_1}N}{\beta}\right]
\tag{44}
\]

before the scalar measure conversion. The exact inverse determinant is bounded here, not discarded.

Finally, in Euclidean trace-hyperplane measures, separating \(k+1\) fixed external coordinates gives

\[
d_{H_N}u=\sqrt{N/n}\,d_{H_n}\xi\,d^{k+1}w.
\tag{45}
\]

Only the \(n-1\) core variables are rescaled by \(-i\tau\). Relative to the all-clumped normalization, the remaining factor is \(\sqrt{N/n}(-i\tau)^{-(k+1)}\), multiplied by the Weyl ratio \(n!/N!\le1\) for a marked packet. Equations (44)–(45) prove (31), with every scalar conversion included.

### Completed packet bound

The representation is holomorphic in the capture variables after their explicit self poles are removed. Therefore Cauchy extraction is legitimate for the analytic completed core. Combining (26), (31), and the exact ladder decomposition gives, in the same normalization,

\[
\sum_{m_1,\ldots,m_k\ge0}|R_{m_1,\ldots,m_k}|
\le C_{k,\rho,c_1}\beta^{-1}\sqrt N
\exp\left[-\frac{\pi^3N}{2\sqrt3\,\beta^2}
+\frac{C_{k,\rho,c_1}N}{\beta}\right]
(1-q_N)^{-k}.
\tag{46}
\]

The capacity restriction (27) can only improve this estimate. The outlier ranges over a fixed compact interval, so its integration adds only a bounded length; fixed-packet label choices add at most a fixed power of \(N\), which does not change the exponential suppression. Thus the entire ladder of each fixed finite packet is suppressed for this analytic completed core, including arbitrarily large heights.

This closes the unspecified-norm issue in (24) for the fixed finite packet (30). It does not identify these completed packets with every term of an actual compact-contour deformation, control a packet size growing with \(N\), or give uniform estimates as \(s\downarrow0\). Those are separate remaining problems.
