# Certified low-trace sector on the complete physical cycle

Date: 2026-10-27. Batch 63, baseline 8597c34. The exploration entry was read in full. At the exact displayed-decimal phase specified below, a global first-harmonic deformation gives a certified complete-source energy upper bound of \(3/10\) for every probability measure with first moment of modulus at most \(2/5\). The proof covers all such measures, including empirical measures. It has no density, finite-support, or neighborhood restriction.

The [outward certificate](one-nome-low-trace-certificate-63.json) covers the entire radius interval with 167 accepted intervals. Every interval upper bound is below \(0.29849<3/10\), and every finite quadratic form has a Gershgorin lower bound above \(0.75668\). The corresponding portion of the globally deformed physical integral has upper quadratic-rank rate at most \(3/10<0.306827\). The exterior sector is not bounded here.

## Exact physical phase and global deformation

Fix the displayed decimals as exact numbers:

\[
\alpha=0.3209109977740863,\qquad
\beta_1=\beta_2=\beta_3=-1.6732632256093569.
\]
\[
p=e^{-1/17+i\alpha},\qquad x_j=e^{-1+i\beta_j},\qquad
q=e^{-50/17+i(\beta_1+\beta_2+\beta_3-\alpha)}.
\tag{1}
\]

These are exact decimal inputs to the certificate, not an enclosure of an exact chemical-potential root. All four physical phase variables remain in the complete source; (1) selects one physical point.

Write

\[
f_m=1-\frac{\prod_j(1-x_j^m)}{(1-p^m)(1-q^m)},\qquad
\mathcal C=\exp\sum_{m\ge1}\frac{f_m}{m},
\]
\[
K(z)=-e^{-iz}\theta(e^{iz};p)\theta(e^{iz};q)
\prod_{j=1}^3\Gamma_e(x_je^{iz};p,q)\Gamma_e(x_je^{-iz};p,q).
\tag{2}
\]

The exact physical integral is
\[
\mathcal I_N=\frac{\mathcal C^{N-1}}{N!}
\int\prod_{j<k}K(\theta_j-\theta_k)
\prod_j\frac{d\theta_j}{2\pi}.
\]
Set \(a=2/5\), \(u_1=N^{-1}\sum_j e^{i\theta_j}\), and deform the entire cycle by

\[
h_j=a\,\operatorname{Im}(e^{i\theta_j}\overline{u_1})
=\frac aN\sum_k\sin(\theta_j-\theta_k),\qquad
\zeta_j(s)=\theta_j+is h_j,\quad0\le s\le1.
\tag{3}
\]

This formula is smooth even at \(u_1=0\). Antisymmetry gives \(\sum_jh_j=0\), and common real translation leaves \(h\) unchanged. Thus the SU constraint and center direction are preserved. Every pair has imaginary difference at most \(2a=4/5<1\), so the full homotopy stays in the matter-pole-free tube. Vector zeros may occur and remain zeros of the complete integrand.

The real part of the map is the identity. It is an embedded real graph, and holomorphic Stokes proves equality of the full original integral and its pullback under (3). The real symmetric derivative satisfies
\[
v^{\mathsf T}Dh\,v
=\frac aN\sum_{j<k}\cos(\theta_j-\theta_k)(v_j-v_k)^2,
\qquad \|Dh\|_2\le a,\qquad Dh\,\mathbf1=0.
\]
Consequently

\[
|\det(I+iDh)|\le(1+a^2)^{(N-1)/2}.
\tag{4}
\]

For the energy estimate, rotate the original first moment to be real:
\[
\mu_1=\int e^{it}d\mu(t)=r,\qquad0\le r\le R:=\frac25.
\]
The pair curve is then
\[
\gamma_r(t)=t+ib\sin t,\qquad b=ar\le\frac4{25}.
\]
The moment constraints are exactly mass one, cosine mean \(r\), and sine mean zero. They refer to the original real parameters of the globally deformed cycle.

## Hybrid identity retaining the vector factor

Remove only the slow \(p\)-vector source from the Fourier source:

