# Compact squashed Gaussian contour

Date: 2026-10-17. The actual compact squashed Chern–Simons core admits a rank-uniform bound for analytic one-body fields, and therefore for sufficiently small quadratic trace sources. The proof uses finite Fourier truncation, cyclic row shifts, and exterior powers of finite moment matrices. The trace constraint is imposed on the actual compact cube, with all endpoint curtains retained. The pure compact core is also uniformly nonzero near equal angular periods. Applying the source theorem across coalescing periods requires a separate uniform coefficient bound on the chosen parameter boundary.

This is a finite-contour result. It does not extend the unbounded two-alphabet analytic functional ruled out in [squashed-core.md](squashed-core.md).

## Compact moment matrix

Let \(\theta\) belong to a fixed compact subinterval of \((0,\pi/2)\), let \(\zeta=e^{-i\theta}\), and take the actual segment

$$
\mathcal S=\zeta[-R_-,R_+],\qquad
A_\pm=R_\pm\cos\theta\ge A_0,\qquad
A_{\max}\le\Lambda A_0,\qquad A_0\gg1.
\tag{1}
$$

Fix a complex disk \(|b-1|\le\delta_0<1/4\). The square root convention is that of squashed-core.md: \(b^2=\sigma/\tau\), while the Gaussian variable is scaled by \(s=\sqrt{\sigma\tau}\). Throughout this note \(b\) is the squashing parameter, not the imaginary part of an angular period.

Put

$$
\begin{gathered}
\varrho_j=\frac{N+1-2j}{2},\qquad
\alpha_{jk}=b\varrho_j+b^{-1}\varrho_k,\qquad
L=e^{i\theta}\ell,\quad \ell\in\mathbb R,\\
c=mb+k/b,\qquad d=|m|+|k|,\qquad m,k\in\mathbb Z.
\end{gathered}
\tag{2}
$$

Define the finite one-body moment matrix

$$
\mathsf A_c^{\mathcal S}(L)_{jk}
=\int_{\mathcal S}
e^{-\pi iNx^2-\pi iLx+2\pi(\alpha_{jk}+c)x}\,dx.
\tag{3}
$$

For the pure rank-\(N\) core, Andréief's identity gives

$$
Z_{\mathcal S}^{L}[1]
:=\frac1{N!}\int_{\mathcal S^N}
e^{-\pi iN\sum_i x_i^2-\pi iL\sum_i x_i}
\Delta_b(x)\Delta_{1/b}(x)\,d^Nx
=\det\mathsf A_0^{\mathcal S}(L).
\tag{4}
$$

Only entire Gaussian exponentials are completed at this stage. Their full Gaussian moments are

$$
\mathsf A_c^\infty(L)_{jk}
=\frac{e^{-\pi i/4}}{\sqrt N}
\exp\left[-\frac{\pi i}{N}
\left(\alpha_{jk}+c-\frac{iL}{2}\right)^2\right].
\tag{5}
$$

This formula is valid for every finite \(m,k\). No infinite Fourier source has been inserted into the completed integral.

## Balanced matrix

Let

$$
\begin{aligned}
D_j(L)&=
\exp\left[-\frac{\pi ib^2\varrho_j^2}{N}
-\frac{\pi Lb\varrho_j}{N}\right],\\
E_k(L)&=
\exp\left[-\frac{\pi ib^{-2}\varrho_k^2}{N}
-\frac{\pi Lb^{-1}\varrho_k}{N}\right],\\
\mathsf B_c^{\mathcal S,\infty}
&=e^{\pi i/4-\pi iL^2/(4N)}
D^{-1}\mathsf A_c^{\mathcal S,\infty}E^{-1}.
\end{aligned}
\tag{6}
$$

Then

$$
\mathsf B_0^\infty=\mathsf W,\qquad
\mathsf W_{jk}=\frac1{\sqrt N}
e^{-2\pi i\varrho_j\varrho_k/N},\qquad
\mathsf W^*\mathsf W=I.
\tag{7}
$$

The matrix that must be inverted is therefore unitary after explicit one-body factors have been removed. Write
\(\delta_b=\max(|\operatorname{Im}b^2|,|\operatorname{Im}b^{-2}|)\).
The modulus cost of the factors in (6), entry by entry, is at most

$$
\exp\left[C\delta_bN+C|\ell|+C\ell^2/N\right].
\tag{8}
$$

This is an exponential one-body rank cost, not a cost exponential in \(N^2\).

## Exact endpoint comparison

Complete the segment by its two outward vertical tails

