# Spatial-axis caloron scalar

## Result

The actual thermal scalar on the spatial axis has a finite two-mode covariance formula. It includes the antiperiodic core modes, the embedding modes, and the exact $\Pi$ dependence. No local BPST replacement or unevaluated chain sum remains in the coefficients below. These blocks can be inserted directly into the twenty-four-coordinate $SU(3)$ Grassmann calculation.

The formulas use unrescaled ADHM scalars $\widehat\phi^{AB}=i\phi^{AB}$ and the fermionic coordinates of [caloron-lifting.md](caloron-lifting.md). Canonical charged fields are $Z=-i\widehat\phi^{12}/g_{\rm YM}$ and $\bar Z=-i\widehat\phi^{34}/g_{\rm YM}$, as explained in [caloron-profile.md](caloron-profile.md). The core and orientation quartics remain $a_c\mathcal K+a_\nu\mathcal E$ in those coordinates.

## Closed coefficient

For an insertion at time $\tau$ relative to the caloron center and at zero spatial displacement, put

\[
\alpha=\frac\pi\beta,
\quad A=\alpha^2,
\quad p=\alpha\cot(\alpha\tau),
\quad H=\alpha^2\csc^2(\alpha\tau),
\quad R=\rho^2,
\quad\Pi=1+RH.
\tag{1}
\]

Thus $p^2=H-A$. Define

\[
\begin{aligned}
T&=\frac{H(1+RA)}\Pi,\\
h_\xi&=\frac{Hp(RA+2)}{2\Pi},
&h_t&=\frac{H(RA+1)(2-RA)}{2\Pi},\\
G_{\xi\xi}&=\frac{H[12H-8A+RA(4H-3A)]}{12\Pi},\\
G_{\xi t}&=\frac{Hp(4-R^2A^2)}{4\Pi},\\
G_{tt}&=\frac{H[12-8A^2R^2+A^2(H+3A)R^3]}{12\Pi}.
\end{aligned}
\tag{2}
\]

The symmetric matrix $G$ has rows and columns labelled by the two lower-index spinors $\chi_\xi^A=\xi^A$, $\chi_t^A=t^A$. Let

\[
E=\begin{pmatrix}0&1\\-1&0\end{pmatrix},
\qquad \psi^A=h_\xi\xi^A+h_t t^A,
\qquad F^{AB}=\frac{\bar\nu^A\nu^B-\bar\nu^B\nu^A}{2\sqrt2}.
\tag{3}
\]

The exact traceless core block and mixed blocks are

\[
C^{AB}
=\frac{4\sqrt2R}{\Pi}
\sum_{p,q\in\{\xi,t\}}G_{pq}
\left[
\chi_p^B\chi_q^{A T}E
-\chi_p^A\chi_q^{B T}E
\right],
\tag{4}
\]

\[
\begin{aligned}
u^{AB}&=-\frac{\sqrt2\rho}{\sqrt\Pi}
\left(\psi^B\bar\nu^A-\psi^A\bar\nu^B\right),\\
v^{AB}&=-\frac{\sqrt2\rho}{\sqrt\Pi}
\left(\nu^B\psi^{A T}E-\nu^A\psi^{B T}E\right).
\end{aligned}
\tag{5}
\]

Here products preserve the displayed Grassmann order. The complete $3\times3$ scalar is

\[
\boxed{
\widehat\phi^{AB}(\tau,\mathbf0)
=\begin{pmatrix}
C^{AB}+\tfrac12TF^{AB}\mathbf1_2&u^{AB}\\
v^{AB}&-TF^{AB}
\end{pmatrix}.
}
\tag{6}
\]

The core scalar-inverse term of equation (7) in the profile note is proportional to the spatial quaternion and vanishes on this axis. Its embedding counterpart is already included as $TF^{AB}/2$. For paired insertion times $\pm\tau_{\rm ext}/2$, $H,R,A,\Pi,T,G_{\xi\xi},G_{tt},h_t$ agree at the two points, while $p,G_{\xi t},h_\xi$ change sign. This is particularly convenient for exact Grassmann multiplication.

## Spinor placement and derivation

Use $\epsilon_{\alpha\beta}=E$, $\epsilon^{\alpha\beta}=-E$, and the thermal unit vector $n_{\alpha\dot\alpha}=\delta_{\alpha\dot\alpha}$. The defining relation $t^{A\alpha}n_{\alpha\dot\alpha}=\bar\eta^A_{\dot\alpha}$ implies $\bar\eta^{A\dot\alpha}=-t^A_\alpha$ after this identification. In particular the upper ADHM core block is $\mu_i=-4\rho s_i t$, while the lower block remains

