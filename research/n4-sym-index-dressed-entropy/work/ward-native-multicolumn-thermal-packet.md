# Complete column interaction bound for the native thermal packet

The interval argument for two active columns extends to the complete legal-tableau sum for an arbitrary skew diagram when its column interactions are kept together in one explicit energy. Summing the endpoint before counting it separately gives a bound for the actual paired $p_1$ thermal packet, with its finite Gram factor and common bath retained. The resulting unrestricted source constant is weaker than the previously established critical constant, but the energy-dependent bound isolates complete endpoint sectors with a smaller cost. Every fixed number of active columns has a polynomial-gap source base and a common rank-linear background.

The unrestricted estimate below has paired leading constant $2\pi^2$, so it does not prove the strict $\pi^2$ target. In particular, fixed-column conclusions are not extrapolated to an increasing column count. These deductions await independent review.

## Complete legal word

Fix $\nu\subseteq\lambda$ with at most $N$ rows and source skew diagram $S=\lambda/\nu$ of size $r$. Let $k_c=\lambda'_c-\nu'_c$ be its active column heights, with zero heights omitted. Retain the row-first balanced canonical coefficient $C_{\lambda\nu}$ from [the creation shuffle](ward-native-creation-shuffle.md), so that

\[
(\widetilde M_N^r)_{\lambda\nu}
=C_{\lambda\nu}\Psi_{\lambda\nu},
\qquad
\|C_{\lambda\nu}\|_{H,U}\le\Lambda_+(H,U)^{2N}.
\tag{1}
\]

For a legal word $\sigma$, let $P_{c,d}(\sigma)$ be the product of its inversion factors whose source boxes lie in the two columns $c<d$. The exact inversion formula gives

\[
\Psi_{\lambda\nu}
=\sum_{\sigma\in\operatorname{SYT}(S)}
\prod_{c<d}P_{c,d}(\sigma).
\tag{2}
\]

The restriction of a legal word to any two columns is a binary interleaving of their top-to-bottom chains. It need not enumerate every legal word of the isolated two-column skew; this is unnecessary. For each fixed box of either chain, its inversions with the other chain form one interval of positive row distances. The exact interval identity from [the two-column packet](ward-native-two-column-thermal-packet.md) therefore applies inside the original word without deleting any other source box:

\[
R_g(d)=\frac{F(g,d)}{F(g+1,d)}
=\frac{K_g(d+1)}{K_g(d)},
\qquad
K_g(d)=
\frac{(1-h^{g-1}u^d)(1-h^{g+1}u^{d-1})}
{(1-h^gu^{d-1})(1-h^gu^d)}.
\tag{3}
\]

Grouping by the smaller column gives at most $\min(k_c,k_d)$ interval factors. Define

\[
A_g(H,U)=
\frac{(1+H^g)(1+H^{g-1}U^2)(1+H^{g+1}U)(1+H^gU)}
{(1-H^gU)(1-H^{g-1}U)(1-H^{g+1})(1-H^gU^2)},
\quad
A=\frac{16}{(1-H)^3(1-U)}.
\tag{4}
\]

The already grouped rational interval has joint Taylor norm at most $A_g\le A$. All its denominators have positive parameter degree. Consequently the full word, with all column pairs retained, obeys

\[
\left\|\prod_{c<d}P_{c,d}(\sigma)\right\|_{H,U}
\le e^{\mathcal E_{H,U}(S)},
\qquad
\mathcal E_{H,U}(S)
:=\sum_{c<d}\min(k_c,k_d)\log A_{d-c}(H,U).
\tag{5}
\]

Taking the finite word sum only after this grouping proves

\[
\boxed{
\|\Psi_{\lambda\nu}\|_{H,U}
\le f^{\lambda/\nu}e^{\mathcal E_{H,U}(\lambda/\nu)}.
}
\tag{6}
\]

No factorization of the whole legal-word sum into independent two-column sums is used in (6). The words in (2) remain the complete legal words of the original skew diagram.

## Height layer and unrestricted energy

For $a\ge1$ put $\mathcal C_a(S)=\{c:k_c\ge a\}$. Then

