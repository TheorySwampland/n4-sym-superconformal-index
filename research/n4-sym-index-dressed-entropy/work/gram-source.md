# Periodic source on a finite Gram contour

A finite contour with one exactly imaginary alphabet permits a direct periodic-source estimate. That Gram factor folds exactly to Haar measure on \(U(N)\), while the other factor can be bounded by the Gaussian determinant already evaluated in [cardy-torus.md](cardy-torus.md). The resulting source cost is quadratic in the squashing displacement and is uniform as that displacement tends to zero with rank.

This is a restricted insertion theorem. It assumes an explicit positive quadratic bound for the periodic source on the retained finite contour. It does not place the full physical modular source in that class, remove its affine term, or estimate the other contour pieces. In particular, an affine-removal change of variables that also moves the squashed Vandermonde must retain that change; the theorem does not bound its quotient across moving zeros.

## Finite contour

Write
\[
b=e^{a+i\eta},\qquad |a|+|\eta|\le\delta_0,
\qquad n=N^2,
\]
and let
\[
\Delta_\alpha(y)
=\det_{j,k=1}^N e^{2\pi\alpha\rho_jy_k},
\qquad \rho_j=\frac{N+1-2j}{2}.
\tag{1}
\]
The determinant equals the hyperbolic Vandermonde up to a constant phase. For \(\eta\ne0\), put
\[
h=\operatorname{sgn}\eta,\qquad r=|\eta|,
\qquad \theta=\frac\pi2-r,
\]
\[
A=e^{-ha},\qquad \alpha_0=-iA,
\qquad
\alpha=e^{ha}(\sin2r-i\cos2r),
\qquad \gamma=\sin2r.
\tag{2}
\]
On \(x=e^{-i\theta}y\), the two alphabets \(b\) and \(b^{-1}\) are exactly \(\alpha_0\) and \(\alpha\), in one order. At \(\eta=0\), take \(h=1\); both alphabets are then imaginary. Fix an integer \(M\ge1\) and choose
\[
L=\frac{M}{2A},\qquad 2LA=M.
\tag{3}
\]
For small \(\delta_0\), \(L\) stays in a fixed compact interval depending only on \(M\). A larger \(M\) can be used to contain a prescribed finite retained contour.

Let
\[
\begin{aligned}
\mathcal J^{(L)}_{N,b}[R]
={}&\frac{e^{-iN\theta}}{N!}
\int_{[-L,L]^N}
e^{-\pi iN e^{-2i\theta}\sum y_i^2}
\Delta_\alpha(y)\Delta_{\alpha_0}(y)
e^{R(y)}\,d^Ny.
\end{aligned}
\tag{4}
\]
The same upper bounds hold for any measurable subdomain of this cube, by first taking the modulus and enlarging the positive integrals. Define the power sums
\[
p_m^{(0)}(y)=\sum_i e^{2\pi m\alpha_0 y_i},
\qquad
p_m^{(1)}(y)=\sum_i e^{2\pi m\alpha y_i},
\qquad m\in\mathbb Z\setminus\{0\}.
\tag{5}
\]
The passive sums obey \(p_{-m}^{(0)}=\overline{p_m^{(0)}}\).

## Source hypothesis and estimate

Suppose throughout the cube that
\[
2\operatorname{Re}R(y)
\le B_N+\epsilon\sum_{m\ge1}w_m
\left(
|p_m^{(0)}|^2+|p_{-m}^{(0)}|^2
+|p_m^{(1)}|^2+|p_{-m}^{(1)}|^2
\right),
\tag{6}
\]
where \(B_N\ge0\), \(w_m\ge0\), and
\[
w_m\le C_w e^{-\kappa m},\qquad
6\epsilon\sup_m(mw_m)<1.
\tag{7}
\]
Set
\[
D=|\alpha-\alpha_0|,
\qquad
\mathcal W_2(DL)=\sum_{m\ge1}m^2w_m e^{4\pi mDL},
\]
\[
\mathcal D_\epsilon
=\prod_{m\ge1}(1-6\epsilon m w_m)^{-1}.
\tag{8}
\]
Assume \(4\pi DL<\kappa\). Then
\[
\boxed{
\begin{aligned}
\log\frac{|\mathcal J^{(L)}_{N,b}[R]|}{|Z_{N,b}[1]|}
\le{}&C\eta^2N^2+C_M N\log(2N)
+\frac{B_N}{2}+\frac12\log\mathcal D_\epsilon\\
&+8\pi^2\epsilon D^2L^2
\mathcal W_2(DL)N^2.
\end{aligned}}
\tag{9}
\]
Here \(Z_{N,b}[1]\) is the exact completed pure squashed Chern–Simons integral in the normalization of [cardy-torus.md](cardy-torus.md), whose modulus is
\[
|Z_{N,b}[1]|=e^{(N^2-1)J(a,\eta)},
\qquad
J(a,\eta)=\frac\pi6\sinh(2a)\sin(2\eta).
\tag{10}
\]
The constants in (9) are uniform for sufficiently small \(a,\eta\), including arbitrary rank-dependent sequences \(\eta_N\to0\).