\[
\mathcal M'_{\alpha,ij}
=4s_i\xi_\alpha\delta_{ij}
-4\rho^2\frac{s_i-s_j}{(i-j)\beta}t_\alpha
\quad(i\ne j),
\qquad s_i=(-1)^i.
\tag{7}
\]

This distinction matters: replacing the upper block by $+4\rho s_i t$ while retaining the lower-block sign in (7) violates the fermionic constraint. The two-site component check in the accompanying script verifies the cancellation explicitly.

Let $k_i=(\tau-i\beta)^{-1}$ and $h=\alpha\csc(\alpha\tau)$, so $h^2=H$. The completed Hilbert sum is

\[
\sum_{j\ne i}\frac{s_j-s_i}{(j-i)\beta}k_j
=(h-s_ip)k_i.
\tag{8}
\]

It follows either by partial fractions and the cotangent/cosecant sums or from the parity decomposition of $\tan[\pi(\tau-i\beta)/(2\beta)]$. The projected core row and column are therefore

\[
\ell_i^A
=-\frac{4\rho}{\sqrt\Pi}
\left[s_i k_i\xi^A+
(s_i+Rp\,s_i k_i-Rh\,k_i)t^A\right],
\qquad r_i^A=\ell_i^{A T}E.
\tag{9}
\]

This exact symplectic relation also fixes the relative signs in the mixed blocks.

Write $a_i=s_i k_i$, $b_i=s_i+Rp\,s_i k_i-Rh\,k_i$, and $f_{ij}=\delta_{ij}k_i^2-Rk_i^2k_j^2/\Pi$. Then

\[
G_{\xi\xi}=a^Tfa,
\quad G_{\xi t}=a^Tfb,
\quad G_{tt}=b^Tfb,
\quad h_\xi=a^Tfs,
\quad h_t=b^Tfs,
\quad T=s^Tfs.
\tag{10}
\]

All sums in (10) converge absolutely. They use only the completed moments

\[
\begin{array}{ll}
P_2=H,&Q_2=hp,\\
P_3=Hp,&Q_3=h(p^2+H)/2,\\
P_4=H(2p^2+H)/3,&Q_4=hp(p^2+5H)/6,
\end{array}
\tag{11}
\]

where $P_j=\sum_i k_i^j$ and $Q_j=\sum_i s_i k_i^j$. Substitution into the diagonal-plus-rank-one form of $f$ proves (2). Finally, [Dorey et al., hep-th/9901128v3, equation (2.71)](https://arxiv.org/pdf/hep-th/9901128) gives (4)–(6). This is a direct thermal ADHM calculation.

As a check, $\beta\to\infty$ gives $A\to0$, $H\to\tau^{-2}$, $p\to\tau^{-1}$. The covariance matrix becomes

\[
G\longrightarrow\frac1\Pi
\begin{pmatrix}\tau^{-4}&\tau^{-3}\\\tau^{-3}&\tau^{-2}\end{pmatrix},
\]

and both the core and mixed fields depend on the expected local spinor $\zeta=\xi+\tau t$. This limit is a consistency check, rather than an input into the thermal expressions.

## Divisor data

At a generic point of $\Pi=0$, $C^{AB}=O(\Pi^{-2})$, $u^{AB},v^{AB}=O(\Pi^{-3/2})$, and $TF^{AB}=O(\Pi^{-1})$. The leading mode covariance is rank one. With $R=-1/H$, its spinor combination is

\[
\chi^A=\xi^A+q\,t^A,
\qquad
q=\frac{p(2H+A)}{H(2H-A)}.
\tag{12}
\]

For paired times the two combinations are $\xi\pm qt$. These formulas supply the actual residue data for the complete Wick/Berezin sum; treating a Grassmann outer product as an ordinary commuting rank-one matrix would be incorrect.

The exact rank-three cubic identity from the profile note still applies:

\[
\left.\operatorname{tr}(\widehat\phi^{12})^3\right|_{\nu^2}
=\frac{3T}{2}F^{12}\operatorname{tr}(C^{12})^2
+3v^{12}C^{12}u^{12}.
\tag{13}
\]

The two terms must be combined before extracting a divisor coefficient. Equations (2)–(6) provide all lower-pole terms as well. The subsequent [complete Wick-pole calculation](caloron-wick-pole.md) combines them, performs the core and orientation saturation, and proves that the highest paired pole survives all four Wick channels.

## Verification

[caloron-axis.py](caloron-axis.py) verifies all six covariance formulas by exact symbolic reduction using $p^2=H-A$ and $h^2=H$. It also checks the two-site fermionic constraint with the spinor convention above, and compares the closed coefficients with finite-chain projections evaluated from the unsummed Hilbert kernel. Run it with `uv run --no-project --with sympy python research/n4-sym-thermal-bounce-polynomial-bound/work/caloron-axis.py`.