$$
X_\pm(t)=\pm[A_\pm-i(A_\pm\tan\theta+t)],
\qquad t\ge0.
\tag{9}
$$

These are homologous to a Gaussian decay ray for every fixed exponential polynomial. No pole is crossed, since the integrands in (3) are entire. On either tail, the real part of its exponent is at most

$$
\begin{aligned}
&-2\pi N\tan\theta\,A_\pm^2+C(N+d)A_\pm\\
&\hspace{8mm}
-\left[2\pi NA_\pm-\pi|\ell|\cos\theta
-C\delta_b(N+d)\right]t.
\end{aligned}
\tag{10}
$$

Indeed \(|\operatorname{Re}(\alpha_{jk}+c)|\le C(N+d)\), whereas
\(|\operatorname{Im}(\alpha_{jk}+c)|\le C\delta_b(N+d)\) in the fixed \(b\)-disk. The endpoint FI modulus is one. The negative Gaussian endpoint term is quadratic in \(A_\pm\).

Choose fixed sufficiently small \(q,c_0>0\), then \(A_0\) sufficiently large. For

$$
|\ell|\le qNA_0,\qquad d\le c_0NA_0,
\tag{11}
$$

the two tail integrals are at most \(C(NA_0)^{-1}e^{-cNA_0^2}\), uniformly in \(j,k,b\). The normalization costs in (8) are absorbed by decreasing \(q\) and the rate. Passing from maximum entry to operator norm gives

$$
\boxed{
\|\mathsf B_c^{\mathcal S}(L)-\mathsf B_c^\infty(L)\|
\le \varepsilon_N,\qquad
\varepsilon_N=\frac C{A_0}e^{-cNA_0^2}.
}
\tag{12}
$$

All constants are uniform over the fixed angular interval, squashing disk, and endpoint ratio. Both tails are retained in (12).

At \(c=0\), write \(\mathsf B_0^{\mathcal S}=\mathsf W+\mathsf E_N\). For \(\varepsilon_N<1/2\),

$$
\left|\log\frac{\det\mathsf A_0^{\mathcal S}}
{\det\mathsf A_0^\infty}\right|
=\left|\operatorname{Tr}\log(I+\mathsf W^*\mathsf E_N)\right|
\le2N\varepsilon_N.
\tag{13}
$$

The logarithm is the branch fixed by the convergent matrix series. This proves nonvanishing, rather than presupposing it from continuity.

## Trace projection and finite curtain

The full determinant has exact FI dependence

$$
Z_\infty^{L}[1]=Z_\infty^0[1]\,e^{\pi iL^2/4},
\qquad
\left|e^{\pi iL^2/4}\right|
=e^{-\pi\sin(2\theta)\ell^2/4}.
\tag{14}
$$

The linear row and column factors sum to zero because \(\sum_j\varrho_j=0\). Thus (13) can be integrated over the low-FI window without a factor proportional to its length.

For the actual compact trace section, the exact Fourier formula is

$$
J_{SU,N,b}^{\mathcal S}
=\frac{\sqrt N}{2\zeta}
\int_{\mathbb R}Z_{\mathcal S}^{\zeta^{-1}\ell}[1]\,d\ell.
\tag{15}
$$

At \(|\ell|>qNA_0\), shift the finite \(u\)-intervals, where \(x=\zeta u\), by a fixed small imaginary amount, retaining both curtains at each endpoint. The two squashed Weyl denominators are entire. Uniformly in the fixed \(b\)-disk their logarithmic modulus on these rectangles is at most \(CN^2+CN\sum_i|u_i|\), which a fixed fraction of the Gaussian absorbs. The exact FI factors and the all-curtain Laplace integral are those in clipped-boundary.md, equations (26)–(29). Hence

$$
\frac{\sqrt N}{2}
\int_{|\ell|>qNA_0}|Z_{\mathcal S}^{\zeta^{-1}\ell}[1]|\,d\ell
\le e^{CN^2-cN^2A_0}
+e^{CN^2-cN^2A_0^2}.
\tag{16}
$$

The full-Gaussian FI tail is smaller. The modulus of the pure framing below and its inverse cost at most \(e^{C|b-1|^2N^2}\), which is absorbed in (16) for large \(A_0\). Combining the low- and high-FI estimates proves the actual trace-compact formula

$$
\boxed{
\begin{aligned}
J_{SU,N,b}^{\mathcal S}
={}&C_{SU(N)}
\exp\left[-\frac{\pi i}{12}(N^2-1)
(b^2+b^{-2}-2)\right]\\
&\times
\left[1+O(N\varepsilon_N)+O(e^{-cN^2A_0})\right],
\qquad
C_{SU(N)}=\sqrt N\,e^{-5\pi i(N^2-1)/12}.
\end{aligned}}
\tag{17}
$$