In particular, \(D\le C|\log b|\). On a smaller neighborhood with \(4\pi DL\le\kappa/2\), equation (9) implies
\[
\boxed{
\log\frac{|\mathcal J^{(L)}_{N,b}[R]|}{|Z_{N,b}[1]|}
\le
\left(C\eta^2+C_{M,w}\epsilon|\log b|^2\right)N^2
+C_MN\log(2N)+\frac{B_N}{2}+C_{\epsilon,w}.
}
\tag{11}
\]
Thus \(B_N=o(N^2)\) entails no constant positive pressure loss at \(b=1\). The dependence on the full \(|\log b|\), rather than only \(|\eta|\), arises from comparing the two unequal alphabet periods on the finite interval.

## Exact Haar factor

The unweighted Gram matrix for the passive alphabet is diagonal:
\[
\int_{-L}^L
e^{2\pi\alpha_0\rho_jy}
e^{2\pi\overline{\alpha_0}\rho_ky}\,dy
=2L\,\delta_{jk},
\tag{12}
\]
because \(\rho_j-\rho_k\in\mathbb Z\) and \(2LA\in\mathbb Z\). Andreief's identity therefore gives
\[
\frac1{N!}\int_{[-L,L]^N}|\Delta_{\alpha_0}(y)|^2\,d^Ny
=(2L)^N.
\tag{13}
\]
After normalization, the variables \(e^{-2\pi iAy_i}\) have exactly the Haar eigenvalue distribution of \(U(N)\). This follows by folding each coordinate over the \(M\) full periods in (3); every period has the same constant density.

For Haar power sums \(p_m\), the Schur expansion and Cauchy identity give
\[
\mathbb E_{\mathrm{Haar}}
e^{2\operatorname{Re}\sum_{m\ge1}t_mp_m}
\le e^{\sum_{m\ge1}m|t_m|^2}.
\tag{14}
\]
One can first take finitely many modes: the Haar character sum retains only partitions of length at most \(N\), whereas the unrestricted Cauchy sum equals the right side. Integrating against independent complex Gaussian variables then yields
\[
\mathbb E_{\mathrm{Haar}}
e^{s\sum_{m\ge1}w_m|p_m|^2}
\le\prod_{m\ge1}(1-smw_m)^{-1},
\qquad s\sup_m(mw_m)<1.
\tag{15}
\]
The infinite sum follows by monotone convergence. This bound is uniform in rank.

## Comparing the two alphabets

For \(|y|\le L\) and either sign of \(m\),
\[
|e^{2\pi m\alpha y}-e^{2\pi m\alpha_0y}|
\le2\pi |m|DL\,e^{2\pi|m|DL}=:d_{|m|}.
\tag{16}
\]
The imaginary reference alphabet has unit modulus, so this follows directly by integrating the exponential along the line segment from \(\alpha_0\) to \(\alpha\). Hence
\[
|p_{\pm m}^{(1)}-p_{\pm m}^{(0)}|\le Nd_m,
\]
and the quadratic expression in (6) is bounded by
\[
6\sum_mw_m|p_m^{(0)}|^2
+4N^2\sum_mw_md_m^2.
\tag{17}
\]
Combining (13), (15), and (17), the passive source integral satisfies
\[
\begin{aligned}
&\frac1{N!}\int_{[-L,L]^N}
|\Delta_{\alpha_0}(y)|^2 e^{2\operatorname{Re}R(y)}\,d^Ny\\
&\quad\le(2L)^N\mathcal D_\epsilon
\exp\left[B_N+4\epsilon N^2\sum_mw_md_m^2\right].
\end{aligned}
\tag{18}
\]
No property of the active Gram distribution is used here; the whole source has been placed in the passive factor.

## Active Gaussian factor

