# Boundary profiles and the local purity-gap range

For the actual massive Dirichlet collar geometry, the hyperbolic boundary profiles do **not** lie in the square-root range of the full local thermal purity gap. This is an exact endpoint obstruction that retains both the reference vacuum entanglement and its thermal mixing. It strengthens the earlier global-Dirichlet-heat obstruction, but it does not exclude smaller positive fractional powers or establish divergent sandwiched Rényi comparison.

The smaller fractional-range estimate remains open. Targeted high-precision calculations distinguish moderate costs at small powers from rapid quarter-power growth. A constructive range-interpolation lemma identifies what an analytic approximation argument would need to prove. A separate resolvent calculation shows that raw fractional range controls the linear powered-covariance trace, while a positive quadratic remainder still requires information about the compared state. These are the completed results and precise limits of the nineteenth batch.

## The actual local gap

Use $I=(-R,R)\Subset J=(-L,L)$ with $L-R=\delta>0$, mass $m>0$, and inverse temperature $\beta>0$. Let

\[
h=\sqrt{-\partial_x^2+m^2}_D,
\qquad
X=\frac1{2h}\coth\frac{\beta h}{2},\qquad
P=\frac h2\coth\frac{\beta h}{2},
\tag{1}
\]

where the subscript denotes Dirichlet boundary conditions at $\pm L$. Compress these covariances to the full inner Cauchy-data space, giving $X_A,P_A$. In the reference covariance metric the local polarizer and purity gap are

\[
d_\sigma=\frac i2
\begin{pmatrix}
0&X_A^{-1/2}P_A^{-1/2}\\
-P_A^{-1/2}X_A^{-1/2}&0
\end{pmatrix},
\qquad G=I-d_\sigma^2.
\tag{2}
\]

The position block is

\[
G_\phi=X_A^{-1/2}H_A X_A^{-1/2},
\qquad
H_A=X_A-\frac14P_A^{-1}.
\tag{3}
\]

The factors have their natural closed-form meanings. The exact boundary correction contains the profiles

\[
f_{n,e}(x)=\cosh(\kappa_nx),\qquad
f_{n,o}(x)=\sinh(\kappa_nx),\qquad
\kappa_n=\sqrt{m^2+(2\pi n/\beta)^2}.
\tag{4}
\]

The [collar extension estimate](harmonic-boundary-resolvent.md) proves that $v_f=X_A^{-1/2}f$ is a legitimate vector for each such profile. The sought fractional norm is $\|G_\phi^{-\alpha}v_f\|$, with its dependence on $\kappa_n$ retained before summing the positive rank-one boundary terms.

## Exact half-power obstruction with thermal mixing retained

Introduce the pure thermofield-double Gaussian covariance on two copies of $J$:

\[
\mathbb X=\begin{pmatrix}X&Z\\Z&X\end{pmatrix},
\qquad Z=\frac1{2h}\operatorname{csch}\frac{\beta h}{2},
\qquad
\mathbb P=\frac14\mathbb X^{-1}.
\tag{5}
\]

The first-copy momentum block is exactly $P$ in (1). Retain $A=I$ on the first copy and let $\mathcal K$ be its complement: the first-copy collar together with the entire second copy. The pure-state Schur identity gives

\[
H_A=\mathbb X_{A\mathcal K}\mathbb X_{\mathcal K}^{-1}
\mathbb X_{\mathcal K A},
\qquad
G_\phi=\mathbb B\mathbb B^*,
\quad
\mathbb B=X_A^{-1/2}\mathbb X_{A\mathcal K}
\mathbb X_{\mathcal K}^{-1/2}.
\tag{6}
\]

The covariance quadratic form supplies the completion of complement sources, so (6) does not presume that every source has an ordinary $L^2$ representative. Douglas factorization identifies $\operatorname{Ran}G_\phi^{1/2}=\operatorname{Ran}\mathbb B$.

The exact conclusion is

\[
\boxed{
X_A^{-1/2}\bigl[a\cosh(\kappa_nx)+b\sinh(\kappa_nx)\bigr]
\notin\operatorname{Ran}G_\phi^{1/2}
\quad\text{whenever }(a,b)\ne(0,0).
}
\tag{7}
\]

The proof in [thermal-crossmap-range-obstruction.md](thermal-crossmap-range-obstruction.md) realizes a hypothetical complement source as a finite-energy solution on the Euclidean strip $J\times(0,\beta/2)$. It obeys the massive elliptic equation, zero side Dirichlet traces, and zero lower Neumann datum on $I$. The top boundary source represents the entire thermal purification and is unrestricted. The covariance norm equals twice the strip energy, so these properties persist in the completed source space.

If its lower value on $I$ equals $f$ from (7), elliptic Cauchy uniqueness forces the solution to be

\[
U(x,\tau)=f(x)\cos(2\pi n\tau/\beta)
\tag{8}
\]

throughout the connected strip. The side traces would require $f(L)=f(-L)=0$, which forces $a=b=0$ for $m>0$. This contradiction proves (7). The thermal contribution has been included through (5), so this is not merely a failure of one term in a lower bound for the local gap.

Already the zero Matsubara term of the positive position correction satisfies

\[
\mathcal R_X
\geq\frac1{\beta m(e^{2mL}+1)}
|v_m\rangle\langle v_m|,
\qquad v_m=X_A^{-1/2}\cosh(mx).
\tag{9}
\]

Equations (7) and (9) show that no finite constant $C$ can satisfy $\mathcal R_X\leq C G_\phi$. Equivalently, its half-power weighted rank-one contribution has infinite quadratic-form cost. This is a precise obstruction for the actual boundary correction. It leaves the larger ranges $\operatorname{Ran}G_\phi^\alpha$, $0<\alpha<1/2$, undecided.

