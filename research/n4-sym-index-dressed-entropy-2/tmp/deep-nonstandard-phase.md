# Rational cusp phase and finite-jet selection

Date: 2026-10-28. Fifteenth targeted extension. Status: a new rational-phase separation lemma and a conditional local finite-jet selection lemma, awaiting independent review. The exploration entry was reread in full. The earlier fixed-logarithm estimate is used as an input; its primary proof was not rerun. No parameter scan was used.

The polynomial positive-ray bound extends to every rational multiple of the transformed nome with rational phase of polynomial height. It therefore includes quarter-wall endpoint factors such as a root of unity times $(p')^{b/(2g)}$. A separate finite-jet lemma turns a verified bounded-order Taylor coefficient of a normalized resonant block into a common real-phase lower bound. The latter lemma records hypotheses; it does not assert that the necessary jets have already been proved for every actual normal block.

## Rational phase theorem

Retain

\[
\tau_Q=-\frac5{24}+iy_Q,\qquad
y_Q=\frac{\log4}{2\pi}\frac{2Q}{2Q-1},\qquad
\gamma=\begin{pmatrix}a_0&b_0\\c&d_0\end{pmatrix}\in\mathrm{SL}_2(\mathbb Z),
\]
\[
c>0,\qquad
K_0=24d_0-5c\ne0,\qquad
R=|c\tau_Q+d_0|^2=(K_0/24)^2+c^2y_Q^2,
\]
\[
Y=\frac{my_Q}{g^2R}\ge1,\qquad g\mid m,
\qquad Q\asymp\log^2m.
\tag{1}
\]

Set $B=mQ+e$. Let $A_0\ge1$ be fixed and let $\lambda,r\in\mathbb Q$ satisfy

\[
\lambda\ne0,\qquad h(\lambda),h(r)\le A_0\log B,
\tag{2}
\]

where rational logarithmic height means the logarithm of the larger absolute numerator or positive denominator in lowest terms. In particular $B^{-A_0}\le|\lambda|\le B^{A_0}$; either sign is allowed. Put

\[
z=\exp\bigl(2\pi i(\lambda\gamma\tau_Q+r)\bigr).
\]

Then there is an absolute effective constant $C_0$, independent of all cusp data and characters, such that

\[
\boxed{
\left|1-\frac z{|z|}\right|
\ge B^{-C_0(A_0+1)}.}
\tag{3}
\]

Enlarging $C_0$ covers the finitely many early ranks. The nonzero $c$ and $K_0$ hypotheses are essential: for a horizontal modular direction, or for the distinguished direction $K_0=0$, a rational phase can exactly cancel the rational real part of $\gamma\tau_Q$.

### Exact reduction and height

The exact modular identity is

\[
\gamma\tau_Q=\frac{a_0}{c}
-\frac1{c(K_0/24+icy_Q)}.
\]

Choose an integer $\ell$ nearest to the real phase $\lambda\operatorname{Re}(\gamma\tau_Q)+r$, and define the rational number

\[
\mathcal A=a_0\lambda+c(r-\ell).
\]

Then

\[
\left\|\lambda\operatorname{Re}(\gamma\tau_Q)+r\right\|_{\mathbb R/\mathbb Z}
=\left|\frac{\mathcal A}{c}-\frac{\lambda K_0}{24cR}\right|,
\]
\[
|\mathcal A|\le\frac c2+\frac{|\lambda K_0|}{24R}.
\tag{4}
\]

The denominator of $\mathcal A$ divides the product of the denominators of $\lambda$ and $r$, hence is at most $B^{2A_0}$. The bound (4) controls its numerator without any bound on $a_0$ or $b_0$. Indeed (1) gives

\[
R\ge r_0>0,\qquad R\le Cm/g^2,\qquad
c,|K_0|\le C\sqrt m.
\]

Thus

\[
h(\mathcal A)\le C(A_0+1)\log B.
\tag{5}
\]

If $\mathcal A=0$, the phase distance in (4) is nonzero and polynomially bounded below using $\lambda\ne0$, $K_0\ne0$, and these same height bounds.

If $\mathcal A\ne0$, put

\[
T=\frac1{c^2}\left(\frac{\lambda K_0}{24\mathcal A}
-\frac{K_0^2}{576}\right),\qquad
u=T\frac{(2Q-1)^2}{Q^2}.
\tag{6}
\]

Every quantity in (6) is rational, and

\[
h(u)\le C(A_0+1)\log B.
\tag{7}
\]

The exact phase distance is

\[
\frac{|\mathcal A c|}{R}|y_Q^2-T|
=\frac{|\mathcal A c|}{R}
\left(\frac Q{2Q-1}\right)^2
\left|\left(\frac{\log4}{\pi}\right)^2-u\right|.
\tag{8}
\]

For $u\le0$ the final absolute value is bounded below by a positive constant. For $u>0$, the [already established logarithmic-form lemma](growing-cusp-phase.md), equation (6), gives

\[
|\log4-\pi\sqrt u|\ge\exp[-C(1+h(u))].
\]

Factoring the last term of (8), using (7), and using the polynomial lower bound for the nonzero rational $\mathcal A$ prove a polynomial lower bound for (8). Finally

\[
|1-e^{2\pi i\theta}|\ge4\|\theta\|_{\mathbb R/\mathbb Z}
\]

gives (3). This is the same fixed quadratic-coefficient logarithm approximation as before, not a new estimate for a product of logarithms.

### Endpoint and wall scope

The case $\lambda=0$ is elementary but separate: if $r\notin\mathbb Z$, rational denominator separation gives a polynomial bound; if $r\in\mathbb Z$, the phase is exactly one and (3) is not asserted.

At the rational flavor centre $\alpha_* =\alpha_{\rm old}+1/Q$, the transformed vertical coefficient is

\[
\beta_*'=\frac{17c}{36}+\frac{K_1}{48Q},\qquad K_1=24d_0-53c.
\]

Either condition $3g\beta_*'\in\mathbb Z$ or $4g\beta_*'\in\mathbb Z$ forces $Q\mid K_1$, because $Q>53$ and $Q\nmid g$. A horizontal direction cannot satisfy these conditions. If $K_0=0$, its primitive positive representative is $(24,5)$ and $K_1=-1152$, which is not divisible by $Q$. Hence all such exact centre walls have $c\ne0$ and $K_0\ne0$, after reversing the modular matrix if needed.

For instance, $\lambda=b/(2g)$ has height $O(\log m)$ for $0<|b|\le Cm$, and any root-of-unity multiplier whose order is polynomial in $mQ$ gives an $r$ satisfying (2). Thus (3) applies to the stated quarter-wall factor and its rational-sector variants. The condition concerns the rational centre; its transfer to the selected nearby real phase requires the analytic estimate below or another explicit continuation bound.

## Local finite-jet lemma

Let $m\ge3$, $0<\rho<1/64$, and let $f$ be holomorphic on $D(0,8\rho)$. The coordinate $\zeta$ is the actual additive flavor displacement from the chosen centre. Assume

\[
\sup_{|\zeta|<8\rho}\log|f(\zeta)|\le U,\qquad U\ge0,
\tag{9}
\]

and that for some integer $0\le k\le k_0$,

\[
\boxed{\left|\frac{f^{(k)}(0)}{k!}\right|\ge m^{-A},}
\tag{10}
\]

where $A$ and $k_0$ are fixed constants independent of the rank, subgroup, and character. The derivatives in (10) are in the unscaled physical coordinate $\zeta$.

Define

\[
\mathfrak B=1+U+A\log m+k_0\log(2/\rho).
\tag{11}
\]

For every $H\ge H_0$, there is a union $\mathcal E_f$ of disks, with total radii at most $C\rho e^{-H}$ and at most $C\mathfrak B$ disks, such that on the **same real interval**

\[
I_\rho=[\rho/2,\rho],
\]

one has

\[
\boxed{\log|f(t)|\ge-C H\mathfrak B,
\qquad t\in I_\rho\setminus\mathcal E_f.}
\tag{12}
\]

All constants in this lemma are absolute except for the displayed $A,k_0$ dependence. A more general jet bound $e^{-V}$ replaces $A\log m$ by $V$ without changing the proof.

### A complex anchor covering the real interval

Cauchy's coefficient inequality on $|\zeta|=\rho/2$ gives an actual point $\zeta_*$ with $|\zeta_*|\le\rho/2$ such that

\[
|f(\zeta_*)|\ge m^{-A}(\rho/2)^k,
\qquad
\log|f(\zeta_*)|\ge-A\log m-k_0\log(2/\rho).
\tag{13}
\]

The anchor need not be real and can differ between blocks. Nevertheless

\[
D(\zeta_*,6\rho)\subset D(0,8\rho),
\qquad I_\rho\subset D(\zeta_*,2\rho).
\tag{14}
\]

Apply the one-variable Cartan estimate on the first disk, rescaled to unit radius, with the second disk as its fixed inner fraction. The primary form used is [Goldstein–Schlag–Voda, Lemma 2.2 and Remark 2.3](https://arxiv.org/pdf/1609.09164): an upper logarithmic bound and a centre lower bound control the function outside disks of exponentially small total radius; the inner fraction may be any fixed number below one. The one-variable disk count depends on their logarithmic difference. Equations (11), (13), and (14) give exactly (12).

This geometry prevents a loss of the physical real interval when the lower anchor is obtained at a complex maximum point.

## One phase for a polynomial family

Suppose there are at most $L_m\le m^{A_1}$ normalized functions $f_j$, all holomorphic on the same $D(0,8\rho)$, all obeying (9)–(10) with fixed $A,k_0$, and with upper bounds $U_j$. The family can include every retained resonant block of every subgroup; the anchor points may differ.

Take $H=C+\log(96L_m)$, with an absolute adjustment of $C$ for the constants in (12). The total real length removed by all Cartan disks is at most $\rho/8$. Thus, outside their union,

\[
\boxed{
\log|f_j(t)|\ge
-C_{A_1}\,[1+U_j+\log m+\log(1/\rho)]\log m
\quad\text{for every }j.}
\tag{15}
\]

If previously imposed exclusions remove at most $\rho/8$ from $I_\rho$, the joint remaining set still has length at least $\rho/4$. A common real $t$ can therefore satisfy both the old conditions and every new bound (15). The old exclusion budget on this **same radius and interval** is an explicit hypothesis. This is a refinement of a continuous real-phase selection, not a claim that an already fixed admissible point automatically satisfies the new bounds.

For a normalized normal block, one must first write

\[
\det B_{H,\chi}(\alpha_*+\zeta)
=\mathcal M_{H,\chi}(\zeta)f_{H,\chi}(\zeta),
\tag{16}
\]

where the explicit bulk factor $\mathcal M$ is nonvanishing on the disk and its logarithmic cost remains in the separate ledger. The lemma estimates only $f$. It does not authorize removing an untracked small monomial, or a pole, from the actual determinant.

## Sparse-product scale

Assume that each subgroup has at most $Cm/Q$ retained resonant blocks, or $C(m/Q+g)$ with polylogarithmic $g$, and that the total number across all subgroup labels is polynomial in $m$. Suppose

\[
\log(1/\rho)\le C\frac m{\log^4(m+e)}.
\tag{17}
\]

For one subgroup, (15) gives the normalized inverse-product cost

\[
\boxed{
C\frac mQ
\left[U_*+\frac m{\log^4(m+e)}+\log m\right]\log m,}
\tag{18}
\]

where $U_*$ bounds its $U_j$. If $U_*\le C(\log m)^A$, this has precisely the radius-plus-polylogarithm form and is $o(m^2)$. If instead $U_*\le C[Y+(\log m)^A]$, the $Y$ term must be retained; it cannot be called polylogarithmic in a very deep cusp. It still gives $o(m^2)$ because $Y\le Cm$ and $Q\asymp\log^2m$. Its largest resulting term is $O(m^2/\log m)$. The radius term is $O(m^2/\log^5m)$, and every fixed polylogarithmic term is smaller than $m^2$.

In the very deep family $g=O(\log^4m)$, the additional $g$ in the resonant count is eventually absorbed by $m/Q$. Thus (18) keeps every such retained block. The explicitly factored bulk cost in (16) must still be combined with the signed source action, for example through the allowance proved in [the source note](deep-nonstandard-source.md).

## Actual hypotheses still to prove

For an application to all resonant normal blocks, the required inputs are: a pole-free disk of radius $8\rho$ after the stated normalization; the uniform upper bound (9); one verified Taylor coefficient of order at most a fixed $k_0$ satisfying (10); a polynomial family count and the sparse per-subgroup count; and the compatible old exclusion budget on $I_\rho$. The finite-jet condition is stronger than qualitative nonidentity and cannot be inferred from it. A jet order growing with rank, or an unrecorded exponential coefficient loss, changes (11) and must be counted.

No assertion here supplies those jets for every critical block, proves the complete normal-product asymptotic, evaluates the continuous zero-character current, or assigns its original transport caps and incidence.