The squashed framing is the exact determinant of squashed-core.md. This proof compares the actual compact contour with that determinant, including its trace constraint and every endpoint curtain.

## Quadratic angular comparison

Take \(b=e^\epsilon\) in a fixed complex disk. The quotient of the left side of (17) by its displayed pure completed factor is holomorphic, even in \(\epsilon\), and uniformly within \(1/2\) of one for large rank. Evenness follows either from exchanging the two Weyl factors or from transposing the moment matrix. Its holomorphic logarithm is therefore justified by (12)–(17).

Cauchy's estimate on the fixed disk, followed by restriction to a smaller disk, gives a quadratic bound for the variation of that logarithm. Since \(b^2+b^{-2}-2=4\epsilon^2+O(\epsilon^4)\),

$$
\left|
\log\frac{J_{SU,N,e^\epsilon}^{\mathcal S}}
{J_{SU,N,1}^{\mathcal S}}
\right|
\le C|\epsilon|^2N^2.
\tag{18}
$$

This use of holomorphy is supported by a concrete zero-free estimate on the full disk. It is not an inference from formal evenness alone.

Upon multiplication by the exact physical scalar in squashed-core.md, equation (31), the framing cancels algebraically. For the pure part the remaining compact correction has only the exponentially small relative error in (17). The interacting source has not yet been included.

## Finite compact insertion operator

For the completed finite exponential mode in (2), exact Gaussian algebra gives

$$
\begin{aligned}
\mathsf B_c^\infty
&=e^{-\pi ic^2/N-\pi Lc/N}
\mathsf U_c\mathsf W\mathsf V_c,\\
(\mathsf U_c)_{jj}&=e^{-2\pi ibc\varrho_j/N},\qquad
(\mathsf V_c)_{kk}=e^{-2\pi i(c/b)\varrho_k/N}.
\end{aligned}
\tag{19}
$$

Because \(bc=mb^2+k\) and \(c/b=m+kb^{-2}\), the integer cross terms have unit modulus. Thus

$$
\|\mathsf B_c^\infty\|
\le
\exp\left[C\delta_b(d+d^2/N)+C|\ell|d/N\right].
\tag{20}
$$

For \(d\le c_0NA_0\), (12) transfers this bound to the actual compact insertion

$$
\mathsf T_c^{\mathcal S}
:=\mathsf B_c^{\mathcal S}
(\mathsf B_0^{\mathcal S})^{-1}.
\tag{21}
$$

Its difference from \(\mathsf B_c^\infty\mathsf W^*\) is at most
\(C\varepsilon_N(1+\|\mathsf B_c^\infty\|)\).
The operator in (21) is similar to
\(\mathsf A_c^{\mathcal S}(\mathsf A_0^{\mathcal S})^{-1}\), so traces and determinant cumulants are unchanged by this normalization.

For arbitrary \(d\), estimate (3) on the actual finite segment. Its FI modulus is one, and a completed square for the Gaussian gives
\[
|(\mathsf A_c^{\mathcal S})_{jk}|
\le C N^{-1/2}e^{CN+CA_{\max}d}.
\]
When \(d>c_0NA_0\), the additional costs in (8) are absorbed into \(CA_{\max}d\). For lower degrees use (20). Consequently the finite compact operator obeys the all-degree bound

$$
\boxed{
\|\mathsf T_c^{\mathcal S}\|
\le \exp[CN+CA_{\max}d],
\qquad m,k\in\mathbb Z,\quad |\ell|\le qNA_0.
}
\tag{22}
$$

Unlike the completed functional, the finite compact operator has only exponential degree growth. Fixed-order derivatives with respect to \(c\), which insert powers of \(x\), have the same bound with explicit polynomial factors in \(1+A_{\max}+d/N+|\ell|/N\). This follows either by differentiating the finite integral or by Cauchy estimates in a fixed complex neighborhood of \(c\).

For example, suppose a properly grouped one-body Fourier tail has coefficients bounded by \(Ce^{-\lambda d/|s|}\). The direct compact estimate gives

$$
\left\|\sum_{d\ge M}t_{m,k}\mathsf T_{mb+k/b}^{\mathcal S}\right\|
\le
C\exp\left[
CN-\left(\frac{\lambda}{|s|}-CA_{\max}\right)M
\right],
\tag{23}
$$

