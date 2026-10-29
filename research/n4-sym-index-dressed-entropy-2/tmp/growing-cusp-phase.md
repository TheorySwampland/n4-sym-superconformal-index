# Polynomial phase separation on a nonzero modular wall

Date: 2026-10-28. Twelfth targeted batch. Status: new quantitative phase lemma, awaiting independent review. This is a companion to [the growing-cusp offwall theorem](growing-cusp-offwall.md). It addresses the new phase reduction supplied by the determinant lead; it does not repeat the fixed-cusp calculation or claim the remaining full wall determinant without its analytic assembly.

For a modular cusp with $K_0=24d_0-5c\ne0$, every nontrivial horizontal endpoint phase is separated from the positive real axis by a fixed negative power of $NQ$, uniformly when the quotient cusp height is at least one. The proof uses a primary quantitative theorem for linear forms in logarithms **with algebraic coefficients**. The coefficient field has degree two; there is no growing-level modular norm.

## Statement

Retain the physical point, subgroup conversion, and notation of the offwall note:

\[
\tau=-\frac5{24}+iy_Q,
\qquad
y_Q=\frac{\log4}{2\pi}\frac{2Q}{2Q-1},
\qquad
\gamma=\begin{pmatrix}a_0&b_0\\c&d_0\end{pmatrix}\in\mathrm{SL}_2(\mathbb Z),
\]
\[
c>0,\qquad K_0=24d_0-5c\ne0,\qquad
R=|c\tau+d_0|^2=(K_0/24)^2+c^2y_Q^2,
\]
\[
N=Mg,\qquad
Y=\frac{Ny_Q}{g^2R}\ge1.
\tag{1}
\]

No bound on the top row of $\gamma$ is required. For $1\le b<M$ and $0\le\nu<g$, put