The modulus of the Gaussian in (4) is \(e^{-\pi N\gamma\sum y_i^2}\). Cauchy–Schwarz, assigning this whole Gaussian to the active factor, gives
\[
|\mathcal J^{(L)}_{N,b}[R]|
\le
\mathcal G^{(L)}_N(2\gamma,\alpha)^{1/2}
\left[
\frac1{N!}\int_{[-L,L]^N}
|\Delta_{\alpha_0}|^2 e^{2\operatorname{Re}R}\,d^Ny
\right]^{1/2},
\tag{19}
\]
where \(\mathcal G^{(L)}\) is the positive Gaussian Gram integral restricted to the cube. We claim
\[
\frac12\log\mathcal G^{(L)}_N(2\gamma,\alpha)
+\frac N2\log(2L)
-(N^2-1)J
\le C\eta^2N^2+C_MN\log(2N).
\tag{20}
\]

For \(r\ge1/N\), enlarge the active integral to the whole real line. The exact determinant and its uniform finite-rank estimate in [cardy-torus.md, equations (26)–(39)](cardy-torus.md) apply, since \(N(2\gamma)\) is bounded below. Set \(R_a=e^{2ha}\). Its limiting pressure obeys the exact identity
\[
\frac12\mathscr G(2\gamma,\alpha)-J
=\frac{\gamma^2}{2\pi^2R_a^2}
\left[\zeta(3)-\operatorname{Li}_3(e^{-\pi R_a/\gamma})\right]
\le C r^2.
\tag{21}
\]
The finite-rank correction is at most \(CN\log(2N)\). Together with the passive factor \((2L)^{N/2}\), this proves (20) in that range.

For \(0\le r<1/N\), completion is unnecessary. Hadamard's Gram determinant inequality gives
\[
\begin{aligned}
\mathcal G_N^{(L)}(2\gamma,\alpha)
&\le\prod_{j=1}^N
\int_{-L}^L e^{-2\pi N\gamma y^2+4\pi\operatorname{Re}\alpha\,\rho_jy}\,dy\\
&\le(2L)^N
\exp\left[4\pi L|\operatorname{Re}\alpha|\sum_j|\rho_j|\right].
\end{aligned}
\tag{22}
\]
Since \(\sum_j|\rho_j|\le N^2/4\), \(|\operatorname{Re}\alpha|\le Cr\), and \(|J|\le Cr\), this costs only \(O_M(N)\) after comparison with (10). It includes \(r=0\) exactly and proves (20) uniformly. Thus the vanishing Gaussian coefficient at equal angles causes no divergence on the finite contour.

Finally, inserting (18) into (19), then using (20) and
\(\sum w_md_m^2=4\pi^2D^2L^2\mathcal W_2(DL)\), proves (9).

## Trace restriction

When the exact source is invariant under a common translation of all coordinates, the same pressure bound applies to a trace-zero retained domain with a fixed margin inside the cube. To see this, add a common center variable \(t\) in a fixed interval \([-\ell,\ell]\) small enough that the translated domain remains in the cube. The Vandermondes and source are unchanged, while
\[
\sum_i(y_i+t)^2=\sum_i y_i^2+Nt^2
\]
on the trace hyperplane. The positive center integral, including its linear-coordinate Jacobian, is
\[
\sqrt N\int_{-\ell}^{\ell}e^{-\pi N^2\gamma t^2}\,dt
\ge\frac{c_\ell}{\sqrt N}
\tag{23}
\]
uniformly for \(0\le\gamma\le1\). The hyperplane total variation is therefore at most a polynomial factor times the enlarged full-cube total variation. Such factors do not change (11) at order \(N^2\). Translation invariance and a fixed center margin are explicit hypotheses of this transfer.

## Scope of the insertion

For an active alphabet with \(\operatorname{Re}\alpha\ne0\), the completed real-line Gram expectation
\[
\mathbb E\exp\left(\epsilon\left|\sum_i e^{2\pi m\alpha y_i}\right|^2\right)
\]
is infinite for every \(\epsilon>0\) and \(m\ge1\). Sending one coordinate to the appropriate infinity makes the outer exponential grow faster than the Gaussian tail. Thus completing the physical quadratic exponential source is invalid even though the completed source-free Gram determinant exists. Equations (18)–(22) avoid that operation: the source stays on a finite contour, and only the source-free active factor is completed.

The periodic normal-form estimate \(|\log W_0|\le C\epsilon(1+E)\), with \(E\) a decaying power-sum quadratic form, would meet the source hypothesis if the Vandermonde factors remained those of (4). For the unequal-angle physical problem, an affine-removal map also replaces those factors by \(\Delta_b(Ty)\Delta_{1/b}(Ty)\). Dividing by the unshifted factors can introduce poles at their zeros; that quotient has not been bounded by (6). The theorem therefore isolates a sufficient periodic mechanism while leaving this concrete affine and moving-divisor problem unresolved.
