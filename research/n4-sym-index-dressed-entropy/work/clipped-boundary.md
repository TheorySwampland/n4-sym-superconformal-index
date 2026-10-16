# Clipped boundary estimate

Date: 2026-10-17. This note proves the direct dense stopping estimate and the actual compact high-FI estimate needed by [clipped-global.md](clipped-global.md). Physical light masses may lie beyond the auxiliary cutoff. On vertical tails, a finite-height gamma bound uses the logarithmic flavor-distance budget of [wall-chamber.md, equation (34)](wall-chamber.md), and exact integer shifts then use its strict holonomy margin. The proof keeps the full original physical source and applies to adaptive completion histories. The sparse completed semilinear estimate is supplied separately by wall-chamber.md; [cardy-global.md](cardy-global.md) combines both estimates with the weighted action and exact cover.

## Setting

Keep the original physical external data and core center fixed. Let

$$
n=N-h,\qquad M=N-3h_{\rm far},\qquad
K=M-\frac f2,\qquad f=3w,\qquad
h\le\kappa_0N,\qquad f\le3h.
\tag{1}
$$

Thus \(n,M,K\asymp N\) for sufficiently small \(\kappa_0\). The \(f\) flavors have chirality \(\varepsilon_e\in\{+1,-1\}\) and physical masses

$$
\mu_e=-a_e+i\left(\frac23+\frac{a_e}{\sqrt3}\right),
\qquad |a_e|\le C_0A_0,\qquad
Q_a:=\sum_{e=1}^f(1+a_e^2).
\tag{2}
$$

When \(f=0\), put \(Q_a=0\). Constants below are independent of individual flavor distances and coincidences, \(N\), \(A_0\), and the masses. They may depend on the fixed geometric ratios and \(C_0\).

Write \(\theta=\pi/6\), \(\sigma=e^{-i\theta}\), and \(L=\sigma^{-1}\ell\), with real \(\ell\). The actual compact segment is

$$
\mathcal S=\{r-ir/\sqrt3:-B_-\le r\le B_+\},
\qquad
A_0\le A_1\le\min(B_-,B_+),\qquad
B_{\max}\le C_DA_0.
\tag{3}
$$

Assume \(A_1-A_0\ge1\) and \(A_0\ge1\). The physical chart of clipped-global.md has fixed ratios of this form, with \(A_0\asymp D/\beta\), \(A_1=2A_0\), and \(B_{\max}\le16A_0\).

For \(A\in[A_0,A_1]\), attach the tails

$$
X_\delta(v)=\delta[A-i(A/\sqrt3+v)],
\qquad v\ge0,\qquad \delta=\pm1.
\tag{4}
$$

Let \(\Gamma_A\) be the central segment between their endpoints with these two tails, and let \(E_A=\Gamma_A-\mathcal S\). The exterior chain consists of the tails and the negatively oriented physical bridges. Every exterior coordinate has absolute real part at least \(A_0\).

Use the same fixed trace-equivalent extension of the original density at every recursion step:

$$
\begin{aligned}
\mathcal F_L(x)
&=D_n(x)^2\,\mathcal P_N(x)
\prod_{i=1}^n w_L(x_i),\\
w_L(x)
&=e^{-\pi iKx^2-\pi iLx}
\prod_{e=1}^f\Gamma_h(\varepsilon_ex+\mu_e;i,i),\\
\mathcal P_N(x)
&=\mathcal V_{\rm phys}(x)
\exp\!\left[A_N(z)+\sum_i x_iB_i(z)\right],
\qquad z_i=e^{2\pi x_i}.
\end{aligned}
\tag{5}
$$

Here \(D_n^2=\prod_{i<j}(2\sinh\pi(x_i-x_j))^2\). The exact physical cross vector is retained in \(\mathcal V_{\rm phys}\). The functions \(A_N,B_i\) are the exact heavy modular source with its constant term retained. Releasing a coordinate means evaluating this same density at that coordinate; it does not introduce a new physical light flavor or a new scalar extraction. In particular, no trace condition is imposed on a remaining untraced minor.

The direct source norm is the weighted Fourier norm on the enlarged physical bracket strip from clipped-global.md, equation (4). On the present contours it gives