## Smaller powers: what the calculation actually tests

The [fractional-profile diagnostic](local-purity-profile.md) evaluates the actual lattice resolvent profiles in the normalized local metric, using all inner modes and up to 240 decimal digits. For $m=R=1$, $\beta=4$, and physical collar tending to $\delta=1/4$, it computes the positive Matsubara partial sum

\[
W_{\alpha,4}(a)\leq
\operatorname{Tr}\bigl[G_a^{-\alpha}|\mathcal R_a|G_a^{-\alpha}\bigr],
\tag{10}
\]

retaining frequencies $n=0,\ldots,4$ with their exact multiplicities and boundary coefficients.

| Inner modes | $\alpha=0.05$ | $\alpha=0.10$ | $\alpha=0.15$ | $\alpha=0.20$ | $\alpha=0.25$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 9 | 0.509985 | 0.688078 | 1.035080 | 2.107830 | 7.887714 |
| 17 | 0.679406 | 0.912201 | 1.368854 | 3.510390 | 80.372569 |
| 33 | 0.793072 | 1.065659 | 1.592298 | 4.187833 | 7353.380234 |
| 65 | 0.859819 | 1.158008 | 1.749391 | 3.982702 | $5.0945650\times10^7$ |

The quarter-power growth is present already in the zero-frequency profile. The computation directly tests profile alignment with the local gap; it is not a test of unweighted singular-value decay. Nevertheless, these are four un-certified numerical refinements and positive lower partial sums. Moderate values at small powers do not prove a uniform upper bound, and rapid quarter-power growth does not establish an analytic critical exponent. The exact theorem (7) excludes only the half-power endpoint and larger powers.

The script and numerical data are preserved as [local-purity-profile.py](local-purity-profile.py) and [local-purity-profile.json](local-purity-profile.json). All calculations finished before the quota pause; no background computation remains.

## A constructive target for a smaller range

The remaining range problem can be expressed through controlled approximation inside the exact source range. Suppose actual normalized profiles $v_f$ admit approximants $v_N\in\operatorname{Ran}G^{1/2}$ satisfying

\[
\|v_f-v_N\|\leq C_0e^{-aN},\qquad
\|G^{-1/2}v_N\|\leq C_1e^{bN},
\qquad a>0,\ b\geq0.
\tag{11}
\]

Then

\[
\boxed{
v_f\in\operatorname{Ran}G^{\theta/2}
\quad\text{for every}\quad0<\theta<\frac{a}{a+b}.
}
\tag{12}
\]

The [fractional-gap transfer note](fractional-gap-trace-transfer.md) proves (12) with an explicit geometric-series norm bound by telescoping the approximants and applying spectral interpolation. A quantitative local elliptic continuation construction through the collar could supply (11). It must bound the finite-energy complement-source cost, not just the ordinary approximation error. It must also track growth in $\kappa_n$ strongly enough that the boundary coefficients in (4) remain summable. No construction proving (11) for these actual profiles has been completed.

## From raw range to the powered trace

A smaller raw fractional range would not by itself finish the signed Gaussian argument. Put $B=I+\mathcal R$, $G=I-d_\sigma^2$, and $q=1+\epsilon\in(1,2)$. The required powered perturbation is

\[
P_q(B,d_\sigma)-f_q(d_\sigma),
\qquad
f_q(x)=x\coth(q\operatorname{artanh}x).
\]

[fractional-gap-trace-transfer.md](fractional-gap-trace-transfer.md) gives an exact positive-resolvent expansion

\[
P_q(B,d)-f_q(d)=\mathcal L_q(\mathcal R)+\mathcal N_q(\mathcal R),
\qquad \mathcal N_q(\mathcal R)\geq0.
\tag{13}
\]

If $\mathcal R=G^{\theta/2}S G^{\theta/2}$, $\|S\|_1<\infty$, and $\theta\geq\epsilon$, the linear term has a dimension-independent trace bound after weighting by the Petz margin $m_q(d)^{-1/2}$. The positive quadratic term retains the exact budget

\[
\sum_{s=\pm1}\int_1^\infty
t w_q(t)
\left\|(tB+s d)^{-1/2}\mathcal R(tI+s d)^{-1}
d\,m_q(d)^{-1/2}\right\|_{\mathrm{HS}}^2dt,
\tag{14}
\]

where $w_q(t)>0$ is the explicit weight in the linked note. The remaining issue is the action of the actual boundary perturbation on the compared-state resolvent $(tB+s d)^{-1/2}$ as $t\downarrow1$.

Using only physicality gives $tB+s d\geq b_0(t-1)I$. That crude estimate makes (14) require $\theta>1$. The actual endpoint theorem (7) already excludes the corresponding half-power raw range. Thus this particular completion strategy cannot work for the boundary profiles: it asks for stronger range control than they possess. This is a failure of that estimate, not proof that the actual positive integral (14) diverges. A sharper comparative-resolvent factorization must retain the signed covariance structure.

## Status at the pause

The exact new result is the full thermal half-range obstruction (7), supported by a purification and finite-energy Cauchy argument for the actual geometry. The constructive fractional-range lemma and the linear/quadratic powered-trace decomposition are complete. The small-power continuum range, its full Matsubara trace budget, and the comparative-resolvent estimate remain open. Consequently the full fixed-region quantum Rényi theorem in [continuum-region-collar.md](continuum-region-collar.md) remains unresolved, and no contrary sandwiched-divergence theorem is asserted.

The massless three-dimensional transfer and the interacting SYM application are also still open. The completed results and diagnostics identify the local modular estimate that must be resumed after the pause, rather than a global heat estimate or a mode-count bound. All new mathematical derivations remain subject to independent review.