\[
\boxed{
\mathcal E_{H,U}(S)
=\sum_{a=1}^{N}
\sum_{\substack{c<d\\c,d\in\mathcal C_a(S)}}
\log A_{d-c}(H,U),
\qquad
r=\sum_{a=1}^{N}|\mathcal C_a(S)|.
}
\tag{7}
\]

This is an exact height-layer representation, obtained from
$\min(k_c,k_d)=\sum_{a\ge1}\mathbf1_{k_c\ge a}\mathbf1_{k_d\ge a}$.

For every finite column set $\mathcal C$ and every positive gap $g$, at most $|\mathcal C|$ pairs in $\mathcal C$ have difference $g$. Since $A_g\ge1$, (7) yields

\[
\mathcal E_{H,U}(S)\le r\log\mathcal K(H,U),
\tag{8}
\]

where the convergent product is

\[
\boxed{
\begin{aligned}
\mathcal K(H,U)
&=\prod_{g\ge1}A_g(H,U)\\
&=\frac{
(-H;H)_\infty(-U^2;H)_\infty
(-H^2U;H)_\infty(-HU;H)_\infty}
{(HU;H)_\infty(U;H)_\infty
(H^2;H)_\infty(HU^2;H)_\infty}.
\end{aligned}
}
\tag{9}
\]

Convergence follows from $\log A_g=O_{H,U}(H^{g-1})$. Writing $\beta=-\log H$, monotone integral comparison gives the explicit bound

\[
\log\mathcal K(H,U)
\le\frac{\pi^2}{\beta}+\log\frac2{1-U}.
\tag{10}
\]

The four numerator products contribute at most $4\pi^2/(12\beta)+\log2$; the four reciprocal denominator products contribute at most $4\pi^2/(6\beta)-\log(1-U)$. In the prescribed corner $H=e^{-c/\theta}$, $U=e^{-\theta^{-\kappa}/2}$ with fixed $\kappa>1$, the corresponding Riemann sums also give

\[
\beta\log\mathcal K(H,U)\longrightarrow\pi^2.
\tag{11}
\]

The endpoint logarithm $|\log(1-U)|$ is only $O(\log\theta)$, so it does not affect this limit.

## Actual paired thermal sum

Retain exactly the finite density and normalization

\[
\mathcal S_{N,r}
=W_N\sum_{\ell(\nu)\le N}
q^{|\nu|}R_{N,\nu}
\sum_{\substack{\lambda\supseteq\nu,\ \ell(\lambda)\le N\\
|\lambda|-|\nu|=r}}
C_{\lambda\nu}^{\,2}\Psi_{\lambda\nu}^{\,2},
\qquad
W_N=\frac1{(u;u)_N(u^Nh;h)_\infty}.
\tag{12}
\]

The squares in (12) are algebraic squares. This is the complete normally ordered $p_1$ packet from the creation-shuffle identity, not a trace of a product of color boards. Let $\mathcal S^{\le e}_{N,r}$ mean the same sum restricted to endpoints with $\mathcal E_{H,U}(\lambda/\nu)\le er$; this restriction is made after fixing the strict radii.

For a fixed bath $\nu$, every standard tableau is specified by its sequence of $r$ row additions. There are at most $N^r$ such sequences. Hence

\[
\sum_{\lambda:\,|\lambda|-|\nu|=r}
f^{\lambda/\nu}\le N^r,
\qquad
\sum_{\lambda:\,|\lambda|-|\nu|=r}
(f^{\lambda/\nu})^2\le N^{2r}.
\tag{13}
\]

The second inequality follows by squaring the first nonnegative sum, so no extra endpoint-count factor is paid per source box. Use (1), (6), the complete density bound

\[
\|R_{N,\nu}\|_{H,U}\le D_+(H,U)
=\prod_{a,d\ge0}
\frac{1+H^aU^{d+1}}{1-H^{a+1}U^d},
\]

and the full partition bath sum. With

\[
\mathcal A_N(Q,H,U)=
\frac{D_+(H,U)\Lambda_+(H,U)^{4N}}
{(Q;Q)_\infty(U;U)_\infty(H;H)_\infty},
\tag{14}
\]

one obtains the complete sector bound