$$
\begin{aligned}
\log\left|\exp\!\left[A_N+\sum_i x_iB_i\right]\right|
&\le CN^2\epsilon_{\rm eff}
+CN\epsilon\sum_{\text{tail }i}v_i,\\
\sup_{\substack{x_i=\sigma(u_i+it_i)\\
u_i\in[-R_-,R_+],\ |t_i|\le\eta_0}}
\log\left|\exp\!\left[A_N+\sum_i x_iB_i\right]\right|
&\le CN^2\epsilon_{\rm eff},
\qquad R_\pm=B_\pm/\cos\theta.
\end{aligned}
\tag{6}
$$

Here \(\epsilon_{\rm eff}\le C\beta^{-P}e^{-cD/\beta}\) includes the bounded real coordinates and physical external coordinates of size \(O(\beta^{-1})\). To see the rank and tail dependence directly, each pair kernel has weighted norm \(O(\epsilon)\), each coordinate has at most \(N+h\) partners, and the original source is at most linear in each unbounded imaginary coordinate. Thus \(\|B_i\|_\infty\le CN\epsilon\), while the bounded periodic exponent costs \(CN^2\epsilon_{\rm eff}\). Integer imaginary shifts leave the Fourier moduli unchanged. This is the original electric source estimate; it uses neither a sparse moment estimate nor a complementary-root transport.

For low FI, put \(\Lambda=qNA_0\). Choose \(q\), and then \(\kappa_0\) relative to \(C_0\), so that wall-chamber.md, equation (6), holds for \(|\ell|\le\Lambda\). Its cutoff selector supplies

$$
\begin{gathered}
\sup_{|z|=e^{-2\pi A}}|\mathscr H(z)|
\le e^{-c_hNA_0},\qquad
\inf_{|z|=e^{2\pi A}}|\mathscr H(z)|
\ge e^{c_hNA_0},\\
\mathcal E(A):=\sum_{e=1}^f
\bigl[\lambda(A-a_e)+\lambda(A+a_e)\bigr]\le C_Ef,
\qquad
\lambda(t)=-\log(1-e^{-2\pi|t|}).
\end{gathered}
\tag{7}
$$

The exact recurrence is \(w_L(x+i)=\mathscr H(e^{2\pi x})w_L(x)\). All selected cutoffs avoid the real parts of flavor poles. They may depend measurably on the current released configuration and on \(\ell\). No lower bound on an individual flavor distance is assumed.

## Finite-height gamma bound

For real \(u\ne0\) and \(-1/3\le t\le5/3\),

$$
\boxed{\quad
\log\left|\Gamma_h\!\left(u+i(t-u/\sqrt3);i,i\right)\right|
\le C(1+u^2)+\lambda(u).
\quad}
\tag{8}
$$

For \(|u|\le1/4\), this finite parallelogram stays above the next pole at \(-i\) and below the first zero at \(2i\). Its only possible pole is the simple pole at zero. Thus \(z\Gamma_h(z)\) is bounded there, and the logarithmic loss is at most \(C-\log|u|\le C+\lambda(u)\). For \(|u|\ge1/4\), the exact logarithmic derivative

$$
\frac{d}{dz}\log\Gamma_h(z;i,i)
=-\pi(1+iz)\coth(\pi z)
\tag{9}
$$

has size \(C(1+|u|)\) on the fixed-\(t\) slanted ray, since \(|\coth(\pi z)|\le\coth(\pi/4)\). Integrate from real part \(1/4\) or \(-1/4\), where the initial values are uniformly bounded on a compact set. This proves (8) with universal constants.

On a tail base \(X_\delta(s)\), \(0\le s<1\), the \(e\)-th argument has the form in (8), with

$$
u=\varepsilon_e\delta A-a_e,\qquad
t=\frac23-\varepsilon_e\delta s.
\tag{10}
$$

Therefore (7) controls the sum of every near-pole logarithm on that base. The exact Gaussian and FI bounds give

$$
\begin{aligned}
\log|w_L(X_\delta(s))|
\le{}&
-\left(\frac{2\pi K}{\sqrt3}-Cf\right)A^2
-\left(2\pi KA-\pi|\ell|\cos\theta\right)s\\
&+CQ_a+\mathcal E(A).
\end{aligned}
\tag{11}
$$