\[
g_m=f_m+\frac{p^m}{1-p^m}
=-\frac{q^m}{1-q^m}
+\frac{\sum_jx_j^m-\sum_{j<k}(x_jx_k)^m}
{(1-p^m)(1-q^m)},\qquad |g_m|\le130e^{-m}.
\tag{5}
\]

The fast-source representation is valid throughout the matter tube. Let \(\ell=1/17\), and let \(G_p\) be the zero-mean torus Green function with periods \(2\pi\) and \(\alpha+i\ell\), normalized by
\(-\Delta G_p=2\pi(\delta_0-1/(2\pi\ell))\).
Define the full Haar energy by
\[
E_{\mathrm H}(\gamma,\mu)=\frac12\iint
\log\left|(1-e^{i(\gamma(t)-\gamma(s))})
(1-e^{-i(\gamma(t)-\gamma(s))})\right|d\mu(t)d\mu(s).
\]
For \(A_m=\int e^{im\gamma_r}d\mu\) and \(B_m=\int e^{-im\gamma_r}d\mu\), the exact complete energy is

\[
\mathscr E_r(\mu)=
\frac12E_{\mathrm H}(\gamma_r,\mu)
-\frac12\iint G_p(\gamma_r(t)-\gamma_r(s))d\mu(t)d\mu(s)
+\frac{\operatorname{Var}_\mu(b\sin t)}{2\ell}
+\frac{\ell}{24}
+\operatorname{Re}\sum_{m\ge1}\frac{g_m}{m}A_mB_m.
\tag{6}
\]

This follows from the multiplicative theta identity
\[
\log|\theta(e^{iz};p)|+\frac{\operatorname{Im}z}{2}
=-G_p(z)+\frac{(\operatorname{Im}z)^2}{2\ell}+\frac{\ell}{12}.
\]
The [Green-kernel derivation](one-nome-fixed-trace-green-dual-59.md) fixes this normalization. The \(p\)-vector factor is retained through \(G_p\); it is not expanded beyond the convergence annulus of its logarithmic Fourier series.

## Haar and heat upper bound

For a pair of real parameters, write \(d=t-s\) and \(m=(t+s)/2\). The change of the Haar pair logarithm is
\[
\log\left(1+\frac{\sinh^2(b\cos m\sin(d/2))}{\sin^2(d/2)}\right)
\le2\log\cosh(b\cos m)\le b^2\cos^2m.
\]
The first inequality uses monotonicity of \(\sinh x/x\), and the second uses \(\log\cosh x\le x^2/2\). Since the first moment is real,

\[
\frac12E_{\mathrm H}(\gamma_r,\mu)
\le\frac12E_{\mathrm H}(t,\mu)+\frac{b^2(1+r^2)}8.
\tag{7}
\]

The same pair inequality applies before summing at finite rank. Dropping its favorable diagonal contribution gives the quadratic-rank term displayed in (7).

Choose
\[
\sigma=\frac{9999}{10000},\qquad u=\frac1{10000}.
\]
The elementary inequality
\(|1-e^{id}|^2\le\sigma^{-1}|1-\sigma e^{id}|^2\)
gives the Abel upper bound

\[
\frac12E_{\mathrm H}(t,\mu)
\le-\frac12\sum_{k\ge1}\frac{\sigma^k}{k}|\mu_k|^2
-\frac14\log\sigma.
\tag{8}
\]

For the \(p\)-Green function, let
\[
\lambda_{mn}=m^2+\frac{(2\pi n-m\alpha)^2}{\ell^2},\qquad
G_{p,u}(z)=\sum_{(m,n)\ne(0,0)}
\frac{e^{-u\lambda_{mn}}}{\ell\lambda_{mn}}
e^{i[m\operatorname{Re}z+(2\pi n-m\alpha)\operatorname{Im}z/\ell]}.
\]
Positivity of the torus heat kernel proves
\(G_p-G_{p,u}\ge-u/\ell\), including at vector zeros. Retain only the cosine squares with \(n=0\), \(m=1,\ldots,12\):

\[
\nu_m=-17\alpha m,\qquad
\lambda_m=m^2+\nu_m^2,\qquad
w_m=\frac{17e^{-u\lambda_m}}{\lambda_m},
\]
\[
\Psi_m(t;r)=\cos(mt+\nu_m b\sin t).
\tag{9}
\]