after including the polynomial number of modes in a slight reduction of \(\lambda\). If \(A_{\max}\asymp D/|s|\), choose \(D\) small first. With \(M=c_0NA_0\), (23) is then exponentially small in rank at sufficiently small \(|s|\). The tail is estimated on the finite compact segment; it is not passed through an infinite completed Fourier expansion.

## Finite analytic source

The following argument controls the source exponential itself. Write \(z=e^{2\pi bx}\), \(w=e^{2\pi x/b}\), and take analytic fields with zero constant term:

$$
f(z)=\sum_{m\ne0}t_mz^m,\qquad
k(w)=\sum_{m\ne0}u_mw^m,\qquad
F=\sum_{m\ne0}|t_m|e^{h|m|},\qquad
G=\sum_{m\ne0}|u_m|e^{h|m|}.
\tag{24}
$$

The letter \(h\) in this section denotes analytic width. It is unrelated to the number of external eigenvalues in the other contour notes. Let \(R_{\min}=\min(R_-,R_+)\), \(R_{\max}=\max(R_-,R_+)\). Fix a sufficiently large number \(\lambda\). Uniformly in the fixed \(b\)-disk and angular interval, there are constants such that

$$
R_{\min}\ge C(1+\lambda),\qquad
h-CR_{\max}\ge C(1+\lambda+\lambda^2)
\tag{25}
$$

imply, for \(N\ge2\),

$$
\boxed{
\left|
\frac{Z_{\mathcal S}^{\,e^{i\theta}\ell}
[e^{\sum_i(f(z_i)+k(w_i))}]}
{Z_\infty^0[1]}
\right|
\le
e^{-\pi\sin(2\theta)\ell^2/4}\,
e^{C(1+F^2+G^2)},
\qquad |\ell|\le\lambda N.
}
\tag{26}
$$

There is no restriction on the amplitudes \(F,G\). The constants are independent of rank. The same proof works for the asymmetric segment (1); only the fixed endpoint ratio enters the constants.

Here is a finite-matrix proof. First set \(L=0\), put \(g=e^f\), \(v=e^k\), and truncate their Laurent series to \(|m|<N\). Their coefficients satisfy
\(|g_m|\le e^F e^{-h|m|}\), and similarly for \(v_m\). Every term of the resulting finite product is an entire Gaussian exponential and may be completed using (5).

For an integer \(m\), let \(\mathsf R_m\) be the matrix expressing the row exponent shift \(\varrho_j\mapsto\varrho_j+m\) in the completed pure matrix \(\mathsf A=\mathsf A_0^\infty(0)\). Take \(\mathsf U\) to be the actual shift at \(b=1\), so \(\mathsf U^N=(-1)^NI\). For \(|m|<N\),

$$
\begin{gathered}
\mathsf A_{mb}^\infty(0)=\mathsf R_m\mathsf A,\qquad
\|\mathsf R_m\|\le e^{C|m|},\\
\mathsf R_m-\mathsf U^m
\text{ is supported in the first or last }|m|
\text{ rows}.
\end{gathered}
\tag{27}
$$