Take \(f/N\) and \(q\) sufficiently small. The first coefficient is then at least \(cN\), and the second is at least \(cNA_0\). For arbitrary \(v=k+s\), \(k\in\mathbb Z_{\ge0}\), exact integer shifts give

$$
w_L(X_\delta(k+s))
=w_L(X_\delta(s))
\mathscr H(e^{2\pi X_\delta(s)})^{-\delta k}.
\tag{12}
$$

Use (7) on the last factor. The base decay in \(s\) and the shift decay in \(k\) combine without a floor-function loss:

$$
\boxed{\quad
\log|w_L(X_\delta(v))|
\le-cNA^2-cNA_0v+CQ_a.
\quad}
\tag{13}
$$

This is the required estimate even when \(A\) is arbitrarily close to a flavor-pole real part. The finite-height loss is paid once by \(\mathcal E(A)\); it is not paid at every unit of tail height.

On the physical tilted line, the gamma argument is
\((\varepsilon_er-a_e)+i[2/3-(\varepsilon_er-a_e)/\sqrt3]\). This line stays a fixed normal distance from every pole. The same derivative argument, now with no \(\lambda\) loss, gives

$$
\log|w_L(r-ir/\sqrt3)|
\le-cNr^2+CQ_a.
\tag{14}
$$

The FI modulus on this line is exactly one. Both (13) and (14) therefore apply uniformly to every physical bridge and every still-compact coordinate.

## Full density bound

If the extraction scalar is included, write \(\mathcal L_n=e^{E_{\rm light}}\). Equation (16) of mixed-action.md gives

$$
\log|\mathcal L_n|
=\pi n\sum_e\left(\frac{a_e^2}{\sqrt3}-\frac{a_e}{3}\right)
\le CNQ_a.
\tag{15}
$$

All results below hold with \(\mathcal L_n=1\) as well. The external polynomial and external–external pair factor remain outside. The light extraction is multiplied at most once.

For the exact physical cross vector, with fixed external coordinates \(|\Xi_e|\le C/\beta\),

$$
\begin{aligned}
\log|\mathcal V_{\rm phys}(x)|
&\le CNh(1+\beta^{-1})
+Ch\sum_i|\operatorname{Re}x_i|,\\
\log|D_n(x)^2|
&\le CN^2+CN\sum_i|\operatorname{Re}x_i|.
\end{aligned}
\tag{16}
$$

These bounds use \(|2\sinh\pi z|\le2e^{\pi|\operatorname{Re}z|}\), so neither factor creates a tail-height cost or an inverse-distance singularity.

Define

$$
g(x)=
\begin{cases}
r^2,&x=r-ir/\sqrt3\text{ on }\mathcal S\text{ or a bridge},\\
A^2+A_0v,&x=X_\delta(v)\text{ on a selected tail}.
\end{cases}
\tag{17}
$$