The retained negative energy is
\(-\sum_{m=1}^{12}w_m(\int\Psi_m\,d\mu)^2\).
Every omitted Green square is nonpositive and may be dropped with no additional quadratic-rank tail cost. The heat replacement costs \(u/(2\ell)\).

Finally,
\[
\frac{\operatorname{Var}_\mu(b\sin t)}{2\ell}
=\frac{b^2}{4\ell}(1-\operatorname{Re}\mu_2),
\]
because the sine mean is zero.

## Exact Fourier fit of the fast source

Take \(M=16\) fast-source modes and Fourier cutoff \(K=24\). For \(x=mb\),

\[
e^{im\gamma_r(t)}
=\sum_{k\in\mathbb Z}c_{mk}(b)e^{ikt},\qquad
c_{mk}(b)=i^{\,k-m}I_{|k-m|}(mb),
\]
\[
e^{-im\gamma_r(t)}=e^{im\gamma_r(-t)}.
\tag{10}
\]

Thus the minus coefficients are obtained by replacing \(k\) by \(-k\). The constant and first-moment contribution to either mean is
\[
c_{m0}+r(c_{m1}+c_{m,-1}).
\]
For \(k\ge2\), the coefficients against \(\operatorname{Re}\mu_k\) and \(\operatorname{Im}\mu_k\) are respectively
\[
c_{mk}+c_{m,-k},\qquad i(c_{mk}-c_{m,-k}).
\]
Whiten these moments with
\[
s_k=\sqrt{\frac{\sigma^k}{2k}},\qquad
F_{k,c}(t)=s_k\cos kt,\qquad F_{k,s}(t)=s_k\sin kt.
\]
The finite means are then \(c+Bz\), where \(z=\int F\,d\mu\in\mathbb R^{46}\) and the rows of \(c,B\) are the real and imaginary parts of the plus and minus features. The coefficients above define them explicitly.

The fit is accompanied by a uniform error, not a sampled residual. For \(x\ge0\) and \(x<2(L+1)\), put

\[
\mathcal T_L(x)=
\frac{(x/2)^L}{L!}
\frac{\exp[x^2/(4(L+1))]}{1-x/(2(L+1))}.
\]
\[
\delta_m\le
\mathcal T_{K+1-m}(mb)+\mathcal T_{K+1+m}(mb).
\tag{11}
\]

Indeed, \(I_n(x)\le(x/2)^n\exp[x^2/(4(n+1))]/n!\), and the remaining factorial tail is geometric with the displayed ratio. The resulting energy fit error and complete fast-source tail are

\[
E_{\mathrm{fit}}=
\sum_{m=1}^{M}\frac{|g_m|}{m}
\left(2e^{mb}\delta_m+\delta_m^2\right),
\qquad
E_{\mathrm{tail}}=
\frac{130z^{M+1}}{(M+1)(1-z)},\quad z=e^{-1+2b}<1.
\tag{12}
\]

The source is complete after adding these errors.

Define the real symmetric matrix \(H\) by
\[
v^{\mathsf T}Hv=
\operatorname{Re}\sum_{m=1}^{M}\frac{g_m}{m}A_mB_m
\]
when \(v\) contains \((\operatorname{Re}A_m,\operatorname{Im}A_m,
\operatorname{Re}B_m,\operatorname{Im}B_m)\) for each mode. Set

\[
A=I-B^{\mathsf T}HB,\qquad l=B^{\mathsf T}Hc,\qquad c_0=c^{\mathsf T}Hc.
\tag{13}
\]

The interval certificate proves \(A\succ0\) on every radius interval. This preserves the actual relation between the plus and minus chiral features, including all imaginary source coefficients. Replacing \(H\) by its norm would lose that information.

## Explicit finite dual family

The [family data](one-nome-hybrid-sector-family-63.json) provide 23 fixed decimal numbers \(d_k\), \(k=2,\ldots,24\). The final certificate interprets each displayed decimal exactly and uses

\[
v_0(r)=1,\qquad v_1(r)=r,\qquad
v_k(r)=d_k(r/R)^k\quad(2\le k\le24),
\]
\[
(z_0)_{k,c}=s_kv_k(r),\qquad (z_0)_{k,s}=0.
\tag{14}
\]