To verify the bound, a positive shift wraps only the first \(m\) rows. Its extra Gaussian multiplier on such a row is
\[
(-1)^{N-1}
\exp\!\left[-2\pi ib^2(\varrho_j+m-N)-\pi ib^2N\right].
\]
Its logarithmic modulus is at most \(C m\), because
\(2(\varrho_j+m-N)+N=1-2j+2m\) for \(1\le j\le m\).
The negative shift is identical at the other endpoint. The corresponding column shift uses \(b^{-2}\). Moreover the row multiplier is unchanged by an integer column shift: its additional factor is \(e^{-2\pi im'}=1\). Therefore the completed finite source matrix factorizes exactly as

$$
\mathsf A[g_{<N}v_{<N}]
=\mathsf B_g\mathsf A\,\mathsf B_v^{\mathsf T},
\qquad
\mathsf B_g=\sum_{|m|<N}g_m\mathsf R_m,
\tag{28}
$$

with the analogous column matrix \(\mathsf B_v\). Equation (28) is used only for the finite truncation.

The unitary functional calculus gives
\(g(\mathsf U)=e^{f(\mathsf U)}\) and
\(\|g(\mathsf U)^{-1}\|\le e^F\).
Let \(\mathsf E_g=g(\mathsf U)^{-1}\mathsf B_g-I\).
For each \(r<N\), the terms of degree at most \(r\) in
\(\mathsf B_g-g(\mathsf U)\) have rank at most \(2r\), since their nonzero rows lie in the two endpoint blocks. The remaining coefficients and the omitted cyclic tail give

$$
s_{2r+1}(\mathsf E_g)
\le C e^{CF-c h_0r},
\qquad h_0=h-C>0.
\tag{29}
$$

The singular-value sum is finite and satisfies
\[
\sum_j\log(1+s_j(\mathsf E_g))
\le C(1+F^2).
\]
Indeed split the geometric sum at \(r\asymp(1+F)/h_0\). The first part has at most \(C(1+F)/h_0\) terms of size \(C(1+F)\); the second part is a convergent geometric tail. The constants can be chosen uniformly once \(h_0\ge1\).

The zero constant term of \(f\) is essential. It gives
\(\operatorname{Tr}f(\mathsf U)=N\sum_{j\ne0}t_{jN}\omega^j\)
for a unit complex number \(\omega\), and hence
\(|\log\det g(\mathsf U)|\le NF e^{-hN}\).
Combining this with (29) proves the exterior-power bound

$$
\left\|\bigwedge^{N-j}\mathsf B_g\right\|
\le
\exp\!\left[C(1+F^2)+jF\right],
\qquad 0\le j\le N.
\tag{30}
$$

The same estimate holds for \(\mathsf B_v\).

It remains to compare the finite factorization with the actual compact matrix. On \(\mathcal S\), both alphabets have logarithmic modulus at most \(CR_{\max}\). The omitted coefficients of \(g\) or \(v\) therefore contribute at most
\[
\exp\!\left[C(F+G)-(h-CR_{\max})N+CN\right]
\]
to the matrix norm, after absorbing polynomial factors in \(N\). The completed retained modes have total degree less than \(2N\); their two endpoint tails contribute at most
\(\exp[C(F+G)-cNR_{\min}^2+CNR_{\max}]\)
by (10). No analytic field is evaluated on an unbounded tail.

For nonzero \(L\), introduce only the FI diagonal factors
\[
(\mathsf D_L)_{jj}=e^{-\pi Lb\varrho_j/N},\qquad
(\mathsf E_L)_{kk}=e^{-\pi Lb^{-1}\varrho_k/N}.
\]
They both have determinant one. In every completed finite moment, completing the scalar Gaussian shifts the fields to

$$
g_L(z)=g(e^{-\pi bL/N}z),\qquad
v_L(w)=v(e^{-\pi L/(bN)}w).
\tag{31}
$$

For \(|L|\le\lambda N\), reserve the fixed width
\(\pi\lambda\max(|b|,|b|^{-1})\) in (24).
The shifted fields then have norms at most \(F,G\) on the smaller annulus. Factoring out
\(e^{\pi iL^2/(4N)}\mathsf D_L\) and \(\mathsf E_L\)
from the actual compact matrix costs
\(e^{CN(1+\lambda+\lambda^2)}\) in its error norm. Condition (25) absorbs this cost and the bound
\(\|\mathsf A^{-1}\|\le e^{CN}\).
Thus, for any fixed sufficiently large \(a>0\), the remaining compact matrix has the form

$$
\mathsf B_{g_L}\mathsf A\mathsf B_{v_L}^{\mathsf T}
+\mathsf E,
\qquad
\|\mathsf E\|\,\|\mathsf A^{-1}\|
\le e^{C(F+G)-aN}.
\tag{32}
$$

The constants in (25) are chosen to ensure this fixed \(a\).

Expand its determinant in the number \(j\) of error columns. The identity
\[
\frac{\|\bigwedge^{N-j}\mathsf A\|}
{|\det\mathsf A|}
=\|\bigwedge^j\mathsf A^{-1}\|
\]
and (30) give

$$
\frac{
|\det(\mathsf B_{g_L}\mathsf A\mathsf B_{v_L}^{\mathsf T}
+\mathsf E)|
}{|\det\mathsf A|}
\le
e^{C(1+F^2+G^2)}
\left(1+e^{C(F+G)-aN}\right)^N
\le e^{C'(1+F^2+G^2)}.
\tag{33}
$$

For the last inequality, use the exponentially small binomial factor when \(F+G\le aN/(2C)\), and absorb \(N+N(F+G)\) into \(C'(F+G)^2\) in the complementary case. Restoring the scalar determinant factor gives exactly \(e^{\pi iL^2/4}\), proving (26). In particular there is no additional cost quadratic in the FI variable.

## Actual trace source

The exact Fourier identity (15) applies to the inserted compact integral as well. Its high-FI part can be bounded without the moment-matrix argument. Choose a fixed \(\eta>0\) small enough that both fields remain in their annuli on
\(x=\zeta(u+it)\), \(|t|\le\eta\).
On those rectangles their total logarithmic modulus is at most \(N(F+G)\). The pure Gaussian and two Weyl factors obey
\[
\log|\text{pure density}|
\le CN^2-cN\sum_i u_i^2,
\]
after reserving part of the Gaussian. Constants are uniform in the same \(b\)-disk and angular interval.

Shift each finite \(u\)-interval by \(-i\eta\operatorname{sgn}\ell\), retaining both endpoint curtains. A term with \(j\) curtains is bounded, up to factors \(C^N/N!\) and the choice of endpoint, by

$$
\exp\!\left[CN^2+N(F+G)-cNjR_{\min}^2\right]
e^{-\pi\eta(N-j)|\ell|}
\min\!\left(\eta,\frac1{\pi|\ell|}\right)^j.
\tag{34}
$$

This includes the all-curtain term \(j=N\). For \(|\ell|\ge\lambda N\), the terms \(j\le N/2\) gain \(e^{-c\lambda N^2}\). For \(j>N/2\), retain the endpoint Gaussian and use the exact integral
\[
\int_{\lambda N}^{\infty}\ell^{-j}\,d\ell
=\frac{(\lambda N)^{1-j}}{j-1}.
\]
It is available also at \(j=N\), since \(N\ge2\). Choosing \(\lambda\) sufficiently large, followed by \(R_{\min}\), absorbs the \(CN^2\) bulk bound, the \(3^N\) choices, and the inverse pure framing. Hence

$$
\frac{\sqrt N}{2}
\int_{|\ell|\ge\lambda N}
\frac{|Z_{\mathcal S}^{\,e^{i\theta}\ell}
[e^{\sum_i(f(z_i)+k(w_i))}]|}
{|J_{SU,N,b}^{\infty}[1]|}\,d\ell
\le
e^{N(F+G)-cN^2}
\le
e^{C(F^2+G^2)-c'N^2}.
\tag{35}
$$

Here \(|J_{SU,N,b}^{\infty}[1]|=\sqrt N\,|Z_\infty^0[1]|\), by the scalar Gaussian in (14). Integrating (26) over the low-FI interval and adding (35) proves

$$
\boxed{
\left|
\frac{J_{SU,N,b}^{\mathcal S}
[e^{\sum_i(f(z_i)+k(w_i))}]}
{J_{SU,N,b}^{\infty}[1]}
\right|
\le e^{C(1+F^2+G^2)}.
}
\tag{36}
$$

The numerator is integrated over the actual section
\(\mathcal S^N\cap\{\sum_i x_i=0\}\), with its induced measure. There is no product-domain replacement after trace projection. For an original bounded quadratic source whose logarithmic modulus on the shifted rectangles is at most \(\epsilon N^2\), the same high-FI proof replaces \(N(F+G)\) in (34) by \(\epsilon N^2\); it is still absorbed by the fixed choice of \(\lambda\).

## Small quadratic source

Let

$$
\mathcal Q_N
=\sum_{\omega=1}^2\sum_{m\ge1}
a_{\omega,m}\bigl(p_{\omega,m}p_{\omega,-m}-1\bigr),
\qquad
\mathcal A
=\sum_{\omega=1}^2\sum_{m\ge1}
|a_{\omega,m}|^{1/2}e^{hm},
\tag{37}
$$

where the two alphabets are \(z,w\). If \(\mathcal A\) is sufficiently small, (36) implies

$$
\boxed{
\left|
\frac{J_{SU,N,b}^{\mathcal S}[e^{\mathcal Q_N}]}
{J_{SU,N,b}^{\infty}[1]}
\right|
\le C e^{C\mathcal A^2},
}
\tag{38}
$$

uniformly in rank. To see this, first use finitely many modes and independent standard complex Gaussians \(\xi_{\omega,m}\). The identity
\[
\mathbb E\,e^{\sqrt a\,\xi p+\sqrt a\,\overline\xi q}
=e^{apq}
\]
holds for complex \(a,p,q\). The resulting fields satisfy
\[
F+G\le2\sum_{\omega,m}c_{\omega,m}|\xi_{\omega,m}|,
\qquad c_{\omega,m}=|a_{\omega,m}|^{1/2}e^{hm}.
\]
Cauchy–Schwarz bounds its square by
\(4\mathcal A\sum c_{\omega,m}|\xi_{\omega,m}|^2\).
The Gaussian product is therefore integrable when
\(4C\mathcal A\max c_{\omega,m}<1/2\), and its logarithm is at most \(C\mathcal A^2\). The diagonal scalar \(e^{-\sum a_{\omega,m}}\) has the same bound. This domination also permits the limit of finite mode cutoffs, all taken on the actual compact contour.

The field theorem and its trace argument do not depend on the three chiral potentials. Under the balancing condition \(\sum_i\Delta_i=1+\sigma+\tau\), the same central Gaussian is obtained for independent \(\Delta_i\) near \(1/3\). Such variations affect only the coefficients in (37). A strict modular annular margin therefore makes (38) uniform in these independent flavor parameters as soon as their coefficient norm \(\mathcal A\) is uniformly small.

For the physical coefficients of squashed-core.md, separate coefficient norms become singular when the two periods coalesce. Equation (38) is consequently applied where those norms are controlled, for example on a fixed parameter boundary with an established small-divisor bound. Passing to its interior requires holomorphy of the grouped actual compact source and an ordinary maximum-modulus argument. No infinite completed source functional is used in (26)–(38).

## Contracting alphabet

There is also an exact constant-term representation for the single-alphabet functional \(\mathcal T_b\) of squashed-core.md, equation (9). It applies when
\(q=e^{-2\pi ib^2}\) satisfies \(|q|<1\), equivalently \(\operatorname{Im}b^2<0\), and to scale-invariant symmetric Laurent polynomials.
Let
\[
Q=\{k\in\mathbb Z^N:\sum_i k_i=0\},\qquad
\delta(z)=\det(z_i^{\varrho_j}).
\]
The affine denominator identity, in the centered form of [Rosengren–Schlosser, Corollary 6.2](https://arxiv.org/pdf/math/0505213#page=22), is

$$
(q;q)_\infty^{N-1}\delta(z)
\prod_{i\ne j}(qz_i/z_j;q)_\infty
=
\sum_{\substack{\pi\in S_N\\k\in Q}}
\operatorname{sgn}(\pi)\,
q^{(\|\pi\varrho+Nk\|^2-\|\varrho\|^2)/(2N)}
z^{\pi\varrho+Nk}.
\tag{39}
$$

Its normalization can be obtained by expressing the affine alternant as a theta determinant, evaluating its constant factor at \(N\)th roots of unity, and extracting the constant auxiliary Fourier coefficient. Thus the factor \((q;q)_\infty^{N-1}\) is fixed.

For a decreasing integral signature \(\lambda\) of total charge zero, multiply (39), with \(z\) replaced by \(z^{-1}\), by \(s_\lambda(z)\delta(z)\). The constant term vanishes unless
\(\lambda+\varrho=\pi\varrho+Nk\).
If this equality holds, the \(N!\) alternant terms give
\(\operatorname{sgn}(\pi)q^{C_2(\lambda)/(2N)}\).
The Gaussian character formula gives precisely the same value: its winding sign is
\((-1)^{(N-1)\sum k_i}=1\).
Since the Laurent Schur characters span the charge-zero algebra,

$$
\boxed{
\mathcal T_b(H)
=
\frac{(q;q)_\infty^{N-1}}{N!}
\operatorname{CT}\!\left[
H(z)\prod_{i\ne j}(z_i/z_j;q)_\infty
\right].
}
\tag{40}
$$

Here \(H\) is the inserted Laurent polynomial, not an angular nome.

Put \(P_m=p_mp_{-m}\) and \(c_m=q^m/(1-q^m)\).
On the unitary torus,
\[
\prod_{i\ne j}(qz_i/z_j;q)_\infty
=\exp\!\left[-\sum_{m\ge1}\frac{c_m}{m}(P_m-N)\right].
\]
The scalar identity
\(\sum_{m\ge1}c_m/m=-\log(q;q)_\infty\)
then converts (40), by the ordinary Weyl integration formula, to

$$
\boxed{
\mathcal T_b(H)
=\frac1{(q;q)_\infty}
\mathbb E_{\mathrm{Haar},\,U(N)}
\left[
H(U)\exp\!\left(
-\sum_{m\ge1}\frac{c_m}{m}
|\operatorname{Tr}U^m|^2
\right)
\right].
}
\tag{41}
$$

The scalar is independent of rank. Scale invariance makes the Haar \(SU(N)\) version identical. In particular (41) gives \(\mathcal T_b(1)=1\), rather than an unnormalized partition function.

This representation has a rank-uniform total variation bound at each fixed \(|q|<1\). Set
\(\gamma_m=\max(0,-\operatorname{Re}c_m)\).
The identity
\[
\operatorname{Re}\frac{z}{1-z}>-\frac12
\qquad (|z|<1)
\]
shows that \(0\le\gamma_m<1/2\), and \(\sum_m\gamma_m<\infty\).
For every partition \(\nu\),
\[
\mathbb E_{\mathrm{Haar}}|p_\nu(U)|^2
\le z_\nu.
\]
Indeed, expanding \(p_\nu\) into Schur functions and using Haar orthogonality discards the partitions with more than \(N\) rows from the full Hall norm \(z_\nu\). Expanding a nonnegative quadratic exponential consequently gives

$$
\mathbb E_{\mathrm{Haar}}
\exp\!\left(\sum_{m\ge1}\frac{\gamma_m}{m}|p_m|^2\right)
\le\prod_{m\ge1}(1-\gamma_m)^{-1}.
\tag{42}
$$

Monotone convergence justifies the infinite sum. Therefore

$$
\boxed{
|\mathcal T_b(H)|
\le
\frac{\|H\|_{\mathbb T^N}}
{|(q;q)_\infty|}
\prod_{m\ge1}(1-\gamma_m)^{-1}.
}
\tag{43}
$$

An additional source \(\sum_m a_m(P_m-1)\) is controlled by the same proof if
\[
\Gamma_m=\gamma_m+m\max(\operatorname{Re}a_m,0)<1,
\qquad \sum_m\Gamma_m<\infty,
\]
with the bound
\(|(q;q)_\infty|^{-1}e^{-\operatorname{Re}\sum a_m}
\prod_m(1-\Gamma_m)^{-1}\).

The hypothesis \(|q|<1\) is essential here. For nonreal \(b^2\), the reciprocal alphabet has the opposite sign of imaginary part. Formula (43) does not bound that amplifying alphabet, nor is its norm continued through \(|q|=1\). The actual compact theorem (38) has a different proof and has no such sign restriction.

## Stable moment

The finite \(q\)-Whittaker norm supplies the exact stable-degree range. After normalizing its constant term as in (40), the torus norm is

$$
\langle P_\lambda,P_\mu\rangle_{N,q}
=\delta_{\lambda\mu}
\prod_{j=1}^{N-1}(q;q)_{\lambda_j-\lambda_{j+1}}.
\tag{44}
$$

This is the \(t=0\) finite Macdonald norm; the unnormalized formula and measure appear in [Mucciconi, equations (1.14) and (4.2)](https://arxiv.org/html/2502.00478v1#S4.SS1). When \(|\lambda|<N\), one has \(\lambda_N=0\), so (44) agrees with the infinite-variable \(q\)-Whittaker norm. Thus, on homogeneous symmetric polynomials of degree \(D<N\), the finite form equals the stable form. In the power-sum basis the latter is
\(\langle p_\nu,p_\mu\rangle_q
=\delta_{\nu\mu}z_\nu\prod_j(1-q^{\nu_j})\).
Using (40), this proves

$$
\boxed{
\mathcal T_b\!\left[
\prod_{m\ge1}p_m^{r_m}p_{-m}^{s_m}
\right]
=
\delta_{\boldsymbol r,\boldsymbol s}
\prod_{m\ge1}r_m!\,[m(1-q^m)]^{r_m},
\quad
\sum_mmr_m=\sum_mms_m=D<N.
}
\tag{45}
$$

Although derived first for \(|q|<1\), each finite identity in (45) is an identity in \(q\) and continues to all \(b\). The bound (43) does not share that continuation.

Equation (45) yields the coefficientwise stable Gaussian expression for quadratic sources. For the physical equal-flavor coefficients in squashed-core.md, equation (29), the exact algebra is

$$
1-ma_{\omega,m}(1-A_\omega^{-m})
=\frac{(1-T_\omega^m)^3}{1-H_\omega^m},
\qquad T_\omega^3=H_\omega/A_\omega.
\tag{46}
$$

Consequently the stable formal correction is

$$
e^{-\sum_{\omega,m}a_{\omega,m}}
\prod_{\omega=\sigma,\tau}\prod_{m\ge1}
\frac{1-H_\omega^m}{(1-T_\omega^m)^3}.
\tag{47}
$$

For distinct balanced chiral potentials, the cubic numerator in (46) is replaced by
\(\prod_{i=1}^3(1-T_{\omega,i}^m)\), since
\(\prod_iT_{\omega,i}=H_\omega/A_\omega\).
The moment statement (45) is exact in its stated degree range. Equation (47) is a formal stable prediction, not the value of an infinite completed source. Its high-degree convergence cannot be inferred from (45); the compact estimate (38) is what bounds the actual exponential.