Then \(|\operatorname{Re}x|\le\sqrt{g(x)}\) and
\(|x|\le C(\sqrt{g(x)}+g(x)/A_0)\). Apply \(CN\sqrt g\le cNg/4+C'N\) to the linear real-part costs. The normal source cost in (6) is absorbed by \(cNA_0v\) for sufficiently small \(\epsilon\), independently of the number of already released coordinates. Equations (6) and (13)–(17) prove

$$
\boxed{\quad
|\mathcal L_n\mathcal F_L(x)|
\le
\exp\left[
CNQ_a+CN^2(1+\epsilon_{\rm eff})
+\frac{CNh}{\beta}
-cN\sum_{i=1}^ng(x_i)
\right].
\quad}
\tag{18}
$$

This is a bound on the original full \(n\)-coordinate density. In particular, its mass allowance is proportional to the fixed physical flavor count, not to the current magnetic or released rank.

## Dense adaptive stopping

Apply the adaptive identity of clipped-global.md, equation (21), and stop on first reaching \(j\ge k=\lceil\kappa_1N\rceil\) released coordinates. A terminal history has released batches \(r_1,\ldots,r_s\), total \(j\), coefficient \(\prod_\nu1/r_\nu!\), and remaining compact normalization \(1/(n-j)!\). At every node, the remaining segment is the same \(\mathcal S\). Its actual stopped density is precisely (5), with the earlier released coordinates fixed.

At a fixed current configuration, half of the damping in (18) has integrals bounded by

$$
\begin{aligned}
\int_{\mathcal S}e^{-cNg/2}|dx|&\le\frac C{\sqrt N},\\
\int_{\text{one bridge}}e^{-cNg/2}|dx|
&\le\frac C{NA_0}e^{-c'NA_0^2},\\
\int_{\text{one tail}}e^{-cNg/2}|dx|
&\le\frac C{NA_0}e^{-c'NA_0^2}.
\end{aligned}
\tag{19}
$$

The constants are uniform in the selected \(A\). Consequently these are bounds on the conditional integration kernels even when a later \(A\) depends on earlier variables. No derivative of the selector or moving-endpoint Jacobian occurs: the integrals are iterated at fixed current parameters. The bounds also justify Tonelli domination of their absolute values.

The exact history coefficients satisfy

$$
\sum_{\substack{s\ge1,\ r_\nu\ge1\\\sum r_\nu=j}}
\frac1{r_1!\cdots r_s!}
=[z^j]\frac1{2-e^z}\le C_{\rm hist}^j.
\tag{20}
$$

Summing the two tails and two bridges at every release adds only another constant to this base. The second half of the damping retains the loss \(-cNjA_0^2\). Thus the contribution \(\mathfrak D_j\) of every stopped history with total \(j\), after integrating the whole finite FI window and including the trace factor, obeys

$$
\boxed{\quad
|\mathfrak D_j|
\le
\exp\left[
CNQ_a+CN^2(1+\epsilon_{\rm eff})
+\frac{CNh}{\beta}
-cNjA_0^2
\right],
\qquad k\le j\le n.
\quad}
\tag{21}
$$

The finite FI length, Weyl coefficients, history factors, and Gaussian measures are included. Their logarithms are absorbed by the displayed \(CN^2\) and a fixed fraction of the endpoint loss. This is uniform for fixed sufficiently small \(\beta\) and all sufficiently large \(N\); no physical dense-annulus variance lemma is used.

In the physical scaling \(A_0\ge c_AD/\beta\), the cross-vector term in (21) is absorbed by another fraction of its negative term provided

$$
\frac{C\kappa_0\beta}{\kappa_1D^2}\le c.
\tag{22}
$$

Hence, choosing \(\beta\) sufficiently small after \(D,\kappa_0,\kappa_1\), the requested form is

$$
|\mathfrak D_j|
\le
\exp\left[CNf(1+a_*^2)+CN^2-cNjA_0^2\right],
\qquad a_*=\max_e|a_e|.
\tag{23}
$$

If an absolute negative dense bound is desired, also choose
\(f/N\le c\kappa_1/(1+C_0^2)\), and then take \(A_0\) sufficiently large. The mass allowance and \(CN^2\) are then absorbed, giving
\(\sum_{j\ge k}|\mathfrak D_j|\le e^{-c_{\kappa_1}N^2A_0^2}\). Keeping \(CNQ_a\) in (21) is stronger for subsequent weighted scalar bookkeeping.

## High-FI compact estimate

This part uses only the original actual segment, with no auxiliary completion or cutoff selector. Choose a fixed \(\eta_0\le\cos\theta/6\). On the finite rectangle \(x=\sigma(u+it)\), \(|t|\le\eta_0\), the normal coordinate of a physical gamma argument is

$$
\operatorname{Im}(\varepsilon_ex+\mu_e)
+\frac{\operatorname{Re}(\varepsilon_ex+\mu_e)}{\sqrt3}
=\frac23+\frac{\varepsilon_et}{\cos\theta}
\in[1/2,5/6].
\tag{24}
$$

This formula is independent of \(a_e\). The rectangle is therefore pole-free for every real physical mass, including every mass beyond the cutoff. Integrating (9) on this fixed-width strip gives

$$
\log|\Gamma_h(\varepsilon_e\sigma(u+it)+\mu_e)|
\le C(1+u^2+a_e^2).
\tag{25}
$$

The Gaussian on the rectangle has bound \(-cNu^2+CN\). Small \(f/N\) absorbs the \(Cf\sum u_i^2\) term from (25). The Vandermonde and full physical source are treated by (6) and (16). In particular, the source is bounded on the whole rectangle product before applying the finite expansion.

Shift each \(u\)-interval by \(-i\eta_0\operatorname{sgn}\ell\), retaining both endpoint curtains. The exact one-variable chain identity is

$$
[-R_-,R_+]
=[-R_--i\eta_0s,R_+-i\eta_0s]
+[R_+-i\eta_0s,R_+]
+[-R_-,-R_--i\eta_0s],
\qquad s=\operatorname{sgn}\ell.
\tag{26}
$$

A prescribed term with \(j\) curtains has curtain coordinates
\(u_i=\delta_iR_{\delta_i}-isv_i\), \(0\le v_i\le\eta_0\). Its FI modulus is exactly
\(\exp[-\pi|\ell|(\eta_0(n-j)+\sum_i v_i)]\). After the finite coordinate integrations, (15), (16), and (25) give

$$
\begin{aligned}
|\mathcal L_n T_j(\ell)|
\le{}&
\exp\left[
CNQ_a+CN^2(1+\epsilon_{\rm eff})
+\frac{CNh}{\beta}
-cN\sum_{\text{curtain }i}R_{\delta_i}^2
\right]\\
&\times e^{-\pi\eta_0(n-j)|\ell|}
\min\{\eta_0,(\pi|\ell|)^{-1}\}^{j}.
\end{aligned}
\tag{27}
$$

The original \(1/n!\) normalization is retained. There are exactly \(\binom nj2^j\) prescribed terms with \(j\) curtains.

For \(j\le n/2\), integrate the shifted-interval factor over \(|\ell|\ge\Lambda=qNA_0\), obtaining \(Cn^{-1}e^{-cn\Lambda}\). For \(j>n/2\) and sufficiently large \(n\), discard that factor and use

$$
\int_{|\ell|\ge\Lambda}(\pi|\ell|)^{-j}\,d\ell
=\frac{2\pi^{-j}\Lambda^{1-j}}{j-1},
\qquad j\ge2.
\tag{28}
$$

This includes the all-curtain term \(j=n\). In the second range, the endpoint loss is at least \(cN^2A_0^2\). Sum all \(3^n\) terms and include the trace factor. For
\(Z_{\mathcal S}^{L}=n!^{-1}\int_{\mathcal S^n}\mathcal F_L\,d^nx\),

$$
\boxed{
\begin{aligned}
\frac{\sqrt n}{2}
\int_{|\ell|\ge\Lambda}
|\mathcal L_nZ_{\mathcal S}^{\sigma^{-1}\ell}|\,d\ell
\le{}&
\exp\left[
CNQ_a+CN^2(1+\epsilon_{\rm eff})
+\frac{CNh}{\beta}
\right]\\
&\times
\left(e^{-cN^2A_0}+e^{-cN^2A_0^2}\right).
\end{aligned}}
\tag{29}
$$

Thus the actual compact Fourier transform is absolutely integrable at high FI. This proof keeps all endpoint curtains and uses no replacement by a completed Gaussian integral.

If \(A_0\asymp D/\beta\), removal of the separate physical vector baseline in (29) requires \(\kappa_0\le cD\). The hierarchy \(\kappa_0\ll D^2\) already used in clipped-global.md is sufficient. With small \(\epsilon_{\rm eff}\) and large \(A_0\), the resulting bound is

$$
\frac{\sqrt n}{2}
\int_{|\ell|\ge\Lambda}
|\mathcal L_nZ_{\mathcal S}^{\sigma^{-1}\ell}|\,d\ell
\le
\exp\left[CNf(1+a_*^2)+CN^2-cN^2A_0\right].
\tag{30}
$$

The explicit \(CNQ_a\) baseline may instead be retained and combined with the weighted external action. It is not necessary, and generally not valid at arbitrarily small \(\beta\) with a fixed flavor fraction, to absorb that mass-square allowance into the linear high-FI decay.

## Scope

Equations (21)–(23) establish the direct dense stopped-chain input for the adaptive identity, including complex released tails, all finite physical bridges, the full original source, and the exact history weights. Equations (29)–(30) establish the complementary high-FI input for the fixed actual compact cube. The constants in the gamma bounds do not deteriorate when a flavor approaches a selected vertical tail; the only near-pole loss is the explicitly controlled \(\mathcal E(A)\).

These proofs do not estimate a sparse completed signed minor with its semilinear insertion. That separate input is still needed before the conditional compact and global conclusions of clipped-global.md can be asserted. No analytic continuation of a full hyperbolic completion is substituted for the actual compact contour.