For each retained Green mode choose the explicit scalar
\[
\widehat v_m(r)=\sum_{k=-K}^{K}v_{|k|}(r)J_{k-m}(\nu_m b).
\]
These are algebraic trial vectors in a completion-of-squares bound. The proof does not require the truncated sequence \(v_k(r)\) to be the moments of a probability measure.

If \(A\succeq0\), then
\[
-z^{\mathsf T}Az+2l^{\mathsf T}z
\le z_0^{\mathsf T}Az_0+2(l-Az_0)^{\mathsf T}z,
\]
and
\[
-w_m v^2\le w_m\widehat v_m^2-2w_m\widehat v_m v.
\]
Consequently define the even potential

\[
P_r(t)=
\frac{b^2}{4\ell}(1-\cos2t)
+2(l-Az_0)^{\mathsf T}F(t)
-2\sum_{m=1}^{12}w_m\widehat v_m
\cos(mt+\nu_m b\sin t).
\tag{15}
\]

It is even exactly, since \(\gamma_r(-t)=-\gamma_r(t)\), the plus and minus fits are reflected copies, and the trial sine moments vanish. Expand it as
\(P_r(t)=\sum_{k\ge0}p_k(r)\cos kt\).
The complete first-moment constraint gives

\[
\int P_r\,d\mu
\le p_0+r p_1+\sum_{k=2}^{96}|p_k|+E_P.
\tag{16}
\]

Only the retained Green features contribute beyond Fourier mode 24. Their Fourier coefficients are the ordinary Bessel combinations
\(J_{k-m}(\nu_m b)+J_{-k-m}(\nu_m b)\), with constant term \(J_{-m}(\nu_m b)\). Since \(|J_n(x)|\le I_n(|x|)\), an explicit tail is
\[
E_P=
2\sum_{m=1}^{12}w_m|\widehat v_m|
\left[\mathcal T_{97-m}(|\nu_m b|)
+\mathcal T_{97+m}(|\nu_m b|)\right].
\]
Thus neither a sampled maximum nor a numerical optimizer is used as an upper certificate.

Combining (6)--(16), every probability measure with first moment \(r\) obeys

\[
\mathscr E_r(\mu)\le U(r),
\]
\[
\begin{aligned}
U(r)={}&
\frac{\ell}{24}+\frac{b^2(1+r^2)}8-\frac14\log\sigma
+\frac{u}{2\ell}-\frac{\sigma r^2}{2}
+c_0+E_{\mathrm{tail}}+E_{\mathrm{fit}}\\
&+z_0^{\mathsf T}Az_0+\sum_{m=1}^{12}w_m\widehat v_m^2
+p_0+r p_1+\sum_{k=2}^{96}|p_k|+E_P.
\end{aligned}
\tag{17}
\]

This is a finite, explicit function of \(r\). All omitted Green squares retain their favorable sign, and all omitted source and potential coefficients have the explicit tails above.

## Completed radius cover

The [certificate script](one-nome-low-trace-certificate-63.py) evaluates (10)--(17) with 160-bit Arb arithmetic on radius intervals. It starts from 80 intervals and subdivides where required. Positivity is certified by a strictly positive Gershgorin lower bound for the full \(46\times46\) matrix \(A\), not by sampled eigenvalues. The exact decimal family is fixed before the interval cover.

The completed [data](one-nome-low-trace-certificate-63.json) report:

| Check | Certified result |
|---|---:|
| Radius interval | Entire \(0\le r\le2/5\) |
| Interval evaluations | 254 |
| Accepted intervals | 167 |
| Failed intervals | 0 |
| Every rate upper bound | \(<0.29849\) |
| Every Gershgorin lower bound | \(>0.75668\) |

The exact recorded extrema are approximately
\(0.29848973480645139578\) and \(0.75668421476998420688\).
The accepted intervals meet at exact rational endpoints and cover the whole radius interval. Therefore

\[
\boxed{\qquad
\sup_{0\le r\le2/5}
\sup_{\substack{\mu\in\mathcal P(\mathbb T)\\\mu_1=r}}
\mathscr E_r(\mu)\le\frac3{10}
<0.306827,\qquad a=\frac25,
\qquad}
\tag{18}
\]