\[
z=(p')^{b/g}e^{-2\pi i\nu/g},\qquad p'=e^{2\pi i\gamma\tau}.
\]

The additive convention gives

\[
\frac{\arg z}{2\pi}
\equiv\frac{a_0b-c\nu}{cg}
-\frac{bK_0}{24cgR}\pmod{\mathbb Z}.
\tag{2}
\]

There are absolute, effectively computable constants $C_1,C_2>0$ such that

\[
\boxed{
\left\|\frac{\arg z}{2\pi}\right\|_{\mathbb R/\mathbb Z}
\ge C_1(NQ+e)^{-C_2}.}
\tag{3}
\]

Equivalently, after an absolute change of constants,

\[
\boxed{\left|1-\frac z{|z|}\right|
=|1-e^{i\arg z}|\ge C_1(NQ+e)^{-C_2}.}
\tag{3a}
\]

Indeed $2\sin(\pi\|\arg z/(2\pi)\|)\ge4\|\arg z/(2\pi)\|$. This measures separation from the positive ray; no lower bound for $|\sin(\arg z)|$ is asserted or needed. In particular negative real endpoints cause no difficulty. The lemma applies in particular to the exact-wall case $Q\mid K_0\ne0$, but that divisibility is not needed for (3). For $b=0$ and $1\le\nu<g$, the elementary root-of-unity bound gives the separate lower bound $1/g$ for the distance in (3).

## Primary logarithmic-form input

The source is Michel Waldschmidt, [*A lower bound for linear forms in logarithms*, Acta Arithmetica 37 (1980), pp. 257–283](https://matwbn.icm.edu.pl/ksiazki/aa/aa37/aa37125.pdf), main theorem on pp. 257–258, DOI [10.4064/aa-37-1-257-283](https://doi.org/10.4064/aa-37-1-257-283). The actual scanned pages were inspected. The theorem treats $\Lambda=\beta_0+\sum_{j=1}^n\beta_j\ell_j$, where $e^{\ell_j}$ and every $\beta_j$ belong to one number field of degree $D$, and $\Lambda\ne0$.

Writing $h$ for absolute logarithmic height, its parameters obey

\[
D^{-1}\le V_1\le\cdots\le V_n,\qquad
V_j\ge\max\{h(e^{\ell_j}),|\ell_j|/D\},
\]
\[
W\ge\max_j h(\beta_j),\qquad
1<E\le\min\{e^{DV_1},\min_j4DV_j/|\ell_j|\}.
\]

With $V_j^+=\max(V_j,1)$, its lower exponent is

\[
C(n)D^{n+2}V_1\cdots V_n
[W+\log(EDV_n^+)]\log(EDV_{n-1}^+)(\log E)^{-n-1},
\tag{4}
\]

where $C(n)\le2^{8n+51}n^{2n}$. There is no residual radical-extension independence hypothesis in the final theorem; the paper removes the auxiliary assumption during its descent.

Apply this with the fixed logarithms

\[
\ell_1=\log4,\qquad\ell_2=\log(-1)=i\pi,
\]

and, for any positive rational $r$,

\[
\xi=\sqrt r>0,\qquad
\mathbb K=\mathbb Q(i\xi)=\mathbb Q(\sqrt{-r}),\qquad [\mathbb K:\mathbb Q]=2,
\qquad
(\beta_0,\beta_1,\beta_2)=(0,1,i\xi).
\tag{5}
\]

The choices $V_1=V_2=4$, $E=2$, and $W=1+h(\xi)$ satisfy every displayed hypothesis uniformly. The form is $\log4-\pi\xi$ and is nonzero: otherwise $4=\exp((-i\xi)\log(-1))$, contrary to the Gelfond–Schneider theorem because $-i\xi$ is algebraic and not rational. Also $h(i\xi)=h(\xi)=h(r)/2$. Thus (4) gives

\[
\boxed{|\log4-\pi\sqrt r|\ge\exp\{-C(1+h(r))\},\qquad r\in\mathbb Q_{>0},}
\tag{6}
\]

with one effective absolute constant. This use of algebraic coefficients is essential; an integer-coefficient version of a logarithmic-form theorem would not justify (6).

## Height reduction of the actual phase

Choose an integer $\ell$ nearest to the right side of (2), and define the integer

\[
A=a_0b-c\nu-\ell cg.
\]

Then the phase distance is exactly

\[
\left\|\frac{\arg z}{2\pi}\right\|
=\left|\frac{A}{cg}-\frac{bK_0}{24cgR}\right|.
\tag{7}
\]

The choice of $\ell$ implies

\[
|A|\le\frac{cg}{2}+\frac{b|K_0|}{24R}.
\tag{8}
\]

The physical $y_Q$ lies in a fixed compact positive interval, and $R\ge r_0>0$. From $Y\ge1$ one has $g^2R\le CN$. Consequently

\[
c,|K_0|\le C\sqrt R\le C\sqrt N,
\qquad cg\le C\sqrt N,
\qquad |A|\le CN.
\tag{9}
\]

These estimates do not involve the size of $a_0$ or $b_0$.

If $A=0$, equation (7) is nonzero because $bK_0\ne0$. Its denominator is polynomially bounded by (9), so (3) follows directly.

If $A\ne0$, put

\[
T=\frac{24bK_0-AK_0^2}{576Ac^2}\in\mathbb Q,
\qquad
\lambda_Q=\frac{Q}{2Q-1},\qquad
r=T/\lambda_Q^2.
\tag{10}
\]

Since $y_Q=\lambda_Q\log4/\pi$, the exact phase identity becomes

\[
\left\|\frac{\arg z}{2\pi}\right\|
=\frac{|Ac|}{gR}|y_Q^2-T|
=\frac{|Ac|\lambda_Q^2}{gR}
\left|\left(\frac{\log4}{\pi}\right)^2-r\right|.
\tag{11}
\]

An unreduced numerator and denominator of $r$ in (10) have magnitude at most $CN^2Q^2$, by (9) and $b\le N$. Therefore

\[
h(r)\le C\log(NQ+e).
\tag{12}
\]

If $r\le0$, the last absolute value in (11) is bounded below by a fixed positive constant. If $r>0$, factor it as

\[
\left|\frac{\log4}{\pi}-\sqrt r\right|
\left(\frac{\log4}{\pi}+\sqrt r\right).
\]

Equations (6) and (12) give a lower bound $(NQ+e)^{-C}$. Finally $|Ac|\ge1$, $\lambda_Q$ is bounded away from zero, and $gR\le CN$. Substitution into (11) proves (3).

## Endpoint use and limitation

Suppose a wall endpoint has the exact leading numerator

\[
(A_*-U)^2-z(1-A_*U)^2,
\qquad |A_*|=|U|=1,
\]

with the hard equations $A_*\ne1,U$ and $U\ne\pm1$. The ratio $[(A_*-U)/(1-A_*U)]^2$, when defined, is nonnegative real. For nonnegative real $a,b$ and any angle $\theta$,

\[
|a-be^{i\theta}|\ge\frac a2|1-e^{i\theta}|.
\]

Thus (3a) supplies a polynomial lower bound for this endpoint numerator after the existing root-of-unity separation is included. If $1-A_*U=0$, its second term vanishes and no phase estimate is needed. The opposite endpoint is covered by the same lemma with $(b,\nu)$ replaced by $(M-b,-\nu-r')$ modulo $g$. An opposite-end alias error $\operatorname{poly}(N,Q)e^{-cY}$ is therefore absorbable in a regime $Y\ge C\log(NQ+e)$ with a sufficiently large absolute effective constant. In particular $Y\ge576Q\log(N+e)$ with $Q\asymp\log^2N$ eventually absorbs every such fixed polynomial loss.

This last implication is an interface for the complete wall calculation. The present lemma does not itself count all soft wall modes, multiply their amplitudes, or prove a full wall determinant theorem. It also does not address $K_0=0$, whose endpoint can be exactly positive real and requires the separate analytic argument. The nonlinear expression $\log4\,\log(\text{algebraic})-\pi^2$ from the earlier endpoint discussion is not being treated as a linear logarithmic form; the new reduction (10)–(11) is what makes the primary theorem applicable.