\[
\boxed{
\|\mathcal S^{\le e}_{N,r}\|_{Q,H,U}
\le\mathcal A_N(Q,H,U)(N^2e^{2e})^r,
\qquad
\log\mathcal A_N=O_{Q,H,U}(N).
}
\tag{15}
\]

In particular, (8) gives the unrestricted, all-column statement

\[
\boxed{
\|\mathcal S_{N,r}\|_{Q,H,U}
\le\mathcal A_N(Q,H,U)
\bigl(N^2\mathcal K(H,U)^2\bigr)^r.
}
\tag{16}
\]

Equation (16) really sums every endpoint and every bath partition, but its leading paired source constant is $2\pi^2$. The existing [determinant-layer packet estimate](corner-native-layer-source-packet.md) has the better constant $\pi^2$. The value of (15) is its separation by the explicit complete-column energy: sectors satisfying $e\le A_0/\beta+O(\log\theta)$ with $A_0<\pi^2/2$ already obey a strict source bound. Their complementary high-energy sector is not estimated more sharply here.

## Arbitrary fixed column count

Suppose $S$ has at most $m$ active columns, where $m\ge1$. Since $\min(k_c,k_d)\le(k_c+k_d)/2$,

\[
\mathcal E_{H,U}(S)
\le\frac{m-1}{2}\,r\log A(H,U).
\tag{17}
\]

For a fixed endpoint, a legal word is specified by its sequence of active columns, so $f^S\le m^r$. For a fixed $\nu$, each row receives at most $m$ boxes; every active column lies in

\[
\mathcal J_{\nu,m}
=\{\nu_i+j:1\le i\le N,\ 1\le j\le m\},
\qquad |\mathcal J_{\nu,m}|\le mN.
\tag{18}
\]

After choosing $s\le m$ columns, their positive added heights, which sum to $r$, determine the endpoint. Also $r\le mN$. For $r\ge1$ the number of such endpoints is therefore at most

\[
\sum_{s=1}^{m}\binom{mN}{s}\binom{r-1}{s-1}
\le m(mN+1)^{2m}=:P_m(N).
\tag{19}
\]

Counting invalid endpoints in (19) only enlarges the estimate. Combining (17)–(19) with the unchanged bath factor proves

\[
\boxed{
\|\mathcal S^{\le m}_{N,r}\|_{Q,H,U}
\le\mathcal A_N(Q,H,U)P_m(N)
\left[m^2A(H,U)^{m-1}\right]^r.
}
\tag{20}
\]

For $r=0$ the bound follows by taking $P_m(N)\ge1$; for $r>mN$ the sector vanishes. Formula (20) is valid for arbitrary $m$, with its displayed dependence retained. Only for fixed $m$ does it give the claimed rank-linear common background and

\[
\log\left[m^2A(H,U)^{m-1}\right]
=(m-1)(3+\kappa)\log\theta+O_m(1).
\tag{21}
\]

Thus every fixed-column sector has zero leading quantum-dilogarithmic source constant, with no omitted word allocation or second bath normalization. Summing those fixed-$m$ conclusions without retaining the $m$ dependence would not prove a full-source theorem.

## Remaining mechanism

The general interval estimate now controls the complete all-column $p_1$ contraction, but not at a useful unrestricted constant. The exact layer energy (7) and low-energy estimate (15) identify where this majorant loses the desired constant. A stronger argument must either improve the complete legal-word sum on the remaining shapes or retain cancellation through its endpoint and common bath sum.

There is a concrete reason not to seek a zero-leading-constant bound for every individual legal word: [the repeated-column construction](ward-native-repeated-column-word.md) gives complete determinant-shift words with a strictly positive cost per source box under indefinite repetition. That result still permits a strict constant below $\pi^2/2$, and does not obstruct the fully signed sum. The mixed character source beyond $p_1$ remains outside (15), (16), and (20).

A separate [HHL and character-contraction argument](ward-native-hhl-vacuum-endpoint-bound.md) improves the source base after summing complete creation coefficients. It controls arbitrary column counts throughout every bath sector whose determinant-reduced degree is $o(N^2/\log(N+1))$, with the original thermal radius and all determinant layers retained. The remaining bath cannot be recovered by summing that estimate: its explicit degree-dependent overhead defeats the original thermal weight. This bath extension, rather than a further individual-word normalization, is the next quantitative target.