at the exact phase (1). The maximum displayed in the table is an interval upper bound for the explicit dual, not a sampled energy maximum.

For comparison, the undeformed complete real energy at fixed \(r\le1/2\) has supremum
\((\operatorname{Re}f_1-1)r^2\): the higher-mode coefficients are negative, and the density \((1+2r\cos t)/(2\pi)\) attains this value with all higher moments zero. Thus the old real-total-variation cutoff near \(r=0.326\) does not already supply (18). The deformation and the full-source dual produce the enlarged sector.

## Finite-rank diagonal and physical contribution

Let \(\mathcal I_{N,\le R}^{\mathrm{def}}\) be the part of the pullback under the whole global deformation (3) for which the original empirical measure satisfies \(|(\rho_N)_1|\le R\). Define the exterior part by the complementary parameter domain. Then
\[
\mathcal I_N=\mathcal I_{N,\le R}^{\mathrm{def}}
+\mathcal I_{N,>R}^{\mathrm{def}}.
\]
The global deformation is performed before this split. No equality is asserted between separately restricted original and deformed integrals across the sector boundary.

All finite-rank self-terms are explicit. Put
\[
S_g=\sum_{m\ge1}\frac{g_m}{m}
\]
and

\[
\begin{aligned}
\mathcal L_N={}&
N\left[
-\frac{\ell}{24}-\frac{u}{2\ell}+\frac{G_{p,u}(0)}2
-\frac12\log(1-\sigma)+\frac14\log\sigma
-\operatorname{Re}S_g
\right]\\
&+(N-1)\log|\mathcal C|-\log N!
+\frac{N-1}{2}\log(1+a^2).
\end{aligned}
\tag{19}
\]

The Abel half-Haar diagonal contributes
\(-N\log(1-\sigma)/2+N\log\sigma/4\).
The heat-Green diagonal and constant contribute
\(N[G_{p,u}(0)/2-u/(2\ell)-\ell/24]\).
The fast-source self-term is exactly \(-N\operatorname{Re}S_g\).
The Haar-shape estimate deliberately discards a favorable diagonal contribution, so (19) is an upper bound without a missing positive cost.

The full heat diagonal is finite. For example, if \(c_*>0\) is the least eigenvalue of
\[
\begin{pmatrix}1&0\\-\alpha/\ell&2\pi/\ell\end{pmatrix}^{\mathsf T}
\begin{pmatrix}1&0\\-\alpha/\ell&2\pi/\ell\end{pmatrix},
\]
then shell counting gives
\[
G_{p,u}(0)\le\frac8{\ell c_*(e^{u c_*}-1)}.
\]
The fast tail in \(S_g\) is bounded by (5). Thus every constant in (19) is finite and checkable, independently of rank.

Applying the pointwise Abel and heat inequalities before the empirical pair sum gives the actual finite-rank bound

\[
\boxed{\qquad
|\mathcal I_{N,\le2/5}^{\mathrm{def}}|
\le\exp\left(\frac3{10}N^2+\mathcal L_N\right),
\qquad
\limsup_{N\to\infty}N^{-2}
\log|\mathcal I_{N,\le2/5}^{\mathrm{def}}|
\le\frac3{10}.
\qquad}
\tag{20}
\]

The Cartan normalization, factorial, complete source self-term, vector diagonal, and Jacobian are retained. The bound applies directly to empirical measures; collisions are handled by the exact product and the finite diagonal accounting.

The whole-cycle identity also preserves a holomorphic insertion. The full coarea factor remains \(N^2-P_2P_{-2}\), whose modulus on this sector is at most \(N^2(1+e^{4aR})\); this only adds a polynomial-rank factor to (20).

The global deformation exists for every physical phase with the fixed moduli because its pole exclusion uses only \(2a<1\). The quantitative certificate (18)--(20) is for the exact decimal phase (1). No exterior-sector, full-index, or all-phase upper bound is claimed. The completed result is a uniform complete-source certificate for the entire low-first-moment sector, substantially larger than the earlier tiny Wasserstein neighborhood.
